"""Transient snapshot-linked drafts; no consolidation, rollback or persistence."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Optional, Tuple


class Phase5ContractError(ValueError):
    """Raised when a Phase 5 input violates its contract."""


class TrustStatus(str, Enum):
    UNKNOWN = "UNKNOWN"


class PlanKind(str, Enum):
    CONSOLIDATION = "CONSOLIDATION"
    ROLLBACK = "ROLLBACK"


class PlanStatus(str, Enum):
    DRAFT = "DRAFT"
    BLOCKED = "BLOCKED"


def _require_text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise Phase5ContractError("{} must be a non-empty string".format(name))


def _require_version(value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise Phase5ContractError("version must be a positive integer")


def _require_evidence_ids(value: Tuple[str, ...]) -> None:
    if not isinstance(value, tuple) or not value:
        raise Phase5ContractError("evidence_ids must be a non-empty tuple")
    for evidence_id in value:
        _require_text(evidence_id, "evidence_id")
    if len(set(value)) != len(value):
        raise Phase5ContractError("evidence_ids must be unique")


@dataclass(frozen=True)
class LevelAKnowledgeReference:
    claim_id: str
    context_id: str
    version: int
    evidence_ids: Tuple[str, ...]
    trust: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)

    def __post_init__(self) -> None:
        _require_text(self.claim_id, "claim_id")
        _require_text(self.context_id, "context_id")
        _require_version(self.version)
        _require_evidence_ids(self.evidence_ids)


@dataclass(frozen=True)
class SnapshotReference:
    snapshot_id: Optional[str]
    claim_id: Optional[str]
    context_id: Optional[str]
    version: Optional[int]
    evidence_ids: Optional[Tuple[str, ...]]
    captured_at_utc: Optional[datetime]
    integrity: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)

    def __post_init__(self) -> None:
        for name in ("snapshot_id", "claim_id", "context_id"):
            value = getattr(self, name)
            if value is not None:
                _require_text(value, name)
        if self.version is not None:
            _require_version(self.version)
        if self.evidence_ids is not None:
            _require_evidence_ids(self.evidence_ids)
        if self.captured_at_utc is not None and (
            not isinstance(self.captured_at_utc, datetime)
            or self.captured_at_utc.tzinfo is None
            or self.captured_at_utc.utcoffset() != timedelta(0)
        ):
            raise Phase5ContractError("captured_at_utc must be timezone-aware UTC")


def _snapshot_issue(
    knowledge: LevelAKnowledgeReference,
    snapshot: SnapshotReference,
    expected_snapshot_id: Optional[str],
) -> Optional[str]:
    if (
        expected_snapshot_id is None
        or snapshot.snapshot_id is None
        or snapshot.claim_id is None
        or snapshot.context_id is None
        or snapshot.version is None
        or snapshot.evidence_ids is None
        or snapshot.captured_at_utc is None
    ):
        return "PHASE5_SNAPSHOT_UNKNOWN"
    if snapshot.snapshot_id != expected_snapshot_id:
        return "PHASE5_SNAPSHOT_ID_MISMATCH"
    if (
        snapshot.claim_id != knowledge.claim_id
        or snapshot.context_id != knowledge.context_id
        or snapshot.version != knowledge.version
    ):
        return "PHASE5_KNOWLEDGE_MISMATCH"
    if snapshot.evidence_ids != knowledge.evidence_ids:
        return "PHASE5_EVIDENCE_MISMATCH"
    return None


@dataclass(frozen=True)
class PlanDraft:
    kind: PlanKind
    knowledge: LevelAKnowledgeReference
    snapshot: SnapshotReference
    expected_snapshot_id: str
    status: PlanStatus = field(default=PlanStatus.DRAFT, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.kind, PlanKind):
            raise Phase5ContractError("invalid plan kind")
        if not isinstance(self.knowledge, LevelAKnowledgeReference):
            raise Phase5ContractError("knowledge must be a LevelAKnowledgeReference")
        if not isinstance(self.snapshot, SnapshotReference):
            raise Phase5ContractError("snapshot must be a SnapshotReference")
        _require_text(self.expected_snapshot_id, "expected_snapshot_id")
        issue = _snapshot_issue(self.knowledge, self.snapshot, self.expected_snapshot_id)
        if issue is not None:
            raise Phase5ContractError(issue)


@dataclass(frozen=True)
class PlanResult:
    status: PlanStatus
    reason_code: str
    claim_id: Optional[str]
    recorded_at_utc: datetime
    plan: Optional[PlanDraft] = None


def prepare_plan(
    kind: PlanKind,
    knowledge: Optional[LevelAKnowledgeReference],
    snapshot: Optional[SnapshotReference],
    expected_snapshot_id: Optional[str],
) -> PlanResult:
    """Check supplied references without authenticating a backup or knowledge."""
    if not isinstance(kind, PlanKind):
        raise Phase5ContractError("invalid plan kind")
    if knowledge is not None and not isinstance(knowledge, LevelAKnowledgeReference):
        raise Phase5ContractError("knowledge must be a LevelAKnowledgeReference or None")
    if snapshot is not None and not isinstance(snapshot, SnapshotReference):
        raise Phase5ContractError("snapshot must be a SnapshotReference or None")
    if expected_snapshot_id is not None:
        _require_text(expected_snapshot_id, "expected_snapshot_id")

    claim_id = knowledge.claim_id if knowledge is not None else None
    if knowledge is None:
        reason = "PHASE5_KNOWLEDGE_UNKNOWN"
    elif snapshot is None or expected_snapshot_id is None:
        reason = "PHASE5_SNAPSHOT_UNKNOWN"
    else:
        reason = _snapshot_issue(knowledge, snapshot, expected_snapshot_id)
        if reason is None:
            return PlanResult(
                status=PlanStatus.DRAFT,
                reason_code="PHASE5_REFERENCES_UNVERIFIED",
                claim_id=claim_id,
                recorded_at_utc=datetime.now(timezone.utc),
                plan=PlanDraft(kind, knowledge, snapshot, expected_snapshot_id),
            )
    return PlanResult(
        status=PlanStatus.BLOCKED,
        reason_code=reason,
        claim_id=claim_id,
        recorded_at_utc=datetime.now(timezone.utc),
    )


def check_execution(plan: Optional[PlanDraft], *, approved: Optional[bool] = None) -> PlanResult:
    """Block both actions; a boolean is not an authenticated approval."""
    if plan is not None and not isinstance(plan, PlanDraft):
        raise Phase5ContractError("plan must be a PlanDraft or None")
    if approved is not None and not isinstance(approved, bool):
        raise Phase5ContractError("approved must be a boolean or None")
    return PlanResult(
        status=PlanStatus.BLOCKED,
        reason_code="PHASE5_PLAN_UNKNOWN" if plan is None else "PHASE5_EXECUTION_DISABLED",
        claim_id=plan.knowledge.claim_id if plan is not None else None,
        recorded_at_utc=datetime.now(timezone.utc),
    )
