from datetime import datetime, timezone
import unittest

from baby_brain.contracts import (
    BrainEvent,
    EventType,
    Observation,
    Provenance,
)


class ContractTests(unittest.TestCase):
    def test_observation_rejects_naive_timestamp(self) -> None:
        with self.assertRaisesRegex(ValueError, "timezone-aware"):
            Provenance(
                source_id="user-input-1",
                source_kind="user_text",
                captured_at=datetime(2026, 12, 3),
            )

    def test_observation_rejects_invalid_confidence(self) -> None:
        provenance = Provenance(
            source_id="user-input-1",
            source_kind="user_text",
            captured_at=datetime.now(timezone.utc),
        )
        with self.assertRaisesRegex(ValueError, "confidence"):
            Observation(
                observation_id="obs-1",
                modality="text",
                content="example",
                provenance=provenance,
                confidence=1.1,
            )

    def test_event_payload_is_deeply_immutable(self) -> None:
        nested = {"items": [1, {"ok": True}]}
        event = BrainEvent(
            event_type=EventType.CYCLE_STARTED,
            source_module="test",
            correlation_id="cycle-1",
            payload=nested,
            timestamp=datetime.now(timezone.utc),
        )
        nested["items"].append(2)
        self.assertEqual(event.payload["items"], (1, {"ok": True}))
        with self.assertRaises(TypeError):
            event.payload["extra"] = "value"  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
