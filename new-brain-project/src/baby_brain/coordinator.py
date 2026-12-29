"""Coordinates the currently implemented observation-ingestion slice."""

from __future__ import annotations

from datetime import datetime, timezone

from .contracts import (
    BrainEvent,
    CyclePhase,
    CycleResult,
    EventType,
    Observation,
    PhaseResult,
    StageStatus,
    new_id,
)
from .memory_store import SQLiteMemoryStore


class BrainCoordinator:
    """Persists typed observations and reports the exact implemented boundary."""

    def __init__(self, memory_store: SQLiteMemoryStore | None = None) -> None:
        self._memory_store = memory_store

    NOT_IMPLEMENTED_PHASES = tuple(
        phase for phase in CyclePhase if phase is not CyclePhase.INGESTION
    )

    def process_observation(self, observation: Observation) -> CycleResult:
        if not isinstance(observation, Observation):
            raise TypeError("process_observation requires an Observation")
        if self._memory_store is None:
            raise RuntimeError(
                "observation persistence is not configured; "
                "provide an initialized SQLiteMemoryStore"
            )

        episode_id = self._memory_store.record_observation(observation)
        cycle_id = new_id()
        now = datetime.now(timezone.utc)
        events = (
            BrainEvent(
                event_type=EventType.CYCLE_STARTED,
                source_module="brain_coordinator",
                correlation_id=cycle_id,
                timestamp=now,
                payload={"cycle_id": cycle_id},
            ),
            BrainEvent(
                event_type=EventType.OBSERVATION_ACCEPTED,
                source_module="brain_coordinator",
                correlation_id=cycle_id,
                timestamp=now,
                payload={
                    "cycle_id": cycle_id,
                    "observation_id": observation.observation_id,
                    "episode_id": episode_id,
                    "source_id": observation.provenance.source_id,
                    "modality": observation.modality,
                },
            ),
            BrainEvent(
                event_type=EventType.CYCLE_PAUSED,
                source_module="brain_coordinator",
                correlation_id=cycle_id,
                timestamp=now,
                payload={
                    "cycle_id": cycle_id,
                    "reason": "downstream_modules_not_implemented",
                },
            ),
        )
        phases = (
            PhaseResult(
                phase=CyclePhase.INGESTION,
                status=StageStatus.COMPLETED,
                reason="The observation was durably recorded with its source provenance.",
            ),
            *(
                PhaseResult(
                    phase=phase,
                    status=StageStatus.NOT_IMPLEMENTED,
                    reason="This phase is not implemented in the current increment.",
                )
                for phase in self.NOT_IMPLEMENTED_PHASES
            ),
        )
        return CycleResult(
            cycle_id=cycle_id,
            observation=observation,
            phases=phases,
            events=events,
            persistent_write_performed=True,
        )
