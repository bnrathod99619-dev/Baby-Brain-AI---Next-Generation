from datetime import datetime, timezone
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from baby_brain.contracts import (
    CyclePhase,
    EventType,
    Observation,
    Provenance,
    StageStatus,
)
from baby_brain.coordinator import BrainCoordinator
from baby_brain.memory_store import SQLiteMemoryStore


class CoordinatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        database_path = Path(self.temp_dir.name) / "brain.db"
        self.store = SQLiteMemoryStore(database_path)
        self.store.initialize()
        self.observation = Observation(
            observation_id="obs-1",
            modality="text",
            content="A new observation",
            provenance=Provenance(
                source_id="user-input-1",
                source_kind="user_text",
                captured_at=datetime.now(timezone.utc),
            ),
            confidence=0.8,
        )
        self.coordinator = BrainCoordinator(self.store)

    def test_cycle_persists_observation_before_accepting_it(self) -> None:
        result = self.coordinator.process_observation(self.observation)
        self.assertEqual(result.phases[0].phase, CyclePhase.INGESTION)
        self.assertIs(result.phases[0].status, StageStatus.COMPLETED)
        self.assertTrue(
            all(
                phase.status is StageStatus.NOT_IMPLEMENTED
                for phase in result.phases[1:]
            )
        )
        self.assertTrue(result.persistent_write_performed)
        self.assertFalse(result.knowledge_promoted)
        accepted = next(
            event
            for event in result.events
            if event.event_type is EventType.OBSERVATION_ACCEPTED
        )
        self.assertTrue(accepted.payload["episode_id"])
        with closing(sqlite3.connect(self.store.path)) as connection:
            row = connection.execute(
                "SELECT o.content, o.source_id, e.episode_id "
                "FROM observations o JOIN episodes e USING (episode_id) "
                "WHERE o.observation_id = ?",
                (self.observation.observation_id,),
            ).fetchone()
        self.assertEqual(row[0], self.observation.content)
        self.assertEqual(row[1], self.observation.provenance.source_id)
        self.assertEqual(row[2], accepted.payload["episode_id"])

    def test_events_are_correlated_and_do_not_include_observation_content(self) -> None:
        result = self.coordinator.process_observation(self.observation)
        self.assertTrue(
            all(event.correlation_id == result.cycle_id for event in result.events)
        )
        self.assertEqual(
            tuple(event.event_type for event in result.events),
            (
                EventType.CYCLE_STARTED,
                EventType.OBSERVATION_ACCEPTED,
                EventType.CYCLE_PAUSED,
            ),
        )
        self.assertNotIn(
            "content",
            result.events[1].payload,
        )

    def test_non_observation_input_fails_explicitly(self) -> None:
        with self.assertRaisesRegex(TypeError, "requires an Observation"):
            self.coordinator.process_observation("not an observation")  # type: ignore[arg-type]

    def test_missing_store_does_not_report_observation_as_accepted(self) -> None:
        coordinator = BrainCoordinator()
        with self.assertRaisesRegex(RuntimeError, "persistence is not configured"):
            coordinator.process_observation(self.observation)

    def test_failed_persistence_never_returns_success_and_rolls_back_episode(self) -> None:
        self.coordinator.process_observation(self.observation)
        with self.assertRaises(sqlite3.IntegrityError):
            self.coordinator.process_observation(self.observation)

        with closing(sqlite3.connect(self.store.path)) as connection:
            episode_count = connection.execute(
                "SELECT COUNT(*) FROM episodes"
            ).fetchone()[0]
            observation_count = connection.execute(
                "SELECT COUNT(*) FROM observations"
            ).fetchone()[0]
        self.assertEqual(episode_count, 1)
        self.assertEqual(observation_count, 1)


if __name__ == "__main__":
    unittest.main()
