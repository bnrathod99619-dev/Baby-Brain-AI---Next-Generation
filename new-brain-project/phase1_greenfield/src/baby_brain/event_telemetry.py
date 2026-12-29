"""Bounded in-process telemetry; no persistence or network listener."""

from __future__ import annotations

from collections import deque
from dataclasses import replace
from threading import RLock
from time import monotonic
from typing import Deque, Dict, Optional, Tuple

from .contracts import (
    CapabilityManifest,
    CoreEvent,
    EventBatch,
    EventCursor,
    FreshnessStatus,
    ImplementationStatus,
    ModuleId,
    ModuleStatus,
    OperationalStatus,
    ReadOnlyTelemetryReader,
    TelemetrySnapshot,
    utc_now,
    new_id,
)

_ACTIVE_FRESHNESS_SECONDS = 60.0
_MAX_TRACKED_EVENT_IDS = 50
_MAX_INCOMPLETE_CYCLES = 10


class _ReadOnlyTelemetryView:
    def __init__(self, source: InMemoryEventTelemetry) -> None:
        self.__source = source

    def read_snapshot(self) -> TelemetrySnapshot:
        return self.__source.read_snapshot()

    def read_capabilities(self) -> CapabilityManifest:
        return self.__source.read_capabilities()

    def subscribe(self, after: EventCursor) -> EventBatch:
        return self.__source.subscribe(after)


def create_phase1_manifest() -> CapabilityManifest:
    modules = []
    for module_id in (
        ModuleId.PERCEPTION.value,
        ModuleId.ATTENTION.value,
        ModuleId.INNATE_CORE.value,
        ModuleId.SAFETY_GOVERNOR.value,
        ModuleId.MEMORY_FOUNDATION.value,
        ModuleId.COORDINATOR.value,
        ModuleId.EVENT_TELEMETRY.value,
    ):
        unavailable = module_id == ModuleId.MEMORY_FOUNDATION.value
        modules.append(
            ModuleStatus(
                module_id=module_id,
                implementation_status=ImplementationStatus.IMPLEMENTED,
                operational_status=(
                    OperationalStatus.UNAVAILABLE
                    if unavailable
                    else OperationalStatus.UNKNOWN
                ),
                evidence_source="phase1_source_capability_manifest",
                reason=(
                    "Persistence is disabled."
                    if unavailable
                    else "No runtime transition has been observed."
                ),
            )
        )
    for module_id in (
        ModuleId.CURIOSITY.value,
        ModuleId.REASONING.value,
        ModuleId.EXPERIMENT.value,
        ModuleId.VERIFICATION.value,
        ModuleId.LEARNING.value,
        ModuleId.CONSOLIDATION.value,
        ModuleId.BODY_INTERFACE.value,
    ):
        modules.append(
            ModuleStatus(
                module_id=module_id,
                implementation_status=ImplementationStatus.NOT_IMPLEMENTED,
                operational_status=OperationalStatus.NOT_IMPLEMENTED,
                evidence_source="phase1_scope_manifest",
                reason="Outside the approved Phase 1 implementation scope.",
            )
        )
    return CapabilityManifest(
        manifest_version="phase1-capabilities-v1",
        generated_at_utc=utc_now(),
        modules=tuple(modules),
    )


