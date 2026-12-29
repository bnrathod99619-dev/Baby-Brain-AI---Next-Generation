import unittest
from typing import Optional

from baby_brain.attention import Attention
from baby_brain.contracts import (
    CoreEvent,
    InputEnvelope,
    OperationalStatus,
    SourceProvenance,
    utc_now,
)
from baby_brain.coordinator import BrainCoordinator, CycleAndTelemetryFailure
from baby_brain.event_telemetry import InMemoryEventTelemetry
from baby_brain.innate_core import InnateCore
from baby_brain.memory_foundation import MemoryFoundation
from baby_brain.perception import Perception, PerceptionResult
from baby_brain.safety_governor import SafetyGovernor


class FailingPerception(Perception):
    def process(
        self, envelope: InputEnvelope, correlation_id: Optional[str] = None
    ) -> PerceptionResult:
        raise RuntimeError("core processing failed")


class FailureEventTelemetry(InMemoryEventTelemetry):
    def publish(self, event: CoreEvent) -> CoreEvent:
        if event.event_type == "COORDINATOR_CYCLE_FAILED":
            raise ValueError("failure event failed")
        return super().publish(event)


class CoordinatorFailureReportingTests(unittest.TestCase):
    @staticmethod
    def _envelope() -> InputEnvelope:
        now = utc_now()
        return InputEnvelope(
            input_id="input-1",
            text="sample",
            received_at_utc=now,
            source=SourceProvenance(
                source_id="source-1",
                producer="test",
                acquisition_method="synthetic",
                acquired_at_utc=now,
            ),
        )

    @staticmethod
    def _coordinator(
        perception: Perception, telemetry: InMemoryEventTelemetry
    ) -> BrainCoordinator:
        innate_core = InnateCore()
        return BrainCoordinator(
            perception=perception,
            attention=Attention(),
            innate_core=innate_core,
            safety_governor=SafetyGovernor(innate_core),
            memory=MemoryFoundation(),
            telemetry=telemetry,
        )

    def test_preserves_core_and_failure_telemetry_errors(self) -> None:
        telemetry = FailureEventTelemetry(capacity=50)
        coordinator = self._coordinator(FailingPerception(), telemetry)
        with self.assertRaises(CycleAndTelemetryFailure) as raised:
            coordinator.run_cycle(self._envelope())

        self.assertIsInstance(raised.exception.operation_error, RuntimeError)
        self.assertEqual(
            str(raised.exception.operation_error), "core processing failed"
        )
        self.assertIsInstance(raised.exception.telemetry_error, ValueError)
        self.assertEqual(
            str(raised.exception.telemetry_error), "failure event failed"
        )
        self.assertIs(raised.exception.__cause__, raised.exception.operation_error)
        self.assertEqual(telemetry.read_snapshot().sequence, 1)

    def test_successful_cycle_retains_events_and_unknown_attention_route(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        coordinator = self._coordinator(Perception(), telemetry)

        result = coordinator.run_cycle(self._envelope())
        attention = result.attention

        self.assertEqual(result.status, OperationalStatus.COMPLETED)
        self.assertIsNotNone(result.observation)
        if attention is None:
            self.fail("Coordinator returned no attention assessment.")
        self.assertEqual(attention.routing.value, "UNKNOWN")
        self.assertEqual(result.memory_status, OperationalStatus.UNAVAILABLE)
        self.assertEqual(
            [event.event_type for event in result.events],
            [
                "COORDINATOR_CYCLE_STARTED",
                "PERCEPTION_COMPLETED",
                "ATTENTION_POLICY_UNAVAILABLE",
                "COORDINATOR_CYCLE_COMPLETED",
            ],
        )
        self.assertEqual(telemetry.read_snapshot().sequence, 4)


if __name__ == "__main__":
    unittest.main()
