"""Transient retention references and arithmetic; no measurement or transfer."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from decimal import Decimal, DecimalException, Inexact, MAX_EMAX, MIN_EMIN, Underflow, localcontext
from enum import Enum
from typing import Optional


class Step36ContractError(ValueError):
    """Raised when an input violates the STEP 3.6 contract."""


class KnowledgeTier(str, Enum):
    A = "A"
    B = "B"
    C = "C"


class TrustStatus(str, Enum):
    UNKNOWN = "UNKNOWN"


class ScoreDirection(str, Enum):
    HIGHER_IS_BETTER = "HIGHER_IS_BETTER"
    LOWER_IS_BETTER = "LOWER_IS_BETTER"


class ComparisonStatus(str, Enum):
    NOT_EVALUABLE = "NOT_EVALUABLE"
    BELOW_95_UNVERIFIED = "BELOW_95_UNVERIFIED"
    EQUAL_95_UNVERIFIED = "EQUAL_95_UNVERIFIED"
    ABOVE_95_UNVERIFIED = "ABOVE_95_UNVERIFIED"


class Operation(str, Enum):
    TRANSFER = "TRANSFER"
    WRITE = "WRITE"
    APPLY = "APPLY"


class GateStatus(str, Enum):
    BLOCKED = "BLOCKED"


def _optional_text(value: Optional[str], name: str) -> None:
    if value is not None and (not isinstance(value, str) or not value.strip()):
        raise Step36ContractError("{} must be non-empty text or None".format(name))


def _optional_version(value: Optional[int], name: str) -> None:
    if value is not None and (
        not isinstance(value, int) or isinstance(value, bool) or value < 1
    ):
        raise Step36ContractError("{} must be a positive integer or None".format(name))


@dataclass(frozen=True)
class MeasurementReference:
    reference_id: Optional[str]
    skill_id: Optional[str]
    skill_version: Optional[int]
    dataset_id: Optional[str]
    dataset_version: Optional[int]
    metric_id: Optional[str]
    metric_version: Optional[int]
    direction: Optional[ScoreDirection]
    value: Optional[Decimal]
    recorded_at_utc: Optional[datetime]

    def __post_init__(self) -> None:
        for name in ("reference_id", "skill_id", "dataset_id", "metric_id"):
            _optional_text(getattr(self, name), name)
        for name in ("skill_version", "dataset_version", "metric_version"):
            _optional_version(getattr(self, name), name)
        if self.direction is not None and not isinstance(self.direction, ScoreDirection):
            raise Step36ContractError("invalid score direction")
        if self.value is not None and not isinstance(self.value, Decimal):
            raise Step36ContractError("value must be Decimal or None")
        if self.recorded_at_utc is not None and (
            not isinstance(self.recorded_at_utc, datetime)
            or self.recorded_at_utc.tzinfo is None
            or self.recorded_at_utc.utcoffset() != timedelta(0)
        ):
            raise Step36ContractError("recorded_at_utc must be timezone-aware UTC")


@dataclass(frozen=True)
class SkillRetentionRecord:
    skill_id: Optional[str]
    skill_version: Optional[int]
    tier: Optional[KnowledgeTier]
    before: Optional[MeasurementReference]
    after: Optional[MeasurementReference]
    trust: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)

    def __post_init__(self) -> None:
        _optional_text(self.skill_id, "skill_id")
        _optional_version(self.skill_version, "skill_version")
        if self.tier is not None and not isinstance(self.tier, KnowledgeTier):
            raise Step36ContractError("invalid knowledge tier")
        for name in ("before", "after"):
            value = getattr(self, name)
            if value is not None and not isinstance(value, MeasurementReference):
                raise Step36ContractError("{} must be a measurement reference or None".format(name))


@dataclass(frozen=True)
class RetentionReport:
    skill_id: Optional[str]
    skill_version: Optional[int]
    status: ComparisonStatus
    reason_code: str
    recorded_at_utc: datetime
    trust: TrustStatus = field(default=TrustStatus.UNKNOWN, init=False)


def compare_retention(record: SkillRetentionRecord) -> RetentionReport:
    """Compare caller-supplied values, without verifying or performing measurements."""
    if not isinstance(record, SkillRetentionRecord):
        raise Step36ContractError("record must be a SkillRetentionRecord")

    def report(status: ComparisonStatus, reason: str) -> RetentionReport:
        return RetentionReport(
            record.skill_id, record.skill_version, status, reason, datetime.now(timezone.utc)
        )

    before = record.before
    after = record.after
    if record.skill_id is None or record.skill_version is None or record.tier is None:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_SKILL_UNKNOWN")
    if before is None or after is None:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_MEASUREMENT_UNKNOWN")
    fields = (
        "reference_id", "skill_id", "skill_version", "dataset_id", "dataset_version",
        "metric_id", "metric_version", "direction", "value", "recorded_at_utc",
    )
    if any(getattr(item, name) is None for item in (before, after) for name in fields):
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_MEASUREMENT_UNKNOWN")
    context_fields = (
        "skill_id", "skill_version", "dataset_id", "dataset_version",
        "metric_id", "metric_version", "direction",
    )
    if (
        before.skill_id != record.skill_id
        or before.skill_version != record.skill_version
        or any(getattr(before, name) != getattr(after, name) for name in context_fields)
    ):
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_CONTEXT_MISMATCH")
    if before.reference_id == after.reference_id:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_DUPLICATE_REFERENCE")
    if before.direction is not ScoreDirection.HIGHER_IS_BETTER:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_DIRECTION_UNSUPPORTED")

    before_time, after_time = before.recorded_at_utc, after.recorded_at_utc
    baseline, current = before.value, after.value
    if before_time is None or after_time is None or baseline is None or current is None:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_MEASUREMENT_UNKNOWN")
    if before_time >= after_time:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_TIME_ORDER_UNKNOWN")
    if not baseline.is_finite() or not current.is_finite() or baseline <= 0 or current < 0:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_INVALID_SCORE")
    try:
        with localcontext() as context:
            context.prec = max(len(baseline.as_tuple().digits), len(current.as_tuple().digits)) + 3
            context.Emax = MAX_EMAX
            context.Emin = MIN_EMIN
            context.clear_flags()
            left = current * Decimal(100)
            right = baseline * Decimal(95)
            if (
                not left.is_finite()
                or not right.is_finite()
                or context.flags[Inexact]
                or context.flags[Underflow]
            ):
                return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_ARITHMETIC_UNAVAILABLE")
            if left > right:
                status = ComparisonStatus.ABOVE_95_UNVERIFIED
            elif left == right:
                status = ComparisonStatus.EQUAL_95_UNVERIFIED
            else:
                status = ComparisonStatus.BELOW_95_UNVERIFIED
    except DecimalException:
        return report(ComparisonStatus.NOT_EVALUABLE, "STEP36_ARITHMETIC_UNAVAILABLE")
    return report(status, "STEP36_ARITHMETIC_ONLY")


@dataclass(frozen=True)
class GateDecision:
    status: GateStatus
    reason_code: str
    skill_id: Optional[str]
    recorded_at_utc: datetime


def check_operation(
    operation: Operation, record: Optional[SkillRetentionRecord], *, approved: Optional[bool] = None
) -> GateDecision:
    """Block transfer, writing and application regardless of a boolean approval."""
    if not isinstance(operation, Operation):
        raise Step36ContractError("invalid operation")
    if record is not None and not isinstance(record, SkillRetentionRecord):
        raise Step36ContractError("record must be a SkillRetentionRecord or None")
    if approved is not None and not isinstance(approved, bool):
        raise Step36ContractError("approved must be a boolean or None")
    return GateDecision(
        status=GateStatus.BLOCKED,
        reason_code="STEP36_SKILL_UNKNOWN" if record is None else "STEP36_OPERATION_DISABLED",
        skill_id=record.skill_id if record is not None else None,
        recorded_at_utc=datetime.now(timezone.utc),
    )
