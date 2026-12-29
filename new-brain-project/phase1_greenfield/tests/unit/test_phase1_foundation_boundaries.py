import unittest
from dataclasses import FrozenInstanceError

from baby_brain.contracts import (
    ActionKind,
    ImplementationStatus,
    InputEnvelope,
    OperationalStatus,
    SourceProvenance,
    utc_now,
)
from baby_brain.innate_core import InnateCore, RiskClass
from baby_brain.memory_foundation import (
    MemoryFoundation,
    MemoryUnavailableError,
    PersistenceDisabledError,
)
from baby_brain.perception import Perception


class Phase1FoundationBoundaryTests(unittest.TestCase):
    @staticmethod
    def _envelope(text: str = "e\u0301") -> InputEnvelope:
        now = utc_now()
        return InputEnvelope(
            input_id="input-1",
            text=text,
            received_at_utc=now,
            source=SourceProvenance(
                source_id="source-1",
                producer="test",
                acquisition_method="synthetic",
                acquired_at_utc=now,
            ),
        )

    def test_perception_normalizes_text_and_preserves_cycle_identity(self) -> None:
        result = Perception().process(self._envelope(), "cycle-1")

        self.assertIsNone(result.error)
        observation = result.observation
        if observation is None:
            self.fail("Perception returned no observation.")
        self.assertEqual(observation.normalized_text, "\u00e9")
        self.assertEqual(result.events[0].correlation_id, "cycle-1")
        self.assertEqual(result.events[0].status, OperationalStatus.COMPLETED)

    def test_perception_accepts_inputs_at_9999_and_10000_characters(self) -> None:
        for size in (9_999, 10_000):
            with self.subTest(size=size):
                result = Perception().process(self._envelope("x" * size))

                self.assertIsNone(result.error)
                self.assertIsNotNone(result.observation)
                self.assertEqual(len(result.observation.original_text), size)

    def test_perception_rejects_10001_characters_with_failure_event(self) -> None:
        result = Perception().process(self._envelope("x" * 10_001), "cycle-large")

        self.assertIsNone(result.observation)
        if result.error is None:
            self.fail("Perception accepted an oversized input.")
        self.assertEqual(result.error.code, "INPUT_TOO_LARGE")
        self.assertEqual(result.error.correlation_id, "cycle-large")
        self.assertEqual(result.events[0].event_type, "PERCEPTION_REJECTED")
        self.assertEqual(result.events[0].status, OperationalStatus.FAILED)

    def test_perception_limit_counts_unicode_code_points_before_normalization(self) -> None:
        text = "e\u0301" * 5_000

        result = Perception().process(self._envelope(text))

        self.assertEqual(len(text), 10_000)
        self.assertIsNone(result.error)
        observation = result.observation
        if observation is None:
            self.fail("Perception rejected input at the Unicode character limit.")
        self.assertEqual(len(observation.original_text), 10_000)
        self.assertEqual(len(observation.normalized_text), 5_000)

    def test_perception_rejects_empty_text(self) -> None:
        result = Perception().process(self._envelope("  \t\n"))

        self.assertIsNone(result.observation)
        if result.error is None:
            self.fail("Perception accepted whitespace-only input.")
        self.assertEqual(result.error.code, "EMPTY_TEXT_INPUT")

    def test_innate_policy_is_immutable_and_unknown_actions_fail_closed(self) -> None:
        core = InnateCore()

        classification = core.classify(ActionKind.UNKNOWN)

        self.assertEqual(classification.risk_class, RiskClass.UNKNOWN)
        self.assertFalse(classification.allowed_without_approval)
        with self.assertRaises(FrozenInstanceError):
            core.read_policy().version = "changed"

    def test_memory_remains_unavailable_and_refuses_persistence(self) -> None:
        memory = MemoryFoundation()
        result = Perception().process(self._envelope())
        observation = result.observation

        if observation is None:
            self.fail("Perception returned no observation.")
        self.assertFalse(memory.persistence_enabled)
        self.assertEqual(
            memory.status().implementation_status, ImplementationStatus.IMPLEMENTED
        )
        self.assertEqual(
            memory.status().operational_status, OperationalStatus.UNAVAILABLE
        )
        with self.assertRaises(MemoryUnavailableError):
            memory.read_snapshot()
        with self.assertRaises(PersistenceDisabledError):
            memory.store_observation(observation)


if __name__ == "__main__":
    unittest.main()
