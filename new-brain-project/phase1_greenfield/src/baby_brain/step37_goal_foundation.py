"""Transient caller-supplied goal drafts; no execution or persistence."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Optional, Tuple


class Step37ContractError(ValueError):
    """Raised when an input violates the STEP 3.7 contract."""


class GoalStatus(str, Enum):
    DRAFT = "DRAFT"
    BLOCKED = "BLOCKED"


class TrustStatus(str, Enum):
    UNKNOWN = "UNKNOWN"


class GoalAction(str, Enum):
    EXECUTE = "EXECUTE"
    EXPERIMENT = "EXPERIMENT"
    EXTERNAL_SERVICE = "EXTERNAL_SERVICE"
    DEVICE = "DEVICE"
    DATABASE_WRITE = "DATABASE_WRITE"


def _optional_text(value: Optional[str], name: str) -> None:
    if value is not None and (not isinstance(value, str) or not value.strip()):
        raise Step37ContractError("{} must be non-empty text or None".format(name))


@dataclass(frozen=True)
class GoalRequest:
    goal_id: Optional[str]
    goal: Optional[str]
    reason: Optional[str]
    question_ref: Optional[str]
    evidence_refs: Tuple[str, ...]

    def __post_init__(self) -> None:
        for name in ("goal_id", "goal", "reason", "question_ref"):
            _optional_text(getattr(self, name), name)
        if not isinstance(self.evidence_refs, tuple):
            raise Step37ContractError("evidence_refs must be a tuple")
        for evidence_ref in self.evidence_refs:
            if not isinstance(evidence_ref, str) or not evidence_ref.strip():
                raise Step37ContractError("evidence references must be non-empty text")
        refs = tuple(ref.strip() for ref in self.evidence_refs)
        if len(set(refs)) != len(refs):
            raise Step37ContractError("evidence references must be unique")


def _missing_reason(request: GoalRequest) -> Optional[str]:
    if request.goal_id is None or request.goal is None or request.reason is None:
        return "STEP37_GOAL_UNKNOWN"
    if request.question_ref is None and not request.evidence_refs:
        return "STEP37_SOURCE_UNKNOWN"
    return None


@dataclass(frozen=True)
class GoalDraft:
    request: GoalRequest
    status: GoalStatus = field(default=GoalStatus.DRAFT, init=False)
    trust: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.request, GoalRequest):
            raise Step37ContractError("request must be a GoalRequest")
        reason = _missing_reason(self.request)
        if reason is not None:
            raise Step37ContractError(reason)


@dataclass(frozen=True)
class GoalResult:
    status: GoalStatus
    reason_code: str
    goal_id: Optional[str]
    recorded_at_utc: datetime
    draft: Optional[GoalDraft] = None
    trust: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)

    def __post_init__(self) -> None:
        if not isinstance(self.status, GoalStatus):
            raise Step37ContractError("invalid goal status")
        if not isinstance(self.reason_code, str) or not self.reason_code.strip():
            raise Step37ContractError("reason_code must be non-empty text")
        _optional_text(self.goal_id, "goal_id")
        if (
            not isinstance(self.recorded_at_utc, datetime)
            or self.recorded_at_utc.tzinfo is None
            or self.recorded_at_utc.utcoffset() != timedelta(0)
        ):
            raise Step37ContractError("recorded_at_utc must be timezone-aware UTC")
        if self.status is GoalStatus.DRAFT:
            if not isinstance(self.draft, GoalDraft):
                raise Step37ContractError("DRAFT requires a goal draft")
            if self.goal_id != self.draft.request.goal_id:
                raise Step37ContractError("goal_id does not match the draft")
        elif self.draft is not None:
            raise Step37ContractError("BLOCKED must not carry a draft")


def prepare_goal(request: Optional[GoalRequest]) -> GoalResult:
    """Record a proposal without verifying its source or claiming progress."""
    if request is not None and not isinstance(request, GoalRequest):
        raise Step37ContractError("request must be a GoalRequest or None")
    if request is None:
        return GoalResult(
            GoalStatus.BLOCKED, "STEP37_GOAL_UNKNOWN", None, datetime.now(timezone.utc)
        )
    goal_id = request.goal_id
    reason = _missing_reason(request)
    if reason is not None:
        return GoalResult(GoalStatus.BLOCKED, reason, goal_id, datetime.now(timezone.utc))
    return GoalResult(
        GoalStatus.DRAFT,
        "STEP37_DRAFT_UNVERIFIED",
        goal_id,
        datetime.now(timezone.utc),
        GoalDraft(request),
    )


def check_goal_action(
    action: Optional[GoalAction], draft: Optional[GoalDraft], *, approved: Optional[bool] = None
) -> GoalResult:
    """Block every action; a caller-supplied boolean is not approval."""
    if action is not None and not isinstance(action, GoalAction):
        raise Step37ContractError("action must be a GoalAction or None")
    if draft is not None and not isinstance(draft, GoalDraft):
        raise Step37ContractError("draft must be a GoalDraft or None")
    if approved is not None and not isinstance(approved, bool):
        raise Step37ContractError("approved must be a boolean or None")
    if draft is None:
        reason = "STEP37_DRAFT_UNKNOWN"
    elif action is None:
        reason = "STEP37_ACTION_UNKNOWN"
    else:
        reason = "STEP37_EXECUTION_DISABLED"
    return GoalResult(
        GoalStatus.BLOCKED,
        reason,
        draft.request.goal_id if draft is not None else None,
        datetime.now(timezone.utc),
    )