class InMemoryEventTelemetry:
    """Thread-safe reader retaining the full 50-ID Stream event budget."""

    def __init__(
        self, capacity: int, manifest: Optional[CapabilityManifest] = None
    ) -> None:
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        if capacity < _MAX_TRACKED_EVENT_IDS:
            raise ValueError(
                "capacity must retain all 50 event IDs permitted per Stream"
            )
        self._capacity = capacity
        self._stream_id = new_id()
        self._epoch_id = new_id()
        self._sequence = 0
        self._events: Deque[CoreEvent] = deque(maxlen=capacity)
        self._event_ids = set()
        self._lock = RLock()
        self._manifest = manifest or create_phase1_manifest()
        self._latest: Dict[str, ModuleStatus] = {
            module.module_id: (
                replace(
                    module,
                    operational_status=OperationalStatus.STALE,
                    reason="ACTIVE state has no observed event.",
                )
                if module.operational_status == OperationalStatus.ACTIVE
                else module
            )
            for module in self._manifest.modules
        }
        self._active: Dict[str, Dict[str, Tuple[CoreEvent, float]]] = {}
        self._expired: Dict[str, Dict[str, CoreEvent]] = {}
        self._protocol_stale_reason: Optional[str] = None

    def _expire_active(self, now: float) -> None:
        for module_id, cycles in list(self._active.items()):
            expired = [
                (correlation_id, event, observed)
                for correlation_id, (event, observed) in cycles.items()
                if now - observed >= _ACTIVE_FRESHNESS_SECONDS
            ]
            for correlation_id, event, _ in expired:
                self._expired.setdefault(module_id, {})[correlation_id] = event
                del cycles[correlation_id]
            if cycles:
                event, _ = max(cycles.values(), key=lambda item: item[1])
                self._latest[module_id] = self._event_status(event)
            elif expired:
                event, _ = max(
                    ((event, observed) for _, event, observed in expired),
                    key=lambda item: item[1],
                )
                self._latest[module_id] = replace(
                    self._event_status(event),
                    operational_status=OperationalStatus.STALE,
                    reason="ACTIVE observation expired before a terminal event.",
                )
                del self._active[module_id]

    @staticmethod
    def _event_status(event: CoreEvent) -> ModuleStatus:
        return ModuleStatus(
            module_id=event.module_id,
            implementation_status=ImplementationStatus.IMPLEMENTED,
            operational_status=event.status,
            evidence_source=event.event_id,
            last_observed_at_utc=event.occurred_at_utc,
            reason=event.reason_code,
            correlation_id=event.correlation_id,
        )

    def publish(self, event: CoreEvent) -> CoreEvent:
        if not isinstance(event, CoreEvent):
            raise TypeError("event must be a CoreEvent")
        with self._lock:
            self._expire_active(monotonic())
            if (
                event.stream_id is not None
                or event.epoch_id is not None
                or event.sequence is not None
            ):
                raise ValueError("only unpublished events can be published")
            if event.event_id in self._event_ids:
                self._protocol_stale_reason = "DUPLICATE_EVENT_ID"
                raise ValueError("duplicate event ID")
            if len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS:
                raise RuntimeError("STREAM_EVENT_ID_LIMIT_REACHED: stream is exhausted")
            if event.status == OperationalStatus.ACTIVE:
                correlations = {
                    correlation_id
                    for cycles in self._active.values()
                    for correlation_id in cycles
                }
                correlations.update(
                    correlation_id
                    for cycles in self._expired.values()
                    for correlation_id in cycles
                )
                if (
                    event.correlation_id not in correlations
                    and len(correlations) >= _MAX_INCOMPLETE_CYCLES
                ):
                    raise RuntimeError("INCOMPLETE_CYCLE_LIMIT_REACHED")
            capability = next(
                (
                    module
                    for module in self._manifest.modules
                    if module.module_id == event.module_id
                ),
                None,
            )
            if capability is None:
                raise ValueError("event module is absent from the capability manifest")
            if capability.implementation_status != ImplementationStatus.IMPLEMENTED:
                raise ValueError("unimplemented modules cannot emit runtime events")
            self._sequence += 1
            sequenced = replace(
                event,
                stream_id=self._stream_id,
                epoch_id=self._epoch_id,
                sequence=self._sequence,
            )
            self._events.append(sequenced)
            self._event_ids.add(event.event_id)
            cycles = self._active.get(event.module_id)
            expired = self._expired.get(event.module_id)
            if event.status == OperationalStatus.ACTIVE:
                cycles = self._active.setdefault(event.module_id, {})
                cycles[event.correlation_id] = (sequenced, monotonic())
                if expired:
                    expired.pop(event.correlation_id, None)
            elif event.status in (
                OperationalStatus.COMPLETED,
                OperationalStatus.FAILED,
            ):
                if cycles:
                    cycles.pop(event.correlation_id, None)
                    if not cycles:
                        del self._active[event.module_id]
                if expired:
                    expired.pop(event.correlation_id, None)
            if expired is not None and not expired:
                del self._expired[event.module_id]
            if cycles:
                active_event, _ = max(cycles.values(), key=lambda item: item[1])
                self._latest[event.module_id] = self._event_status(active_event)
            elif expired:
                expired_event = next(reversed(expired.values()))
                self._latest[event.module_id] = replace(
                    self._event_status(expired_event),
                    operational_status=OperationalStatus.STALE,
                    reason="An earlier cycle expired without a terminal event.",
                )
            else:
                self._latest[event.module_id] = self._event_status(sequenced)
            return sequenced

    def read_snapshot(self) -> TelemetrySnapshot:
        with self._lock:
            self._expire_active(monotonic())
            if self._protocol_stale_reason or self._expired or any(
                status.operational_status == OperationalStatus.STALE
                for status in self._latest.values()
            ):
                freshness = FreshnessStatus.STALE
            else:
                freshness = FreshnessStatus.FRESH
            return TelemetrySnapshot(
                stream_id=self._stream_id,
                epoch_id=self._epoch_id,
                sequence=self._sequence,
                captured_at_utc=utc_now(),
                freshness=freshness,
                modules=tuple(
                    self._latest[module_id]
                    for module_id in sorted(self._latest)
                ),
                stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
            )

    def read_capabilities(self) -> CapabilityManifest:
        return self._manifest

    def read_only_view(self) -> ReadOnlyTelemetryReader:
        return _ReadOnlyTelemetryView(self)

    def subscribe(self, after: EventCursor) -> EventBatch:
        with self._lock:
            self._expire_active(monotonic())
            current_cursor = EventCursor(
                stream_id=self._stream_id,
                epoch_id=self._epoch_id,
                sequence=self._sequence,
            )
            if after.stream_id != self._stream_id or after.epoch_id != self._epoch_id:
                return EventBatch(
                    events=(),
                    next_cursor=current_cursor,
                    freshness=FreshnessStatus.STALE,
                    reason="STREAM_OR_EPOCH_CHANGED",
                    stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
                )
            if after.sequence > self._sequence:
                return EventBatch(
                    events=(),
                    next_cursor=current_cursor,
                    freshness=FreshnessStatus.UNKNOWN,
                    reason="CURSOR_AHEAD_OF_STREAM",
                    stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
                )
            if self._events and after.sequence < self._events[0].sequence - 1:
                return EventBatch(
                    events=(),
                    next_cursor=current_cursor,
                    freshness=FreshnessStatus.STALE,
                    reason="EVENT_GAP_FROM_BUFFER_OVERFLOW",
                    stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
                )
            events = tuple(
                event for event in self._events if event.sequence > after.sequence
            )
            if self._protocol_stale_reason:
                return EventBatch(
                    events=events,
                    next_cursor=current_cursor,
                    freshness=FreshnessStatus.STALE,
                    reason=self._protocol_stale_reason,
                    stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
                )
            if self._expired or any(
                status.operational_status == OperationalStatus.STALE
                for status in self._latest.values()
            ):
                return EventBatch(
                    events=events,
                    next_cursor=current_cursor,
                    freshness=FreshnessStatus.STALE,
                    reason="ACTIVE_OBSERVATION_EXPIRED",
                    stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
                )
            return EventBatch(
                events=events,
                next_cursor=current_cursor,
                freshness=FreshnessStatus.FRESH,
                stream_exhausted=len(self._event_ids) >= _MAX_TRACKED_EVENT_IDS,
            )
