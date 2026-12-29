import unittest
from dataclasses import replace
from unittest.mock import patch

from baby_brain.contracts import (
    ContractError,
    EventCursor,
    FreshnessStatus,
    OperationalStatus,
    create_event,
)
from baby_brain.event_telemetry import InMemoryEventTelemetry


class EventTelemetryLimitTests(unittest.TestCase):
    def test_capacity_must_retain_the_full_stream_event_budget(self) -> None:
        with self.assertRaisesRegex(ValueError, "all 50 event IDs"):
            InMemoryEventTelemetry(capacity=49)

    def test_fiftieth_event_is_accepted_and_fifty_first_fails_closed(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        first_event = telemetry.publish(
            create_event(
                "PERCEPTION_OBSERVED",
                "perception",
                "cycle-0",
                OperationalStatus.IDLE,
            )
        )
        for index in range(1, 49):
            telemetry.publish(
                create_event(
                    "PERCEPTION_OBSERVED",
                    "perception",
                    "cycle-{}".format(index),
                    OperationalStatus.IDLE,
                )
            )
        before_limit = telemetry.subscribe(
            EventCursor(
                stream_id=first_event.stream_id,
                epoch_id=first_event.epoch_id,
                sequence=0,
            )
        )
        self.assertEqual(
            [event.sequence for event in before_limit.events],
            list(range(1, 50)),
        )

        fiftieth_event = telemetry.publish(
            create_event(
                "PERCEPTION_OBSERVED",
                "perception",
                "cycle-49",
                OperationalStatus.IDLE,
            )
        )
        self.assertEqual(fiftieth_event.sequence, 50)
        at_limit = telemetry.subscribe(
            EventCursor(
                stream_id=first_event.stream_id,
                epoch_id=first_event.epoch_id,
                sequence=0,
            )
        )
        snapshot = telemetry.read_snapshot()
        self.assertEqual(snapshot.schema_version, 2)
        self.assertTrue(snapshot.stream_exhausted)
        self.assertEqual(snapshot.freshness, FreshnessStatus.FRESH)
        self.assertEqual(at_limit.schema_version, 2)
        self.assertTrue(at_limit.stream_exhausted)
        self.assertEqual(at_limit.freshness, FreshnessStatus.FRESH)
        self.assertEqual(len(at_limit.events), 50)
        with self.assertRaisesRegex(ContractError, "stream_exhausted"):
            replace(snapshot, stream_exhausted=1)
        with self.assertRaisesRegex(ContractError, "expected 2"):
            replace(snapshot, schema_version=1)
        with self.assertRaisesRegex(ContractError, "stream_exhausted"):
            replace(at_limit, stream_exhausted=1)
        with self.assertRaisesRegex(ContractError, "expected 2"):
            replace(at_limit, schema_version=1)

        with self.assertRaisesRegex(RuntimeError, "EVENT_ID_LIMIT_REACHED"):
            telemetry.publish(
                create_event(
                    "PERCEPTION_OBSERVED",
                    "perception",
                    "cycle-overflow",
                    OperationalStatus.IDLE,
                )
            )
        after_overflow = telemetry.read_snapshot()
        self.assertEqual(after_overflow.sequence, 50)
        self.assertEqual(after_overflow.freshness, FreshnessStatus.FRESH)
        self.assertTrue(after_overflow.stream_exhausted)
        self.assertEqual(
            len(
                telemetry.subscribe(
                    EventCursor(
                        stream_id=first_event.stream_id,
                        epoch_id=first_event.epoch_id,
                        sequence=0,
                    )
                ).events
            ),
            50,
        )

    def test_duplicate_event_marks_stream_stale_and_preserves_known_history(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        event = create_event(
            "PERCEPTION_OBSERVED",
            "perception",
            "cycle-1",
            OperationalStatus.IDLE,
        )
        published = telemetry.publish(event)

        with self.assertRaisesRegex(ValueError, "duplicate event ID"):
            telemetry.publish(event)

        snapshot = telemetry.read_snapshot()
        batch = telemetry.subscribe(
            EventCursor(
                stream_id=published.stream_id,
                epoch_id=published.epoch_id,
                sequence=0,
            )
        )
        self.assertEqual(snapshot.freshness, FreshnessStatus.STALE)
        self.assertEqual(batch.freshness, FreshnessStatus.STALE)
        self.assertEqual(batch.reason, "DUPLICATE_EVENT_ID")
        self.assertEqual(len(batch.events), 1)
        self.assertEqual(batch.events[0].event_id, published.event_id)

    def test_incomplete_cycle_limit_allows_terminal_closure_then_new_cycle(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        first_event = None
        for index in range(10):
            event = telemetry.publish(
                create_event(
                    "PERCEPTION_STARTED",
                    "perception",
                    "cycle-{}".format(index),
                    OperationalStatus.ACTIVE,
                )
            )
            if first_event is None:
                first_event = event

        with self.assertRaisesRegex(RuntimeError, "INCOMPLETE_CYCLE_LIMIT_REACHED"):
            telemetry.publish(
                create_event(
                    "PERCEPTION_STARTED",
                    "perception",
                    "cycle-10",
                    OperationalStatus.ACTIVE,
                )
            )

        telemetry.publish(
            create_event(
                "PERCEPTION_COMPLETED",
                "perception",
                "cycle-0",
                OperationalStatus.COMPLETED,
            )
        )
        new_cycle = telemetry.publish(
            create_event(
                "PERCEPTION_STARTED",
                "perception",
                "cycle-10",
                OperationalStatus.ACTIVE,
            )
        )
        self.assertEqual(new_cycle.sequence, 12)
        self.assertEqual(first_event.sequence, 1)

    def test_active_evidence_expires_at_sixty_monotonic_seconds(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        with patch("baby_brain.event_telemetry.monotonic", return_value=100.0):
            active = telemetry.publish(
                create_event(
                    "PERCEPTION_STARTED",
                    "perception",
                    "cycle-expiry",
                    OperationalStatus.ACTIVE,
                )
            )

        with patch(
            "baby_brain.event_telemetry.monotonic", return_value=159.999
        ):
            fresh_snapshot = telemetry.read_snapshot()
        self.assertEqual(fresh_snapshot.freshness, FreshnessStatus.FRESH)

        with patch("baby_brain.event_telemetry.monotonic", return_value=160.0):
            stale_snapshot = telemetry.read_snapshot()
            stale_batch = telemetry.subscribe(
                EventCursor(
                    stream_id=active.stream_id,
                    epoch_id=active.epoch_id,
                    sequence=0,
                )
            )
        self.assertEqual(stale_snapshot.freshness, FreshnessStatus.STALE)
        self.assertEqual(stale_batch.freshness, FreshnessStatus.STALE)
        self.assertEqual(len(stale_batch.events), 1)

    def test_expired_cycles_count_until_known_cycle_is_closed(self) -> None:
        telemetry = InMemoryEventTelemetry(capacity=50)
        with patch("baby_brain.event_telemetry.monotonic", return_value=0.0):
            for index in range(10):
                telemetry.publish(
                    create_event(
                        "PERCEPTION_STARTED",
                        "perception",
                        "cycle-{}".format(index),
                        OperationalStatus.ACTIVE,
                    )
                )

        with patch("baby_brain.event_telemetry.monotonic", return_value=60.0):
            with self.assertRaisesRegex(
                RuntimeError, "INCOMPLETE_CYCLE_LIMIT_REACHED"
            ):
                telemetry.publish(
                    create_event(
                        "PERCEPTION_STARTED",
                        "perception",
                        "cycle-10",
                        OperationalStatus.ACTIVE,
                    )
                )
            telemetry.publish(
                create_event(
                    "PERCEPTION_COMPLETED",
                    "perception",
                    "cycle-0",
                    OperationalStatus.COMPLETED,
                )
            )
            new_cycle = telemetry.publish(
                create_event(
                    "PERCEPTION_STARTED",
                    "perception",
                    "cycle-10",
                    OperationalStatus.ACTIVE,
                )
            )
        self.assertEqual(new_cycle.sequence, 12)


if __name__ == "__main__":
    unittest.main()
