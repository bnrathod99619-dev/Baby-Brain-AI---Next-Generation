"""Transient attention and queue references; no scheduling or execution."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional, Tuple


class Step38ContractError(ValueError):
    """Raised when an input violates the STEP 3.8 contract."""


class UnknownStatus(str, Enum):
    UNKNOWN = "UNKNOWN"


class DecisionStatus(str, Enum):
    BLOCKED = "BLOCKED"


class SafetyClaim(str, Enum):
    UNKNOWN = "UNKNOWN"
    DENIED = "DENIED"
    CLAIMED_SAFE = "CLAIMED_SAFE"


def _optional_text(value: Optional[str], name: str) -> None:
    if value is not None and (not isinstance(value, str) or not value.strip()):
        raise Step38ContractError("{} must be non-empty text or None".format(name))


@dataclass(frozen=True)
class AttentionReference:
    correlation_id: Optional[str]
    observation_ref: Optional[str]
    reported_priority: Optional[int]

    def __post_init__(self) -> None:
        _optional_text(self.correlation_id, "correlation_id")
        _optional_text(self.observation_ref, "observation_ref")
        if self.reported_priority is not None and (
            not isinstance(self.reported_priority, int)
            or isinstance(self.reported_priority, bool)
        ):
            raise Step38ContractError("reported_priority must be an integer or None")


@dataclass(frozen=True)
class AttentionReview:
    reference: Optional[AttentionReference]
    reason_code: str
    recorded_at_utc: datetime
    priority: UnknownStatus = field(default=UnknownStatus.UNKNOWN, init=False)
    truth: UnknownStatus = field(default=UnknownStatus.UNKNOWN, init=False)


def review_attention(reference: Optional[AttentionReference]) -> AttentionReview:
    """Keep caller-reported priority separate from truth and approved policy."""
    if reference is not None and not isinstance(reference, AttentionReference):
        raise Step38ContractError("reference must be an AttentionReference or None")
    if reference is None or reference.correlation_id is None or reference.observation_ref is None:
        reason = "STEP38_ATTENTION_UNKNOWN"
    else:
        reason = "STEP38_PRIORITY_POLICY_UNAPPROVED"
    return AttentionReview(reference, reason, datetime.now(timezone.utc))


@dataclass(frozen=True)
class BudgetReference:
    resource_id: Optional[str]
    limit: Optional[int]
    used: Optional[int]

    def __post_init__(self) -> None:
        _optional_text(self.resource_id, "resource_id")
        for name in ("limit", "used"):
            value = getattr(self, name)
            if value is not None and (
                not isinstance(value, int) or isinstance(value, bool) or value < 0
            ):
                raise Step38ContractError("{} must be a non-negative integer or None".format(name))


@dataclass(frozen=True)
class QueueReference:
    queue_id: Optional[str]
    item_ids: Optional[Tuple[str, ...]]

    def __post_init__(self) -> None:
        _optional_text(self.queue_id, "queue_id")
        if self.item_ids is None:
            return
        if not isinstance(self.item_ids, tuple):
            raise Step38ContractError("item_ids must be a tuple or None")
        for item_id in self.item_ids:
            if not isinstance(item_id, str) or not item_id.strip():
                raise Step38ContractError("item IDs must be non-empty text")
        if len(set(self.item_ids)) != len(self.item_ids):
            raise Step38ContractError("item IDs must be unique")


@dataclass(frozen=True)
class QueueDecision:
    reason_code: str
    queue_id: Optional[str]
    missing_item_ids: Tuple[str, ...]
    recorded_at_utc: datetime
    status: DecisionStatus = field(default=DecisionStatus.BLOCKED, init=False)
    fairness: UnknownStatus = field(default=UnknownStatus.UNKNOWN, init=False)


def check_queue(
    budget: Optional[BudgetReference],
    previous: Optional[QueueReference],
    proposed: Optional[QueueReference],
) -> QueueDecision:
    """Compare supplied references without creating or changing a queue."""
    if budget is not None and not isinstance(budget, BudgetReference):
        raise Step38ContractError("budget must be a BudgetReference or None")
    for name, value in (("previous", previous), ("proposed", proposed)):
        if value is not None and not isinstance(value, QueueReference):
            raise Step38ContractError("{} must be a QueueReference or None".format(name))

    queue_id = previous.queue_id if previous is not None else None
    missing: Tuple[str, ...] = ()
    if (
        previous is None or proposed is None
        or previous.queue_id is None or proposed.queue_id is None
        or previous.item_ids is None or proposed.item_ids is None
    ):
        reason = "STEP38_QUEUE_UNKNOWN"
    elif previous.queue_id != proposed.queue_id:
        reason = "STEP38_QUEUE_MISMATCH"
    else:
        proposed_ids = set(proposed.item_ids)
        missing = tuple(item_id for item_id in previous.item_ids if item_id not in proposed_ids)
        if missing:
            reason = "STEP38_QUEUE_ITEMS_MISSING"
        elif budget is None or budget.resource_id is None or budget.limit is None or budget.used is None:
            reason = "STEP38_BUDGET_UNKNOWN"
        elif budget.used >= budget.limit:
            reason = "STEP38_BUDGET_EXHAUSTED"
        else:
            reason = "STEP38_QUEUE_AND_BUDGET_UNVERIFIED"
    return QueueDecision(reason, queue_id, missing, datetime.now(timezone.utc))


@dataclass(frozen=True)
class ActionDecision:
    reason_code: str
    correlation_id: Optional[str]
    recorded_at_utc: datetime
    status: DecisionStatus = field(default=DecisionStatus.BLOCKED, init=False)


def check_action(
    reference: Optional[AttentionReference],
    safety: Optional[SafetyClaim],
    *,
    approved: Optional[bool] = None,
) -> ActionDecision:
    """Block action regardless of reported priority, safety claim or boolean."""
    if reference is not None and not isinstance(reference, AttentionReference):
        raise Step38ContractError("reference must be an AttentionReference or None")
    if safety is not None and not isinstance(safety, SafetyClaim):
        raise Step38ContractError("safety must be a SafetyClaim or None")
    if approved is not None and not isinstance(approved, bool):
        raise Step38ContractError("approved must be a boolean or None")
    if safety is SafetyClaim.DENIED:
        reason = "STEP38_SAFETY_DENIED"
    elif safety is None or safety is SafetyClaim.UNKNOWN:
        reason = "STEP38_SAFETY_UNKNOWN"
    else:
        reason = "STEP38_SAFETY_UNVERIFIED"
    correlation_id = reference.correlation_id if reference is not None else None
    return ActionDecision(reason, correlation_id, datetime.now(timezone.utc))
