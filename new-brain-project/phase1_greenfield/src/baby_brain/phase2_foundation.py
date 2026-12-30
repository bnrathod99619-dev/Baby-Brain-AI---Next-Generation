"""Fail-closed Phase 2 context and proposal-only foundation.

This module validates bounded, caller-supplied context and emits transient,
provenance-backed gap and clarification-question proposals. It does not read
Memory, infer claims, emit telemetry, or persist data.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum
from hashlib import sha256
from math import isfinite
from time import monotonic_ns
from typing import Dict, List, Optional, Tuple
from unicodedata import normalize

from .contracts import FreshnessStatus, Observation


MAX_NEW_OBSERVATIONS = 20
MAX_EXISTING_MEMORY_OBSERVATIONS = 20
MAX_CONTEXT_OBSERVATIONS = (
    MAX_NEW_OBSERVATIONS + MAX_EXISTING_MEMORY_OBSERVATIONS
)
MAX_CONTEXT_CHARACTERS = 10_000
CONTEXT_ASSEMBLY_TARGET_MS = 500
MAX_GAP_PROPOSALS = 5
MAX_QUESTION_PROPOSALS = 5
MAX_HYPOTHESIS_AND_REASONING_PROPOSALS = 5


class Phase2Status(str, Enum):
    BLOCKED = "BLOCKED"
    STALE = "STALE"
    UNAVAILABLE = "UNAVAILABLE"
    PROPOSALS_READY = "PROPOSALS_READY"


class ProposalKind(str, Enum):
    GAP = "GAP"
    QUESTION = "QUESTION"
    HYPOTHESIS = "HYPOTHESIS"
    REASONING = "REASONING"


class ProposalStatus(str, Enum):
    PROPOSAL = "PROPOSAL"


class VerificationStatus(str, Enum):
    UNVERIFIED = "UNVERIFIED"


class ReasoningStatus(str, Enum):
    NEEDS_REVIEW = "NEEDS_REVIEW"


class Phase2ContractError(ValueError):
    """Raised when a Phase 2 input violates its contract."""


class Phase2BlockedError(ValueError):
    """Raised when an input is valid but cannot safely advance."""

    def __init__(self, reason_code: str) -> None:
        self.reason_code = reason_code
        super().__init__(reason_code)


def _require_nonempty(value: str, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise Phase2ContractError("{} must be a non-empty string".format(field_name))


def _require_utc(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime):
        raise Phase2ContractError("{} must be a datetime".format(field_name))
    if value.tzinfo is None or value.utcoffset() != timedelta(0):
        raise Phase2ContractError("{} must be timezone-aware UTC".format(field_name))


def _require_schema_version(value: int, field_name: str) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value != 1:
        raise Phase2ContractError(
            "{} must be the supported integer schema version 1".format(field_name)
        )


def _observation_character_count(observation: Observation) -> int:
    if observation.uncertainty is not None and not isinstance(
        observation.uncertainty, str
    ):
        raise Phase2ContractError("observation uncertainty must be text or None")
    return (
        len(observation.original_text)
        + len(observation.normalized_text)
        + (len(observation.uncertainty) if observation.uncertainty is not None else 0)
    )


@dataclass(frozen=True)
class Phase2ContextLimits:
    max_new_observations: int = MAX_NEW_OBSERVATIONS
    max_existing_memory_observations: int = MAX_EXISTING_MEMORY_OBSERVATIONS
    max_context_characters: int = MAX_CONTEXT_CHARACTERS
    context_assembly_target_ms: int = CONTEXT_ASSEMBLY_TARGET_MS

    def __post_init__(self) -> None:
        approved_maxima = {
            "max_new_observations": MAX_NEW_OBSERVATIONS,
            "max_existing_memory_observations": MAX_EXISTING_MEMORY_OBSERVATIONS,
            "max_context_characters": MAX_CONTEXT_CHARACTERS,
            "context_assembly_target_ms": CONTEXT_ASSEMBLY_TARGET_MS,
        }
        for field_name, approved_maximum in approved_maxima.items():
            value = getattr(self, field_name)
            if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
                raise Phase2ContractError(
                    "{} must be a positive integer".format(field_name)
                )
            if value > approved_maximum:
                raise Phase2ContractError(
                    "{} cannot exceed the Owner-approved maximum {}".format(
                        field_name, approved_maximum
                    )
                )

    @property
    def max_total_observations(self) -> int:
        return self.max_new_observations + self.max_existing_memory_observations


DEFAULT_PHASE2_CONTEXT_LIMITS = Phase2ContextLimits()


@dataclass(frozen=True)
class Phase2CycleRequest:
    correlation_id: str
    requested_at_utc: datetime
    observations: Tuple[Observation, ...]
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "request schema_version")
        _require_nonempty(self.correlation_id, "correlation_id")
        _require_utc(self.requested_at_utc, "requested_at_utc")
        if not isinstance(self.observations, tuple) or any(
            not isinstance(item, Observation) for item in self.observations
        ):
            raise Phase2ContractError("observations must be a tuple of Observation")
        for item in self.observations:
            _observation_character_count(item)
        observation_ids = [item.observation_id for item in self.observations]
        if len(observation_ids) != len(set(observation_ids)):
            raise Phase2ContractError("request observation IDs must be unique")


@dataclass(frozen=True)
class SnapshotRevisionProof:
    start_revision: int
    pinned_revision: int
    end_revision: int
    authoritative_count: int
    scope_label: str

    def __post_init__(self) -> None:
        for field_name in (
            "start_revision", "pinned_revision", "end_revision",
            "authoritative_count",
        ):
            value = getattr(self, field_name)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise Phase2ContractError(
                    "{} must be a non-negative integer".format(field_name)
                )
        _require_nonempty(self.scope_label, "scope_label")

    @property
    def is_consistent(self) -> bool:
        return self.start_revision == self.pinned_revision == self.end_revision


@dataclass(frozen=True)
class Phase2MemorySnapshot:
    snapshot_id: str
    source_revision: str
    captured_at_utc: datetime
    freshness: FreshnessStatus
    complete: bool
    observations: Tuple[Observation, ...]
    schema_version: int = 1
    correlation_id: Optional[str] = None
    revision_proof: Optional[SnapshotRevisionProof] = None

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "snapshot schema_version")
        _require_nonempty(self.snapshot_id, "snapshot_id")
        _require_nonempty(self.source_revision, "source_revision")
        _require_utc(self.captured_at_utc, "captured_at_utc")
        if not isinstance(self.freshness, FreshnessStatus):
            raise Phase2ContractError("snapshot freshness is invalid")
        if not isinstance(self.complete, bool):
            raise Phase2ContractError("snapshot complete must be a boolean")
        if not isinstance(self.observations, tuple) or any(
            not isinstance(item, Observation) for item in self.observations
        ):
            raise Phase2ContractError("snapshot observations are invalid")
        for item in self.observations:
            _observation_character_count(item)
        observation_ids = [item.observation_id for item in self.observations]
        if len(observation_ids) != len(set(observation_ids)):
            raise Phase2ContractError("snapshot observation IDs must be unique")
        if self.correlation_id is not None:
            _require_nonempty(self.correlation_id, "snapshot correlation_id")
        if self.revision_proof is not None and not isinstance(
            self.revision_proof, SnapshotRevisionProof
        ):
            raise Phase2ContractError("snapshot revision_proof is invalid")


@dataclass(frozen=True)
class Phase2ContextBundle:
    correlation_id: str
    snapshot_id: str
    source_revision: str
    captured_at_utc: datetime
    request_observation_ids: Tuple[str, ...]
    snapshot_observation_ids: Tuple[str, ...]
    assembly_duration_ms: float
    assembly_target_exceeded: bool
    schema_version: int = 1
    snapshot_revision_proof: Optional[SnapshotRevisionProof] = None

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "context schema_version")
        _require_nonempty(self.correlation_id, "correlation_id")
        _require_nonempty(self.snapshot_id, "snapshot_id")
        _require_nonempty(self.source_revision, "source_revision")
        _require_utc(self.captured_at_utc, "captured_at_utc")
        if (
            not isinstance(self.assembly_duration_ms, (int, float))
            or isinstance(self.assembly_duration_ms, bool)
            or not isfinite(self.assembly_duration_ms)
            or self.assembly_duration_ms < 0
        ):
            raise Phase2ContractError(
                "assembly_duration_ms must be a non-negative number"
            )
        if not isinstance(self.assembly_target_exceeded, bool):
            raise Phase2ContractError("assembly_target_exceeded must be a boolean")
        if self.snapshot_revision_proof is not None and not isinstance(
            self.snapshot_revision_proof, SnapshotRevisionProof
        ):
            raise Phase2ContractError("snapshot_revision_proof is invalid")
        for field_name in ("request_observation_ids", "snapshot_observation_ids"):
            observation_ids = getattr(self, field_name)
            if not isinstance(observation_ids, tuple) or any(
                not isinstance(item, str) or not item.strip()
                for item in observation_ids
            ):
                raise Phase2ContractError(
                    "{} must be a tuple of non-empty strings".format(field_name)
                )
            if len(observation_ids) != len(set(observation_ids)):
                raise Phase2ContractError("{} must be unique".format(field_name))
        if set(self.request_observation_ids).intersection(
            self.snapshot_observation_ids
        ):
            raise Phase2ContractError("context observation IDs must be disjoint")


@dataclass(frozen=True)
class Phase2ProposalEvidence:
    supporting_observation_ids: Tuple[str, ...]
    snapshot_id: str
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "proposal evidence schema_version")
        _require_nonempty(self.snapshot_id, "snapshot_id")
        if (
            not isinstance(self.supporting_observation_ids, tuple)
            or not self.supporting_observation_ids
            or any(
                not isinstance(item, str) or not item.strip()
                for item in self.supporting_observation_ids
            )
        ):
            raise Phase2ContractError(
                "supporting_observation_ids must be a non-empty tuple of strings"
            )
        if len(self.supporting_observation_ids) != len(
            set(self.supporting_observation_ids)
        ):
            raise Phase2ContractError("supporting_observation_ids must be unique")


@dataclass(frozen=True)
class Phase2Proposal:
    proposal_id: str
    kind: ProposalKind
    content: str
    evidence: Phase2ProposalEvidence
    parent_proposal_ids: Tuple[str, ...] = ()
    status: ProposalStatus = ProposalStatus.PROPOSAL
    verification_status: VerificationStatus = VerificationStatus.UNVERIFIED
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "proposal schema_version")
        _require_nonempty(self.proposal_id, "proposal_id")
        _require_nonempty(self.content, "content")
        if not isinstance(self.kind, ProposalKind):
            raise Phase2ContractError("proposal kind is invalid")
        if not isinstance(self.evidence, Phase2ProposalEvidence):
            raise Phase2ContractError("proposal evidence is required")
        if not isinstance(self.status, ProposalStatus):
            raise Phase2ContractError("proposal status must remain PROPOSAL")
        if not isinstance(self.verification_status, VerificationStatus):
            raise Phase2ContractError(
                "proposal verification status must remain UNVERIFIED"
            )
        if not isinstance(self.parent_proposal_ids, tuple) or any(
            not isinstance(item, str) or not item.strip()
            for item in self.parent_proposal_ids
        ):
            raise Phase2ContractError("parent_proposal_ids must be a tuple of strings")
        if len(self.parent_proposal_ids) != len(set(self.parent_proposal_ids)):
            raise Phase2ContractError("parent_proposal_ids must be unique")


@dataclass(frozen=True)
class Phase2ProposalBatch:
    correlation_id: str
    snapshot_id: str
    context_observation_ids: Tuple[str, ...]
    gaps: Tuple[Phase2Proposal, ...]
    questions: Tuple[Phase2Proposal, ...]
    hypotheses: Tuple[Phase2Proposal, ...]
    reasoning_proposals: Tuple[Phase2Proposal, ...]
    reasoning_status: ReasoningStatus
    reasoning_reason_code: str
    truncated_categories: Tuple[ProposalKind, ...] = ()
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "proposal batch schema_version")
        _require_nonempty(self.correlation_id, "correlation_id")
        _require_nonempty(self.snapshot_id, "snapshot_id")
        _require_nonempty(self.reasoning_reason_code, "reasoning_reason_code")
        if not isinstance(self.reasoning_status, ReasoningStatus):
            raise Phase2ContractError("reasoning status is invalid")
        if not isinstance(self.context_observation_ids, tuple) or any(
            not isinstance(item, str) or not item.strip()
            for item in self.context_observation_ids
        ):
            raise Phase2ContractError(
                "context_observation_ids must be a tuple of non-empty strings"
            )
        if len(self.context_observation_ids) != len(
            set(self.context_observation_ids)
        ):
            raise Phase2ContractError("context_observation_ids must be unique")
        if len(self.context_observation_ids) > MAX_CONTEXT_OBSERVATIONS:
            raise Phase2ContractError("context_observation_ids exceed the context limit")
        category_fields = (
            ("gaps", self.gaps, ProposalKind.GAP, MAX_GAP_PROPOSALS),
            ("questions", self.questions, ProposalKind.QUESTION, MAX_QUESTION_PROPOSALS),
            ("hypotheses", self.hypotheses, ProposalKind.HYPOTHESIS, None),
            (
                "reasoning_proposals",
                self.reasoning_proposals,
                ProposalKind.REASONING,
                None,
            ),
        )
        for field_name, proposals, expected_kind, maximum in category_fields:
            if not isinstance(proposals, tuple) or any(
                not isinstance(item, Phase2Proposal) or item.kind != expected_kind
                for item in proposals
            ):
                raise Phase2ContractError(
                    "{} must contain only {} proposals".format(
                        field_name, expected_kind.value
                    )
                )
            if maximum is not None and len(proposals) > maximum:
                raise Phase2ContractError(
                    "{} exceeds its per-cycle proposal limit".format(field_name)
                )
            if any(item.evidence.snapshot_id != self.snapshot_id for item in proposals):
                raise Phase2ContractError(
                    "{} must cite this batch's snapshot".format(field_name)
                )
            if any(
                not set(item.evidence.supporting_observation_ids).issubset(
                    self.context_observation_ids
                )
                for item in proposals
            ):
                raise Phase2ContractError(
                    "{} cite observations outside this context".format(field_name)
                )
        if (
            len(self.hypotheses) + len(self.reasoning_proposals)
            > MAX_HYPOTHESIS_AND_REASONING_PROPOSALS
        ):
            raise Phase2ContractError(
                "hypothesis and reasoning proposals share a combined per-cycle limit"
            )
        if self.hypotheses or self.reasoning_proposals:
            raise Phase2ContractError(
                "hypothesis and reasoning proposals require approved named rules"
            )
        if not isinstance(self.truncated_categories, tuple) or any(
            not isinstance(item, ProposalKind) for item in self.truncated_categories
        ):
            raise Phase2ContractError("truncated_categories must contain proposal kinds")
        if len(self.truncated_categories) != len(set(self.truncated_categories)):
            raise Phase2ContractError("truncated_categories must be unique")


class Phase2ProposalEngine:
    """Create only evidence-backed gap and clarification-question proposals."""

    def generate(
        self,
        context: Phase2ContextBundle,
        observations: Tuple[Observation, ...],
        limits: Phase2ContextLimits = DEFAULT_PHASE2_CONTEXT_LIMITS,
    ) -> Phase2ProposalBatch:
        if not isinstance(context, Phase2ContextBundle):
            raise Phase2ContractError("context must be a Phase2ContextBundle")
        if not isinstance(limits, Phase2ContextLimits):
            raise Phase2ContractError("limits must be Phase2ContextLimits")
        if not isinstance(observations, tuple) or any(
            not isinstance(item, Observation) for item in observations
        ):
            raise Phase2ContractError("observations must be a tuple of Observation")
        if len(observations) > limits.max_total_observations:
            raise Phase2BlockedError("PHASE2_CONTEXT_OBSERVATION_LIMIT")
        if len(context.request_observation_ids) > limits.max_new_observations:
            raise Phase2BlockedError("PHASE2_NEW_OBSERVATION_LIMIT")
        if (
            len(context.snapshot_observation_ids)
            > limits.max_existing_memory_observations
        ):
            raise Phase2BlockedError("PHASE2_MEMORY_OBSERVATION_LIMIT")
        observation_ids = tuple(item.observation_id for item in observations)
        if len(observation_ids) != len(set(observation_ids)):
            raise Phase2BlockedError("PHASE2_DUPLICATE_OBSERVATION_ID")
        context_ids = set(context.request_observation_ids).union(
            context.snapshot_observation_ids
        )
        if set(observation_ids) != context_ids:
            raise Phase2BlockedError("PHASE2_CONTEXT_SOURCE_MISMATCH")

        character_count = 0
        for observation in observations:
            character_count += _observation_character_count(observation)
            if character_count > limits.max_context_characters:
                raise Phase2BlockedError("PHASE2_CONTEXT_CHARACTER_LIMIT")

        gap_candidates: Dict[str, Tuple[str, List[str]]] = {}
        for observation in observations:
            uncertainty = observation.uncertainty
            if uncertainty is None or not uncertainty.strip():
                continue
            content = "Unresolved uncertainty: {}".format(uncertainty.strip())
            key = self._deduplication_key(content)
            if key not in gap_candidates:
                gap_candidates[key] = (content, [])
            gap_candidates[key][1].append(observation.observation_id)

        all_gaps = list(gap_candidates.items())
        selected_gaps = all_gaps[:MAX_GAP_PROPOSALS]
        gap_truncated = len(all_gaps) > MAX_GAP_PROPOSALS
        gaps: List[Phase2Proposal] = []
        questions: List[Phase2Proposal] = []
        for key, (gap_content, source_ids) in selected_gaps:
            evidence = Phase2ProposalEvidence(
                supporting_observation_ids=tuple(source_ids),
                snapshot_id=context.snapshot_id,
            )
            gap = self._proposal(
                kind=ProposalKind.GAP,
                content=gap_content,
                evidence=evidence,
            )
            question_content = "What additional evidence would clarify: {}?".format(
                gap_content.removeprefix("Unresolved uncertainty: ")
            )
            question = self._proposal(
                kind=ProposalKind.QUESTION,
                content=question_content,
                evidence=evidence,
                parent_proposal_ids=(gap.proposal_id,),
            )
            gaps.append(gap)
            questions.append(question)

        truncated_categories = (
            (ProposalKind.GAP, ProposalKind.QUESTION) if gap_truncated else ()
        )
        return Phase2ProposalBatch(
            correlation_id=context.correlation_id,
            snapshot_id=context.snapshot_id,
            context_observation_ids=observation_ids,
            gaps=tuple(gaps),
            questions=tuple(questions),
            hypotheses=(),
            reasoning_proposals=(),
            reasoning_status=ReasoningStatus.NEEDS_REVIEW,
            reasoning_reason_code="PHASE2_NAMED_RULES_UNAVAILABLE",
            truncated_categories=truncated_categories,
        )

    @staticmethod
    def _deduplication_key(content: str) -> str:
        return " ".join(normalize("NFKC", content).casefold().split())

    @classmethod
    def _proposal(
        cls,
        kind: ProposalKind,
        content: str,
        evidence: Phase2ProposalEvidence,
        parent_proposal_ids: Tuple[str, ...] = (),
    ) -> Phase2Proposal:
        identity = "\x1f".join(
            (kind.value, evidence.snapshot_id, cls._deduplication_key(content))
        )
        proposal_id = sha256(identity.encode("utf-8")).hexdigest()
        return Phase2Proposal(
            proposal_id=proposal_id,
            kind=kind,
            content=content,
            evidence=evidence,
            parent_proposal_ids=parent_proposal_ids,
        )


@dataclass(frozen=True)
class Phase2CycleResult:
    correlation_id: str
    status: Phase2Status
    reason_code: str
    blocked_stage: str
    completed_stages: Tuple[str, ...] = ()
    context: Optional[Phase2ContextBundle] = None
    proposal_batch: Optional[Phase2ProposalBatch] = None
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, "result schema_version")
        _require_nonempty(self.correlation_id, "correlation_id")
        _require_nonempty(self.reason_code, "reason_code")
        _require_nonempty(self.blocked_stage, "blocked_stage")
        if not isinstance(self.status, Phase2Status):
            raise Phase2ContractError("Phase 2 status is invalid")
        if not isinstance(self.completed_stages, tuple) or any(
            not isinstance(item, str) or not item.strip()
            for item in self.completed_stages
        ):
            raise Phase2ContractError("completed_stages must be a tuple of strings")
        if len(self.completed_stages) != len(set(self.completed_stages)):
            raise Phase2ContractError("completed_stages must be unique")
        if self.context is not None and not isinstance(self.context, Phase2ContextBundle):
            raise Phase2ContractError("context must be a Phase2ContextBundle or None")
        if self.proposal_batch is not None and not isinstance(
            self.proposal_batch, Phase2ProposalBatch
        ):
            raise Phase2ContractError(
                "proposal_batch must be a Phase2ProposalBatch or None"
            )
        if (self.status == Phase2Status.PROPOSALS_READY) != (
            self.proposal_batch is not None
        ):
            raise Phase2ContractError(
                "PROPOSALS_READY results must carry exactly one proposal batch"
            )


class Phase2ContextAssembler:
    """Build a bounded context from one caller-supplied snapshot."""

    def __init__(self, *, require_revision_proof: bool = False) -> None:
        if not isinstance(require_revision_proof, bool):
            raise Phase2ContractError("require_revision_proof must be a boolean")
        self._require_revision_proof = require_revision_proof

    def assemble(
        self,
        request: Phase2CycleRequest,
        snapshot: Phase2MemorySnapshot,
        limits: Phase2ContextLimits,
    ) -> Phase2ContextBundle:
        if not isinstance(request, Phase2CycleRequest):
            raise Phase2ContractError("request must be a Phase2CycleRequest")
        if not isinstance(snapshot, Phase2MemorySnapshot):
            raise Phase2ContractError("snapshot must be a Phase2MemorySnapshot")
        if limits is None:
            raise Phase2BlockedError("PHASE2_CONTEXT_LIMITS_REQUIRED")
        if not isinstance(limits, Phase2ContextLimits):
            raise Phase2ContractError("limits must be Phase2ContextLimits or None")
        if snapshot.freshness != FreshnessStatus.FRESH:
            reason_code = {
                FreshnessStatus.STALE: "PHASE2_SNAPSHOT_STALE",
                FreshnessStatus.UNAVAILABLE: "PHASE2_SNAPSHOT_UNAVAILABLE",
                FreshnessStatus.UNKNOWN: "PHASE2_SNAPSHOT_FRESHNESS_UNKNOWN",
            }[snapshot.freshness]
            raise Phase2BlockedError(reason_code)
        if not snapshot.complete:
            raise Phase2BlockedError("PHASE2_SNAPSHOT_INCOMPLETE")
        if snapshot.correlation_id is None:
            if self._require_revision_proof:
                raise Phase2BlockedError("PHASE2_SNAPSHOT_CYCLE_ID_REQUIRED")
        elif snapshot.correlation_id != request.correlation_id:
            raise Phase2BlockedError("PHASE2_SNAPSHOT_CYCLE_MISMATCH")
        proof = snapshot.revision_proof
        if proof is None:
            if self._require_revision_proof:
                raise Phase2BlockedError("PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED")
        else:
            if not proof.is_consistent:
                raise Phase2BlockedError("PHASE2_SNAPSHOT_REVISION_MISMATCH")
            if proof.authoritative_count != len(snapshot.observations):
                raise Phase2BlockedError("PHASE2_SNAPSHOT_COUNT_MISMATCH")
            if snapshot.source_revision != "revision-{}".format(proof.pinned_revision):
                raise Phase2BlockedError("PHASE2_SNAPSHOT_REVISION_MISMATCH")

        started_at = monotonic_ns()
        if len(request.observations) > limits.max_new_observations:
            raise Phase2BlockedError("PHASE2_NEW_OBSERVATION_LIMIT")
        if len(snapshot.observations) > limits.max_existing_memory_observations:
            raise Phase2BlockedError("PHASE2_MEMORY_OBSERVATION_LIMIT")

        request_ids = {item.observation_id for item in request.observations}
        snapshot_ids = {item.observation_id for item in snapshot.observations}
        if request_ids.intersection(snapshot_ids):
            raise Phase2BlockedError("PHASE2_DUPLICATE_OBSERVATION_ID")

        character_count = 0
        for group in (request.observations, snapshot.observations):
            for observation in group:
                character_count += _observation_character_count(observation)
                if character_count > limits.max_context_characters:
                    raise Phase2BlockedError("PHASE2_CONTEXT_CHARACTER_LIMIT")

        assembly_duration_ns = monotonic_ns() - started_at
        context = Phase2ContextBundle(
            correlation_id=request.correlation_id,
            snapshot_id=snapshot.snapshot_id,
            source_revision=snapshot.source_revision,
            captured_at_utc=snapshot.captured_at_utc,
            request_observation_ids=tuple(
                item.observation_id for item in request.observations
            ),
            snapshot_observation_ids=tuple(
                item.observation_id for item in snapshot.observations
            ),
            assembly_duration_ms=assembly_duration_ns / 1_000_000,
            assembly_target_exceeded=(
                assembly_duration_ns
                > limits.context_assembly_target_ms * 1_000_000
            ),
            snapshot_revision_proof=proof,
        )
        return context


class Phase2Coordinator:
    """Assemble bounded context and emit only approved proposal categories."""

    def __init__(
        self,
        context_assembler: Optional[Phase2ContextAssembler] = None,
        proposal_engine: Optional[Phase2ProposalEngine] = None,
    ) -> None:
        self._context_assembler = context_assembler or Phase2ContextAssembler()
        self._proposal_engine = proposal_engine or Phase2ProposalEngine()

    def run_cycle(
        self,
        request: Phase2CycleRequest,
        snapshot: Optional[Phase2MemorySnapshot],
        limits: Optional[Phase2ContextLimits] = DEFAULT_PHASE2_CONTEXT_LIMITS,
    ) -> Phase2CycleResult:
        if not isinstance(request, Phase2CycleRequest):
            raise Phase2ContractError("request must be a Phase2CycleRequest")
        if limits is None:
            return self._result(
                request,
                Phase2Status.BLOCKED,
                "PHASE2_CONTEXT_LIMITS_REQUIRED",
                "preflight",
            )
        if not isinstance(limits, Phase2ContextLimits):
            raise Phase2ContractError("limits must be Phase2ContextLimits or None")
        if snapshot is None:
            return self._result(
                request,
                Phase2Status.UNAVAILABLE,
                "PHASE2_MEMORY_SNAPSHOT_UNAVAILABLE",
                "context_assembly",
            )

        try:
            context = self._context_assembler.assemble(request, snapshot, limits)
        except Phase2BlockedError as error:
            if error.reason_code == "PHASE2_SNAPSHOT_STALE":
                status = Phase2Status.STALE
            elif error.reason_code == "PHASE2_SNAPSHOT_UNAVAILABLE":
                status = Phase2Status.UNAVAILABLE
            else:
                status = Phase2Status.BLOCKED
            return self._result(
                request, status, error.reason_code, "context_assembly"
            )

        observations = request.observations + snapshot.observations
        proposal_batch = self._proposal_engine.generate(context, observations, limits)
        return self._result(
            request,
            Phase2Status.PROPOSALS_READY,
            proposal_batch.reasoning_reason_code,
            "reasoning",
            completed_stages=(
                "context_assembly",
                "gap_detection",
                "question_proposal",
            ),
            context=context,
            proposal_batch=proposal_batch,
        )

    @staticmethod
    def _result(
        request: Phase2CycleRequest,
        status: Phase2Status,
        reason_code: str,
        blocked_stage: str,
        completed_stages: Tuple[str, ...] = (),
        context: Optional[Phase2ContextBundle] = None,
        proposal_batch: Optional[Phase2ProposalBatch] = None,
    ) -> Phase2CycleResult:
        return Phase2CycleResult(
            correlation_id=request.correlation_id,
            status=status,
            reason_code=reason_code,
            blocked_stage=blocked_stage,
            completed_stages=completed_stages,
            context=context,
            proposal_batch=proposal_batch,
        )
