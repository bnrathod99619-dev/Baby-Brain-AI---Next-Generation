"""Transient Phase 3 plan references; no experiment execution or persistence."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Optional, Tuple

from .contracts import utc_now
from .phase2_foundation import (
    DEFAULT_PHASE2_CONTEXT_LIMITS,
    Phase2BlockedError,
    Phase2ContextAssembler,
    Phase2CycleRequest,
    Phase2CycleResult,
    Phase2MemorySnapshot,
    Phase2Status,
    ProposalKind,
)


class Phase3Status(str, Enum):
    NOT_RUN = "NOT_RUN"
    BLOCKED = "BLOCKED"


class Phase3ContractError(ValueError):
    """Raised when a Phase 3 contract is invalid."""


def _require_text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise Phase3ContractError("{} must be a non-empty string".format(name))


@dataclass(frozen=True)
class EvidenceLink:
    correlation_id: str
    proposal_id: str
    snapshot_id: str
    source_revision: str
    observation_ids: Tuple[str, ...]

    def __post_init__(self) -> None:
        for name in ("correlation_id", "proposal_id", "snapshot_id", "source_revision"):
            _require_text(getattr(self, name), name)
        if not isinstance(self.observation_ids, tuple) or not self.observation_ids:
            raise Phase3ContractError("observation_ids must be a non-empty tuple")
        for observation_id in self.observation_ids:
            _require_text(observation_id, "observation_id")
        if len(set(self.observation_ids)) != len(self.observation_ids):
            raise Phase3ContractError("observation_ids must be unique")


@dataclass(frozen=True)
class ExperimentPlanDraft:
    proposal_kind: ProposalKind
    proposal_content: str
    evidence: EvidenceLink
    status: Phase3Status = field(default=Phase3Status.NOT_RUN, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.proposal_kind, ProposalKind) or self.proposal_kind not in (
            ProposalKind.GAP,
            ProposalKind.QUESTION,
        ):
            raise Phase3ContractError("draft requires a Phase 2 gap or question")
        _require_text(self.proposal_content, "proposal_content")
        if not isinstance(self.evidence, EvidenceLink):
            raise Phase3ContractError("draft requires an evidence link")


@dataclass(frozen=True)
class Phase3Result:
    status: Phase3Status
    reason_code: str
    recorded_at_utc: datetime
    correlation_id: Optional[str]
    plan: Optional[ExperimentPlanDraft] = None

    def __post_init__(self) -> None:
        if not isinstance(self.status, Phase3Status):
            raise Phase3ContractError("invalid Phase 3 status")
        _require_text(self.reason_code, "reason_code")
        if (
            not isinstance(self.recorded_at_utc, datetime)
            or self.recorded_at_utc.tzinfo is None
            or self.recorded_at_utc.utcoffset() != timedelta(0)
        ):
            raise Phase3ContractError("recorded_at_utc must be timezone-aware UTC")
        if self.correlation_id is not None:
            _require_text(self.correlation_id, "correlation_id")
        if self.status is Phase3Status.NOT_RUN:
            if not isinstance(self.plan, ExperimentPlanDraft):
                raise Phase3ContractError("NOT_RUN requires a draft plan")
            if self.correlation_id != self.plan.evidence.correlation_id:
                raise Phase3ContractError("plan cycle does not match result cycle")
        elif self.plan is not None:
            raise Phase3ContractError("BLOCKED must not carry a plan")


def _blocked(reason_code: str, correlation_id: Optional[str]) -> Phase3Result:
    return Phase3Result(
        status=Phase3Status.BLOCKED,
        reason_code=reason_code,
        recorded_at_utc=utc_now(),
        correlation_id=correlation_id,
    )


def prepare_experiment_plan(
    request: Optional[Phase2CycleRequest],
    snapshot: Optional[Phase2MemorySnapshot],
    result: Optional[Phase2CycleResult],
    proposal_id: Optional[str],
) -> Phase3Result:
    """Reference an existing Phase 2 proposal without claiming an experiment ran.

    Matching IDs and revision fields are not authentication or independent
    verification of the supplied sources.
    """
    if request is not None and not isinstance(request, Phase2CycleRequest):
        raise TypeError("request must be a Phase2CycleRequest or None")
    if snapshot is not None and not isinstance(snapshot, Phase2MemorySnapshot):
        raise TypeError("snapshot must be a Phase2MemorySnapshot or None")
    if result is not None and not isinstance(result, Phase2CycleResult):
        raise TypeError("result must be a Phase2CycleResult or None")
    if proposal_id is not None and not isinstance(proposal_id, str):
        raise TypeError("proposal_id must be a string or None")

    correlation_id = request.correlation_id if request is not None else None
    if request is None:
        return _blocked("PHASE3_REQUEST_UNKNOWN", correlation_id)
    if result is None:
        return _blocked("PHASE3_PHASE2_RESULT_UNKNOWN", correlation_id)
    if result.correlation_id != correlation_id:
        return _blocked("PHASE3_CYCLE_MISMATCH", correlation_id)
    if result.status is not Phase2Status.PROPOSALS_READY:
        return _blocked(result.reason_code, correlation_id)
    if snapshot is None:
        return _blocked("PHASE3_SNAPSHOT_UNKNOWN", correlation_id)
    if not proposal_id or not proposal_id.strip():
        return _blocked("PHASE3_PROPOSAL_UNKNOWN", correlation_id)
    if result.context is None or result.proposal_batch is None:
        return _blocked("PHASE3_PHASE2_CONTEXT_UNKNOWN", correlation_id)

    try:
        checked = Phase2ContextAssembler(require_revision_proof=True).assemble(
            request, snapshot, DEFAULT_PHASE2_CONTEXT_LIMITS
        )
    except Phase2BlockedError as error:
        return _blocked(error.reason_code, correlation_id)

    context = result.context
    comparable_fields = (
        "correlation_id",
        "snapshot_id",
        "source_revision",
        "captured_at_utc",
        "request_observation_ids",
        "snapshot_observation_ids",
        "snapshot_revision_proof",
    )
    if any(getattr(context, name) != getattr(checked, name) for name in comparable_fields):
        return _blocked("PHASE3_CONTEXT_MISMATCH", correlation_id)

    batch = result.proposal_batch
    if batch.correlation_id != correlation_id:
        return _blocked("PHASE3_CYCLE_MISMATCH", correlation_id)
    if batch.snapshot_id != snapshot.snapshot_id:
        return _blocked("PHASE3_SNAPSHOT_MISMATCH", correlation_id)
    expected_ids = checked.request_observation_ids + checked.snapshot_observation_ids
    if batch.context_observation_ids != expected_ids:
        return _blocked("PHASE3_OBSERVATION_MISMATCH", correlation_id)

    matches = tuple(
        proposal
        for proposal in batch.gaps + batch.questions
        if proposal.proposal_id == proposal_id
    )
    if len(matches) != 1:
        return _blocked("PHASE3_PROPOSAL_UNKNOWN_OR_AMBIGUOUS", correlation_id)
    proposal = matches[0]
    if proposal.evidence.snapshot_id != snapshot.snapshot_id:
        return _blocked("PHASE3_SNAPSHOT_MISMATCH", correlation_id)
    if not set(proposal.evidence.supporting_observation_ids).issubset(expected_ids):
        return _blocked("PHASE3_OBSERVATION_MISMATCH", correlation_id)

    plan = ExperimentPlanDraft(
        proposal_kind=proposal.kind,
        proposal_content=proposal.content,
        evidence=EvidenceLink(
            correlation_id=correlation_id,
            proposal_id=proposal.proposal_id,
            snapshot_id=snapshot.snapshot_id,
            source_revision=snapshot.source_revision,
            observation_ids=proposal.evidence.supporting_observation_ids,
        ),
    )
    return Phase3Result(
        status=Phase3Status.NOT_RUN,
        reason_code="PHASE3_PLAN_DRAFT_NOT_RUN",
        recorded_at_utc=utc_now(),
        correlation_id=correlation_id,
        plan=plan,
    )


def check_experiment_safety(plan: Optional[ExperimentPlanDraft]) -> Phase3Result:
    """Deny execution: no approved executor, isolation, or approval exists here."""
    if plan is not None and not isinstance(plan, ExperimentPlanDraft):
        raise TypeError("plan must be an ExperimentPlanDraft or None")
    if plan is None:
        return _blocked("PHASE3_PLAN_UNKNOWN", None)
    return _blocked("PHASE3_EXECUTION_NOT_IMPLEMENTED", plan.evidence.correlation_id)
