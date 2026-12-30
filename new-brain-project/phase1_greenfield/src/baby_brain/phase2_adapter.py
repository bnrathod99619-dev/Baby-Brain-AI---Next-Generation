"""Explicit, non-persistent handoff from a completed Phase 1 cycle to Phase 2."""

from __future__ import annotations

from typing import Optional

from .contracts import OperationalStatus, utc_now
from .coordinator import CycleResult
from .phase2_foundation import (
    DEFAULT_PHASE2_CONTEXT_LIMITS,
    Phase2ContextLimits,
    Phase2Coordinator,
    Phase2CycleRequest,
    Phase2CycleResult,
    Phase2MemorySnapshot,
)


class Phase2AdapterError(ValueError):
    """Raised when a Phase 1 result cannot safely enter Phase 2."""


class Phase2Adapter:
    """Pass only a successful Phase 1 Observation into the proposal-only Phase 2."""

    def __init__(self, coordinator: Optional[Phase2Coordinator] = None) -> None:
        self._coordinator = coordinator or Phase2Coordinator()

    @staticmethod
    def create_request(cycle_result: CycleResult) -> Phase2CycleRequest:
        if not isinstance(cycle_result, CycleResult):
            raise Phase2AdapterError("cycle_result must be a Phase 1 CycleResult")
        if (
            cycle_result.status != OperationalStatus.COMPLETED
            or cycle_result.perception_status != OperationalStatus.COMPLETED
            or cycle_result.observation is None
        ):
            raise Phase2AdapterError(
                "Phase 2 requires a completed Phase 1 cycle with an Observation"
            )
        if cycle_result.observation.input_id != cycle_result.input_id:
            raise Phase2AdapterError(
                "Phase 1 cycle and Observation input IDs do not match"
            )

        return Phase2CycleRequest(
            correlation_id=cycle_result.cycle_id,
            requested_at_utc=utc_now(),
            observations=(cycle_result.observation,),
        )

    def run_cycle(
        self,
        cycle_result: CycleResult,
        snapshot: Optional[Phase2MemorySnapshot],
        limits: Optional[Phase2ContextLimits] = DEFAULT_PHASE2_CONTEXT_LIMITS,
    ) -> Phase2CycleResult:
        request = self.create_request(cycle_result)
        return self._coordinator.run_cycle(request, snapshot, limits)
