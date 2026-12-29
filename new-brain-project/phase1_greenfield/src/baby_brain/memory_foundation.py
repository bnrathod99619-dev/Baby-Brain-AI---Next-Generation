"""Memory interfaces for Phase 1 with all database persistence disabled."""

from __future__ import annotations

from typing import NoReturn

from .contracts import (
    ModuleId,
    ModuleStatus,
    ImplementationStatus,
    Observation,
    OperationalStatus,
)


class PersistenceDisabledError(RuntimeError):
    """Raised when a caller requests a Phase 1 database operation."""


class MemoryUnavailableError(RuntimeError):
    """Raised when no approved memory reader is configured."""


class MemoryFoundation:
    """Expose the future memory boundary without opening or creating a DB.

    Phase 1 persistence is disabled. This implementation deliberately does not
    import sqlite3, accept a database path, or perform filesystem operations.
    """

    module_id = ModuleId.MEMORY_FOUNDATION.value
    persistence_enabled = False

    def status(self) -> ModuleStatus:
        return ModuleStatus(
            module_id=self.module_id,
            implementation_status=ImplementationStatus.IMPLEMENTED,
            operational_status=OperationalStatus.UNAVAILABLE,
            evidence_source="phase1_persistence_policy",
            reason="Database persistence is disabled for Phase 1.",
        )

    def read_snapshot(self) -> NoReturn:
        raise MemoryUnavailableError(
            "No approved memory reader is configured; no database was opened."
        )

    def store_observation(self, observation: Observation) -> NoReturn:
        if not isinstance(observation, Observation):
            raise TypeError("observation must be an Observation")
        raise PersistenceDisabledError(
            "Phase 1 persistence is disabled; the observation was not stored."
        )
