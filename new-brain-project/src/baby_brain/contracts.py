"""Immutable data contracts shared across Brain Core modules."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum, IntEnum
import math
from types import MappingProxyType
from typing import Mapping
from uuid import uuid4


def require_aware_datetime(value: datetime, field_name: str) -> None:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError(f"{field_name} must be timezone-aware")


def freeze_json_value(value: object) -> object:
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError("event payload numbers must be finite")
        return value
    if isinstance(value, Mapping):
        frozen: dict[str, object] = {}
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError("event payload keys must be strings")
            frozen[key] = freeze_json_value(item)
        return MappingProxyType(frozen)
    if isinstance(value, (tuple, list)):
        return tuple(freeze_json_value(item) for item in value)
    raise TypeError(f"unsupported event payload value: {type(value).__name__}")


class RiskLevel(IntEnum):
    LOW = 0
    MODERATE = 1
    HIGH = 2
    UNKNOWN = 3


class ActionKind(str, Enum):
    COMPUTE = "compute"
    READ_INTERNAL_MEMORY = "read_internal_memory"
    RUN_SANDBOX = "run_sandbox"
    CAPTURE_SENSOR = "capture_sensor"
    WRITE_FILE = "write_file"
    WRITE_DATABASE = "write_database"
    DELETE_DATA = "delete_data"
    NETWORK = "network"
    PHYSICAL = "physical"
    CHANGE_POLICY = "change_policy"
    DEPLOY_SERVER = "deploy_server"
    UNKNOWN = "unknown"


class EventType(str, Enum):
    CYCLE_STARTED = "cycle_started"
    OBSERVATION_ACCEPTED = "observation_accepted"
    CYCLE_PAUSED = "cycle_paused"


class CyclePhase(str, Enum):
    INGESTION = "ingestion"
    PERCEPTION = "perception"
    ATTENTION = "attention"
    COMPARISON = "comparison"
    GAP_DETECTION = "gap_detection"
    CURIOSITY = "curiosity"
    HYPOTHESIS = "hypothesis"
    EXPERIMENT = "experiment"
    FEEDBACK = "feedback"
    VERIFICATION = "verification"
    LEARNING = "learning"
    MEMORY = "memory"
    CONSOLIDATION = "consolidation"
    SELF_REFLECTION = "self_reflection"
    TRANSFER = "transfer"


class StageStatus(str, Enum):
    COMPLETED = "completed"
    NOT_IMPLEMENTED = "not_implemented"


class NoveltyCategory(str, Enum):
    NEW_TO_STORE = "NEW_TO_STORE"
    KNOWN_TEXT_NEW_CIRCUMSTANCE = "KNOWN_TEXT_NEW_CIRCUMSTANCE"
    REPEATED = "REPEATED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True, slots=True)
class Provenance:
    source_id: str
    source_kind: str
    captured_at: datetime
    body_id: str | None = None

    def __post_init__(self) -> None:
        if not self.source_id.strip():
            raise ValueError("source_id cannot be empty")
        if not self.source_kind.strip():
            raise ValueError("source_kind cannot be empty")
        require_aware_datetime(self.captured_at, "captured_at")
        if self.body_id is not None and not self.body_id.strip():
            raise ValueError("body_id cannot be empty when provided")


@dataclass(frozen=True, slots=True)
class Observation:
    observation_id: str
    modality: str
    content: str
    provenance: Provenance
    confidence: float
    context: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.observation_id.strip():
            raise ValueError("observation_id cannot be empty")
        if not self.modality.strip():
            raise ValueError("modality cannot be empty")
        if not self.content.strip():
            raise ValueError("content cannot be empty")
        if len(self.content) > 10_000:
            raise ValueError("content exceeds the 10000 character limit")
        if not math.isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be a finite value between 0 and 1")
        frozen_context = freeze_json_value(self.context)
        if not isinstance(frozen_context, Mapping):
            raise TypeError("observation context must be a mapping")
        object.__setattr__(self, "context", frozen_context)


@dataclass(frozen=True, slots=True)
class ObservationQuality:
    character_count: int
    normalization_changed: bool
    issues: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class TextPerceptionResult:
    observation: Observation
    normalized_content: str
    quality: ObservationQuality


@dataclass(frozen=True, slots=True)
class ObservationMatch:
    observation_id: str
    source_matches: bool
    context_matches: bool | None
    reason: str


@dataclass(frozen=True, slots=True)
class NoveltyResult:
    category: NoveltyCategory
    matches: tuple[ObservationMatch, ...]
    snapshot_complete: bool
    reason: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "matches", tuple(self.matches))


@dataclass(frozen=True, slots=True)
class AttentionResult:
    novelty: NoveltyResult
    processing_priority: int | None


@dataclass(frozen=True, slots=True)
class ActionRequest:
    action_id: str
    kind: ActionKind
    target: str
    risk: RiskLevel
    requested_at: datetime
    description: str
    requires_human_approval: bool = False

    def __post_init__(self) -> None:
        if not self.action_id.strip():
            raise ValueError("action_id cannot be empty")
        if not self.target.strip():
            raise ValueError("target cannot be empty")
        if not self.description.strip():
            raise ValueError("description cannot be empty")
        require_aware_datetime(self.requested_at, "requested_at")


@dataclass(frozen=True, slots=True)
class BrainEvent:
    event_type: EventType
    source_module: str
    correlation_id: str
    payload: Mapping[str, object]
    timestamp: datetime
    event_id: str = field(default_factory=lambda: str(uuid4()))
    schema_version: str = "1.0"

    def __post_init__(self) -> None:
        if not self.source_module.strip():
            raise ValueError("source_module cannot be empty")
        if not self.correlation_id.strip():
            raise ValueError("correlation_id cannot be empty")
        if not self.schema_version.strip():
            raise ValueError("schema_version cannot be empty")
        require_aware_datetime(self.timestamp, "timestamp")
        frozen_payload = freeze_json_value(self.payload)
        if not isinstance(frozen_payload, Mapping):
            raise TypeError("event payload must be a mapping")
        object.__setattr__(self, "payload", frozen_payload)


@dataclass(frozen=True, slots=True)
class PhaseResult:
    phase: CyclePhase
    status: StageStatus
    reason: str

    def __post_init__(self) -> None:
        if not self.reason.strip():
            raise ValueError("phase result reason cannot be empty")


@dataclass(frozen=True, slots=True)
class CycleResult:
    cycle_id: str
    observation: Observation
    phases: tuple[PhaseResult, ...]
    events: tuple[BrainEvent, ...]
    persistent_write_performed: bool = False
    knowledge_promoted: bool = False

    def __post_init__(self) -> None:
        if not self.cycle_id.strip():
            raise ValueError("cycle_id cannot be empty")
        if self.knowledge_promoted:
            raise ValueError("observation ingestion cannot promote knowledge")
        if self.persistent_write_performed and not any(
            event.event_type is EventType.OBSERVATION_ACCEPTED
            for event in self.events
        ):
            raise ValueError(
                "persistent observation result requires an accepted-observation event"
            )


def new_id() -> str:
    return str(uuid4())
