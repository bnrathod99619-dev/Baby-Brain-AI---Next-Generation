"""Transient knowledge revision proposals; no verification or persistence."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Optional, Tuple


class Phase4ContractError(ValueError):
    """Raised when a Phase 4 input violates its contract."""


class EvidenceStatus(str, Enum):
    UNKNOWN = "UNKNOWN"
    INCONCLUSIVE = "INCONCLUSIVE"


class EvidenceStance(str, Enum):
    SUPPORTS = "SUPPORTS"
    OPPOSES = "OPPOSES"
    UNKNOWN = "UNKNOWN"


class ContradictionStatus(str, Enum):
    UNKNOWN = "UNKNOWN"
    OPPOSING_EVIDENCE_REPORTED = "OPPOSING_EVIDENCE_REPORTED"


class ProposalStatus(str, Enum):
    DRAFT = "DRAFT"


class DecisionStatus(str, Enum):
    BLOCKED = "BLOCKED"


def _require_text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise Phase4ContractError("{} must be a non-empty string".format(name))


def _require_version(value: int, name: str) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise Phase4ContractError("{} must be a positive integer".format(name))


@dataclass(frozen=True)
class KnowledgeVersion:
    claim_id: str
    context_id: str
    version: int
    statement: str

    def __post_init__(self) -> None:
        _require_text(self.claim_id, "claim_id")
        _require_text(self.context_id, "context_id")
        _require_version(self.version, "version")
        _require_text(self.statement, "statement")


@dataclass(frozen=True)
class EvidenceRecord:
    evidence_id: str
    claim_id: Optional[str]
    context_id: Optional[str]
    claim_version: Optional[int]
    original_source: Optional[str]
    acquisition_method: Optional[str]
    acquired_at_utc: Optional[datetime]
    stance: EvidenceStance

    def __post_init__(self) -> None:
        _require_text(self.evidence_id, "evidence_id")
        for name in ("claim_id", "context_id", "original_source", "acquisition_method"):
            value = getattr(self, name)
            if value is not None:
                _require_text(value, name)
        if self.claim_version is not None:
            _require_version(self.claim_version, "claim_version")
        if self.acquired_at_utc is not None and (
            not isinstance(self.acquired_at_utc, datetime)
            or self.acquired_at_utc.tzinfo is None
            or self.acquired_at_utc.utcoffset() != timedelta(0)
        ):
            raise Phase4ContractError("acquired_at_utc must be timezone-aware UTC")
        if not isinstance(self.stance, EvidenceStance):
            raise Phase4ContractError("invalid evidence stance")


@dataclass(frozen=True)
class EvidenceReview:
    claim_id: str
    context_id: str
    claim_version: int
    status: EvidenceStatus
    contradiction: ContradictionStatus
    opposing_evidence_ids: Tuple[str, ...]
    reason_code: str
    recorded_at_utc: datetime


def _require_evidence(evidence: Tuple[EvidenceRecord, ...]) -> None:
    if not isinstance(evidence, tuple) or any(
        not isinstance(item, EvidenceRecord) for item in evidence
    ):
        raise Phase4ContractError("evidence must be a tuple of EvidenceRecord")
    ids = tuple(item.evidence_id for item in evidence)
    if len(ids) != len(set(ids)):
        raise Phase4ContractError("evidence IDs must be unique")


def _matches(version: KnowledgeVersion, item: EvidenceRecord) -> bool:
    return (
        item.claim_id == version.claim_id
        and item.context_id == version.context_id
        and item.claim_version == version.version
    )


def review_evidence(
    version: KnowledgeVersion, evidence: Tuple[EvidenceRecord, ...]
) -> EvidenceReview:
    """Review caller-reported labels without establishing trust or truth."""
    if not isinstance(version, KnowledgeVersion):
        raise Phase4ContractError("version must be a KnowledgeVersion")
    _require_evidence(evidence)
    opposing = tuple(
        item.evidence_id for item in evidence
        if _matches(version, item) and item.stance is EvidenceStance.OPPOSES
    )
    contradiction = (
        ContradictionStatus.OPPOSING_EVIDENCE_REPORTED
        if opposing else ContradictionStatus.UNKNOWN
    )
    if any(
        (item.claim_id is not None and item.claim_id != version.claim_id)
        or (item.context_id is not None and item.context_id != version.context_id)
        or (item.claim_version is not None and item.claim_version != version.version)
        for item in evidence
    ):
        status = EvidenceStatus.UNKNOWN
        reason = "PHASE4_EVIDENCE_CONTEXT_MISMATCH"
    elif not evidence or any(
        item.claim_id is None
        or item.context_id is None
        or item.claim_version is None
        or item.original_source is None
        or item.acquisition_method is None
        or item.acquired_at_utc is None
        or item.stance is EvidenceStance.UNKNOWN
        for item in evidence
    ):
        status = EvidenceStatus.UNKNOWN
        reason = "PHASE4_EVIDENCE_UNKNOWN"
    else:
        status = EvidenceStatus.INCONCLUSIVE
        reason = "PHASE4_EVIDENCE_TRUST_UNVERIFIED"
    return EvidenceReview(
        claim_id=version.claim_id,
        context_id=version.context_id,
        claim_version=version.version,
        status=status,
        contradiction=contradiction,
        opposing_evidence_ids=opposing,
        reason_code=reason,
        recorded_at_utc=datetime.now(timezone.utc),
    )


@dataclass(frozen=True)
class KnowledgeRevisionProposal:
    previous: KnowledgeVersion
    proposed_statement: str
    reason: str
    evidence: Tuple[EvidenceRecord, ...]
    status: ProposalStatus = field(default=ProposalStatus.DRAFT, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.previous, KnowledgeVersion):
            raise Phase4ContractError("previous must be a KnowledgeVersion")
        _require_text(self.proposed_statement, "proposed_statement")
        _require_text(self.reason, "reason")
        _require_evidence(self.evidence)
        if any(not _matches(self.previous, item) for item in self.evidence):
            raise Phase4ContractError("proposal evidence must match the previous claim and context")

    @property
    def proposed_version(self) -> int:
        return self.previous.version + 1

    def review(self) -> EvidenceReview:
        return review_evidence(self.previous, self.evidence)


@dataclass(frozen=True)
class ChangeDecision:
    status: DecisionStatus
    reason_code: str
    claim_id: Optional[str]
    recorded_at_utc: datetime


def check_knowledge_change(
    proposal: Optional[KnowledgeRevisionProposal], *, approved: Optional[bool] = None
) -> ChangeDecision:
    """Always block changes; a caller-supplied boolean is not approval."""
    if proposal is not None and not isinstance(proposal, KnowledgeRevisionProposal):
        raise Phase4ContractError("proposal must be a KnowledgeRevisionProposal or None")
    if approved is not None and not isinstance(approved, bool):
        raise Phase4ContractError("approved must be a boolean or None")
    return ChangeDecision(
        status=DecisionStatus.BLOCKED,
        reason_code=(
            "PHASE4_PROPOSAL_UNKNOWN" if proposal is None
            else "PHASE4_PERSISTENCE_DISABLED"
        ),
        claim_id=proposal.previous.claim_id if proposal is not None else None,
        recorded_at_utc=datetime.now(timezone.utc),
    )
