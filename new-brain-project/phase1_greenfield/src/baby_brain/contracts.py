"""Immutable contracts shared by the Phase 1 Core modules."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import Optional, Protocol, Tuple
from uuid import uuid4


class ContractError(ValueError):
    """Raised when a value cannot satisfy a public contract."""


class ImplementationStatus(str, Enum):
    IMPLEMENTED = "IMPLEMENTED"
    NOT_IMPLEMENTED = "NOT_IMPLEMENTED"
    UNKNOWN = "UNKNOWN"


class OperationalStatus(str, Enum):
    IDLE = "IDLE"
    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    NOT_IMPLEMENTED = "NOT_IMPLEMENTED"
    UNKNOWN = "UNKNOWN"
    STALE = "STALE"
    UNAVAILABLE = "UNAVAILABLE"


class FreshnessStatus(str, Enum):
    FRESH = "FRESH"
    STALE = "STALE"
    UNKNOWN = "UNKNOWN"
    UNAVAILABLE = "UNAVAILABLE"


class ModuleId(str, Enum):
    PERCEPTION = "perception"
    ATTENTION = "attention"
    INNATE_CORE = "innate_core"
    SAFETY_GOVERNOR = "safety_governor"
    MEMORY_FOUNDATION = "memory_foundation"
    COORDINATOR = "coordinator"
    EVENT_TELEMETRY = "event_telemetry"
    CURIOSITY = "curiosity"
    REASONING = "reasoning"
    EXPERIMENT = "experiment"
    VERIFICATION = "verification"
    LEARNING = "learning"
    CONSOLIDATION = "consolidation"
    BODY_INTERFACE = "body_interface"


PHASE1_IMPLEMENTED_MODULES = (
    ModuleId.PERCEPTION.value,
    ModuleId.ATTENTION.value,
    ModuleId.INNATE_CORE.value,
    ModuleId.SAFETY_GOVERNOR.value,
    ModuleId.MEMORY_FOUNDATION.value,
    ModuleId.COORDINATOR.value,
    ModuleId.EVENT_TELEMETRY.value,
)

PHASE1_UNIMPLEMENTED_MODULES = (
    ModuleId.CURIOSITY.value,
    ModuleId.REASONING.value,
    ModuleId.EXPERIMENT.value,
    ModuleId.VERIFICATION.value,
    ModuleId.LEARNING.value,
    ModuleId.CONSOLIDATION.value,
    ModuleId.BODY_INTERFACE.value,
)

_SAFE_TELEMETRY_PAYLOAD_KEYS = frozenset(
    (
        "observation_id",
        "modality",
        "attention_status",
        "memory_status",
        "request_id",
        "outcome",
        "policy_version",
    )
)


class ActionKind(str, Enum):
    READ_ONLY_MEMORY = "READ_ONLY_MEMORY"
    LOCAL_COMPUTATION = "LOCAL_COMPUTATION"
    OBSERVATION_PERSIST = "OBSERVATION_PERSIST"
    EXTERNAL_ACTION = "EXTERNAL_ACTION"
    UNKNOWN = "UNKNOWN"


class SafetyOutcome(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    DEFER = "DEFER"


class RoutingRecommendation(str, Enum):
    PROCESS_NOW = "PROCESS_NOW"
    QUEUE = "QUEUE"
    DEFER = "DEFER"
    UNKNOWN = "UNKNOWN"


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def new_id() -> str:
    return str(uuid4())


def _require_nonempty(value: str, field_name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ContractError("{} must be a non-empty string".format(field_name))


def _require_utc(value: datetime, field_name: str) -> None:
    if not isinstance(value, datetime):
        raise ContractError("{} must be a datetime".format(field_name))
    if value.tzinfo is None or value.utcoffset() != timedelta(0):
        raise ContractError("{} must be timezone-aware UTC".format(field_name))


def _require_schema_version(value: int, expected: int = 1) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value != expected:
        raise ContractError(
            "unsupported schema_version; expected {}".format(expected)
        )


@dataclass(frozen=True)
class SourceProvenance:
    source_id: str
    producer: str
    acquisition_method: str
    acquired_at_utc: datetime
    context_ref: Optional[str] = None
    uncertainty: Optional[str] = None
    body_id: Optional[str] = None
    body_provenance_status: str = "UNKNOWN"
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.source_id, "source_id")
        _require_nonempty(self.producer, "producer")
        _require_nonempty(self.acquisition_method, "acquisition_method")
        _require_utc(self.acquired_at_utc, "acquired_at_utc")
        _require_nonempty(self.body_provenance_status, "body_provenance_status")


@dataclass(frozen=True)
class InputEnvelope:
    input_id: str
    text: str
    received_at_utc: datetime
    source: SourceProvenance
    context_ref: Optional[str] = None
    user_priority: Optional[int] = None
    consent_scope: str = "LOCAL_PROCESSING_ONLY"
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.input_id, "input_id")
        if not isinstance(self.text, str):
            raise ContractError("text must be a string")
        _require_utc(self.received_at_utc, "received_at_utc")
        if not isinstance(self.source, SourceProvenance):
            raise ContractError("source must be SourceProvenance")
        if self.user_priority is not None and (
            not isinstance(self.user_priority, int) or isinstance(self.user_priority, bool)
        ):
            raise ContractError("user_priority must be an integer or None")
        _require_nonempty(self.consent_scope, "consent_scope")


@dataclass(frozen=True)
class Observation:
    observation_id: str
    input_id: str
    original_text: str
    normalized_text: str
    modality: str
    quality_status: str
    uncertainty: Optional[str]
    source: SourceProvenance
    context_ref: Optional[str]
    created_at_utc: datetime
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.observation_id, "observation_id")
        _require_nonempty(self.input_id, "input_id")
        if not isinstance(self.original_text, str) or not isinstance(self.normalized_text, str):
            raise ContractError("observation text fields must be strings")
        _require_nonempty(self.modality, "modality")
        _require_nonempty(self.quality_status, "quality_status")
        if not isinstance(self.source, SourceProvenance):
            raise ContractError("source must be SourceProvenance")
        _require_utc(self.created_at_utc, "created_at_utc")


@dataclass(frozen=True)
class AttentionAssessment:
    observation_id: str
    factors: Tuple[Tuple[str, Optional[float]], ...]
    routing: RoutingRecommendation
    rationale: str
    memory_snapshot_ref: Optional[str]
    assessed_at_utc: datetime
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.observation_id, "observation_id")
        _require_nonempty(self.rationale, "rationale")
        if not isinstance(self.routing, RoutingRecommendation):
            raise ContractError("routing is invalid")
        _require_utc(self.assessed_at_utc, "assessed_at_utc")
        for name, value in self.factors:
            _require_nonempty(name, "factor name")
            if value is not None and (
                not isinstance(value, (int, float)) or isinstance(value, bool)
            ):
                raise ContractError("factor values must be numeric or None")


@dataclass(frozen=True)
class SafetyRequest:
    request_id: str
    action_kind: ActionKind
    target: str
    policy_version: str
    risk_evidence: Optional[str]
    requires_human_approval: bool
    approval_verified: Optional[bool] = None
    requested_at_utc: datetime = field(default_factory=utc_now)
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.request_id, "request_id")
        if not isinstance(self.action_kind, ActionKind):
            raise ContractError("action_kind must be an ActionKind")
        _require_nonempty(self.target, "target")
        _require_nonempty(self.policy_version, "policy_version")
        if not isinstance(self.requires_human_approval, bool):
            raise ContractError("requires_human_approval must be a boolean")
        if self.approval_verified is not None and not isinstance(
            self.approval_verified, bool
        ):
            raise ContractError("approval_verified must be a boolean or None")
        _require_utc(self.requested_at_utc, "requested_at_utc")


@dataclass(frozen=True)
class SafetyDecision:
    request_id: str
    outcome: SafetyOutcome
    reason: str
    policy_version: str
    decided_at_utc: datetime
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.request_id, "request_id")
        if not isinstance(self.outcome, SafetyOutcome):
            raise ContractError("outcome is invalid")
        _require_nonempty(self.reason, "reason")
        _require_nonempty(self.policy_version, "policy_version")
        _require_utc(self.decided_at_utc, "decided_at_utc")


@dataclass(frozen=True)
class ModuleStatus:
    module_id: str
    implementation_status: ImplementationStatus
    operational_status: OperationalStatus
    evidence_source: str
    last_observed_at_utc: Optional[datetime] = None
    reason: Optional[str] = None
    schema_version: int = 1
    correlation_id: Optional[str] = None

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.module_id, "module_id")
        _require_nonempty(self.evidence_source, "evidence_source")
        if not isinstance(self.implementation_status, ImplementationStatus):
            raise ContractError("implementation_status is invalid")
        if not isinstance(self.operational_status, OperationalStatus):
            raise ContractError("operational_status is invalid")
        if self.last_observed_at_utc is not None:
            _require_utc(self.last_observed_at_utc, "last_observed_at_utc")
        if self.correlation_id is not None:
            _require_nonempty(self.correlation_id, "correlation_id")
        if self.operational_status in (
            OperationalStatus.ACTIVE,
            OperationalStatus.COMPLETED,
            OperationalStatus.FAILED,
        ):
            if self.correlation_id is None:
                raise ContractError(
                    "ACTIVE and terminal statuses require a correlation_id"
                )
            if self.last_observed_at_utc is None:
                raise ContractError(
                    "ACTIVE and terminal statuses require an observation timestamp"
                )
        if (
            self.operational_status == OperationalStatus.ACTIVE
            and self.implementation_status != ImplementationStatus.IMPLEMENTED
        ):
            raise ContractError("only implemented modules can be ACTIVE")


@dataclass(frozen=True)
class CoreEvent:
    event_id: str
    event_type: str
    module_id: str
    correlation_id: str
    occurred_at_utc: datetime
    status: OperationalStatus
    reason_code: Optional[str] = None
    payload: Tuple[Tuple[str, str], ...] = ()
    stream_id: Optional[str] = None
    epoch_id: Optional[str] = None
    sequence: Optional[int] = None
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.event_id, "event_id")
        _require_nonempty(self.event_type, "event_type")
        _require_nonempty(self.module_id, "module_id")
        _require_nonempty(self.correlation_id, "correlation_id")
        _require_event_code(self.event_type, "event_type")
        _require_utc(self.occurred_at_utc, "occurred_at_utc")
        if not isinstance(self.status, OperationalStatus):
            raise ContractError("event status is invalid")
        if self.reason_code is not None:
            _require_event_code(self.reason_code, "reason_code")
        for key, value in self.payload:
            _require_nonempty(key, "payload key")
            if not isinstance(value, str):
                raise ContractError("event payload values must be strings")
            if key not in _SAFE_TELEMETRY_PAYLOAD_KEYS:
                raise ContractError("telemetry payload key is not allowlisted")
        identity = (self.stream_id, self.epoch_id, self.sequence)
        if any(value is not None for value in identity):
            if any(value is None for value in identity):
                raise ContractError("published event identity must be complete")
            if self.stream_id is not None:
                _require_nonempty(self.stream_id, "stream_id")
            if self.epoch_id is not None:
                _require_nonempty(self.epoch_id, "epoch_id")
        if self.sequence is not None and (
            not isinstance(self.sequence, int)
            or isinstance(self.sequence, bool)
            or self.sequence < 1
        ):
            raise ContractError("sequence must be positive")


@dataclass(frozen=True)
class EventCursor:
    stream_id: str
    epoch_id: str
    sequence: int
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.stream_id, "stream_id")
        _require_nonempty(self.epoch_id, "epoch_id")
        if (
            not isinstance(self.sequence, int)
            or isinstance(self.sequence, bool)
            or self.sequence < 0
        ):
            raise ContractError("cursor sequence cannot be negative")


@dataclass(frozen=True)
class CapabilityManifest:
    manifest_version: str
    generated_at_utc: datetime
    modules: Tuple[ModuleStatus, ...]
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.manifest_version, "manifest_version")
        _require_utc(self.generated_at_utc, "generated_at_utc")
        ids = [module.module_id for module in self.modules]
        if len(ids) != len(set(ids)):
            raise ContractError("module IDs in a capability manifest must be unique")


@dataclass(frozen=True)
class TelemetrySnapshot:
    stream_id: str
    epoch_id: str
    sequence: int
    captured_at_utc: datetime
    freshness: FreshnessStatus
    modules: Tuple[ModuleStatus, ...]
    stream_exhausted: bool = False
    schema_version: int = 2

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, expected=2)
        _require_nonempty(self.stream_id, "stream_id")
        _require_nonempty(self.epoch_id, "epoch_id")
        if (
            not isinstance(self.sequence, int)
            or isinstance(self.sequence, bool)
            or self.sequence < 0
        ):
            raise ContractError("snapshot sequence cannot be negative")
        _require_utc(self.captured_at_utc, "captured_at_utc")
        if not isinstance(self.freshness, FreshnessStatus):
            raise ContractError("snapshot freshness is invalid")
        if not isinstance(self.stream_exhausted, bool):
            raise ContractError("stream_exhausted must be a boolean")
        ids = [module.module_id for module in self.modules]
        if len(ids) != len(set(ids)):
            raise ContractError("module IDs in a snapshot must be unique")


@dataclass(frozen=True)
class EventBatch:
    events: Tuple[CoreEvent, ...]
    next_cursor: EventCursor
    freshness: FreshnessStatus
    reason: Optional[str] = None
    stream_exhausted: bool = False
    schema_version: int = 2

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version, expected=2)
        if not isinstance(self.freshness, FreshnessStatus):
            raise ContractError("event batch freshness is invalid")
        if not isinstance(self.stream_exhausted, bool):
            raise ContractError("stream_exhausted must be a boolean")
        previous = None
        ids = set()
        for event in self.events:
            if (
                event.stream_id != self.next_cursor.stream_id
                or event.epoch_id != self.next_cursor.epoch_id
                or event.sequence is None
                or event.sequence > self.next_cursor.sequence
                or event.event_id in ids
                or (previous is not None and event.sequence != previous + 1)
            ):
                raise ContractError("event batch identity or ordering is invalid")
            ids.add(event.event_id)
            previous = event.sequence
        if previous is not None and previous != self.next_cursor.sequence:
            raise ContractError("event batch cursor does not match the final event")


@dataclass(frozen=True)
class MemorySnapshot:
    snapshot_id: str
    created_at_utc: datetime
    version: str
    observations: Tuple[Observation, ...] = ()
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.snapshot_id, "snapshot_id")
        _require_nonempty(self.version, "version")
        _require_utc(self.created_at_utc, "created_at_utc")


@dataclass(frozen=True)
class OperationError:
    code: str
    module_id: str
    message: str
    correlation_id: str
    retryable: bool
    schema_version: int = 1

    def __post_init__(self) -> None:
        _require_schema_version(self.schema_version)
        _require_nonempty(self.code, "code")
        _require_nonempty(self.module_id, "module_id")
        _require_nonempty(self.message, "message")
        _require_nonempty(self.correlation_id, "correlation_id")
        if not isinstance(self.retryable, bool):
            raise ContractError("retryable must be a boolean")


class ReadOnlyTelemetryReader(Protocol):
    """Read-only in-process interface; it defines no transport or write method."""

    def read_snapshot(self) -> TelemetrySnapshot:
        ...

    def read_capabilities(self) -> CapabilityManifest:
        ...

    def subscribe(self, after: EventCursor) -> EventBatch:
        ...


def create_event(
    event_type: str,
    module_id: str,
    correlation_id: str,
    status: OperationalStatus,
    reason_code: Optional[str] = None,
    payload: Tuple[Tuple[str, str], ...] = (),
) -> CoreEvent:
    return CoreEvent(
        event_id=new_id(),
        event_type=event_type,
        module_id=module_id,
        correlation_id=correlation_id,
        occurred_at_utc=utc_now(),
        status=status,
        reason_code=reason_code,
        payload=payload,
    )


def _require_event_code(value: str, field_name: str) -> None:
    _require_nonempty(value, field_name)
    if len(value) > 80 or any(
        character not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_"
        for character in value
    ):
        raise ContractError("{} must be a stable uppercase code".format(field_name))
