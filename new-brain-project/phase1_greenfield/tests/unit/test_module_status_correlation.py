import unittest

from baby_brain.contracts import (
    ContractError,
    ImplementationStatus,
    ModuleStatus,
    OperationalStatus,
    create_event,
    utc_now,
)
from baby_brain.event_telemetry import InMemoryEventTelemetry


class ModuleStatusCorrelationTests(unittest.TestCase):
    def test_active_status_requires_correlation(self) -> None:
        with self.assertRaises(ContractError):
            ModuleStatus(
                module_id="perception",
                implementation_status=ImplementationStatus.IMPLEMENTED,
                operational_status=OperationalStatus.ACTIVE,
                evidence_source="event-1",
                last_observed_at_utc=utc_now(),
            )

    def test_active_status_requires_timestamp(self) -> None:
        with self.assertRaises(ContractError):
            ModuleStatus(
                module_id="perception",
                implementation_status=ImplementationStatus.IMPLEMENTED,
                operational_status=OperationalStatus.ACTIVE,
                evidence_source="event-1",
                correlation_id="cycle-1",
            )

    def test_terminal_status_requires_correlation(self) -> None:
        with self.assertRaises(ContractError):
            ModuleStatus(
                module_id="perception",
                implementation_status=ImplementationStatus.IMPLEMENTED,
                operational_status=OperationalStatus.COMPLETED,
                evidence_source="event-1",
                last_observed_at_utc=utc_now(),
            )

    def test_terminal_status_requires_timestamp(self) -> None:
        with self.assertRaises(ContractError):
            ModuleStatus(
                module_id="perception",
                implementation_status=ImplementationStatus.IMPLEMENTED,
                operational_status=OperationalStatus.FAILED,
                evidence_source="event-1",
                correlation_id="cycle-1",
            )

    def test_unknown_implementation_cannot_be_active(self) -> None:
        with self.assertRaises(ContractError):
            ModuleStatus(
                module_id="perception",
                implementation_status=ImplementationStatus.UNKNOWN,
                operational_status=OperationalStatus.ACTIVE,
                evidence_source="event-1",
                last_observed_at_utc=utc_now(),
                correlation_id="cycle-1",
            )

    def test_event_correlation_is_preserved_in_snapshot_status(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        event = create_event(
            "PERCEPTION_STARTED",
            "perception",
            "cycle-1",
            OperationalStatus.ACTIVE,
        )

        telemetry.publish(event)

        status = next(
            item
            for item in telemetry.read_snapshot().modules
            if item.module_id == "perception"
        )
        self.assertEqual(status.correlation_id, "cycle-1")


if __name__ == "__main__":
    unittest.main()
