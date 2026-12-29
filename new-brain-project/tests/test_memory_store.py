from datetime import datetime, timezone
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile
import unittest

from baby_brain.contracts import Observation, Provenance
from baby_brain.memory_store import SQLiteMemoryStore


class MemoryStoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.database_path = Path(self.temp_dir.name) / "memory.db"
        self.store = SQLiteMemoryStore(self.database_path)

    def initialize_with_sources(self) -> None:
        self.store.initialize()
        self.store.register_source("source-a", "test")
        self.store.register_source("source-b", "test")
        self.store.add_hypothesis(
            "hypothesis-1",
            "A testable claim",
            "source-a",
        )

    def test_constructing_store_does_not_create_database(self) -> None:
        self.assertFalse(self.database_path.exists())

    def test_initialize_creates_valid_schema_once(self) -> None:
        self.store.initialize()
        self.store.initialize()
        report = self.store.validate()
        self.assertTrue(report.valid, report.errors)
        self.assertEqual(report.schema_version, 1)

    def test_foreign_key_rejects_hypothesis_with_missing_source(self) -> None:
        self.store.initialize()
        with self.assertRaises(sqlite3.IntegrityError):
            self.store.add_hypothesis(
                "hypothesis-1",
                "A claim without provenance",
                "missing-source",
            )
        self.assertTrue(self.store.validate().valid)

    def test_observation_keeps_episode_source_and_audit(self) -> None:
        self.store.initialize()
        observation = Observation(
            observation_id="observation-1",
            modality="text",
            content="The ground is wet after rain.",
            provenance=Provenance(
                source_id="source-observation",
                source_kind="test",
                captured_at=datetime.now(timezone.utc),
            ),
            confidence=0.9,
            context={"location": "sandbox", "labels": ["rain", "ground"]},
        )
        episode_id = self.store.record_observation(observation)
        with closing(sqlite3.connect(self.database_path)) as connection:
            episode = connection.execute(
                "SELECT source_id FROM episodes WHERE episode_id = ?",
                (episode_id,),
            ).fetchone()
            observation_row = connection.execute(
                "SELECT episode_id, content FROM observations WHERE observation_id = ?",
                ("observation-1",),
            ).fetchone()
            audit_count = connection.execute(
                "SELECT COUNT(*) FROM audit_log WHERE entity_id = ?",
                ("observation-1",),
            ).fetchone()[0]
        self.assertEqual(episode[0], "source-observation")
        self.assertEqual(observation_row, (episode_id, observation.content))
        self.assertEqual(audit_count, 1)

    def test_single_source_evidence_cannot_be_verified(self) -> None:
        self.initialize_with_sources()
        self.store.add_evidence(
            "evidence-1",
            "hypothesis-1",
            "source-a",
            "First supporting record",
        )
        with self.assertRaisesRegex(ValueError, "two distinct independence groups"):
            self.store.record_verification(
                "verification-1",
                "hypothesis-1",
                "verified",
                "test-verifier",
                "Not enough independent source groups",
            )

    def test_same_independence_group_does_not_count_twice(self) -> None:
        self.store.initialize()
        self.store.register_source("source-a", "test", "group-1")
        self.store.register_source("source-b", "test", "group-1")
        self.store.add_hypothesis(
            "hypothesis-1",
            "A testable claim",
            "source-a",
        )
        self.store.add_evidence(
            "evidence-a",
            "hypothesis-1",
            "source-a",
            "First source",
        )
        self.store.add_evidence(
            "evidence-b",
            "hypothesis-1",
            "source-b",
            "Second source, same group",
        )
        with self.assertRaisesRegex(ValueError, "two distinct independence groups"):
            self.store.record_verification(
                "verification-1",
                "hypothesis-1",
                "verified",
                "test-verifier",
                "Sources share one declared group",
            )

    def test_contradiction_blocks_verified_status(self) -> None:
        self.initialize_with_sources()
        self.store.add_evidence("e1", "hypothesis-1", "source-a", "Supports claim")
        self.store.add_evidence("e2", "hypothesis-1", "source-b", "Also supports")
        self.store.add_evidence(
            "e3",
            "hypothesis-1",
            "source-b",
            "Contradicts claim",
            polarity="contradicts",
        )
        with self.assertRaisesRegex(ValueError, "contradictory evidence"):
            self.store.record_verification(
                "verification-1",
                "hypothesis-1",
                "verified",
                "test-verifier",
                "Contradiction remains open",
            )

    def test_verified_knowledge_requires_verification_history(self) -> None:
        self.initialize_with_sources()
        with self.assertRaisesRegex(ValueError, "qualifying verification record"):
            self.store.create_verified_knowledge(
                "knowledge-1",
                "hypothesis-1",
                "A verified claim",
            )

    def test_verified_knowledge_links_evidence_and_preserves_audit(self) -> None:
        self.initialize_with_sources()
        self.store.add_evidence("e1", "hypothesis-1", "source-a", "Support A")
        self.store.add_evidence("e2", "hypothesis-1", "source-b", "Support B")
        self.store.record_verification(
            "verification-1",
            "hypothesis-1",
            "verified",
            "test-verifier",
            "Two distinct declared source groups and no contradiction",
        )
        version_id = self.store.create_verified_knowledge(
            "knowledge-1",
            "hypothesis-1",
            "A verified claim",
            {"domain": "test"},
        )
        with closing(sqlite3.connect(self.database_path)) as connection:
            linked_evidence = connection.execute(
                "SELECT COUNT(*) FROM knowledge_evidence "
                "WHERE knowledge_version_id = ?",
                (version_id,),
            ).fetchone()[0]
            history = connection.execute(
                "SELECT status FROM knowledge_versions "
                "WHERE knowledge_version_id = ?",
                (version_id,),
            ).fetchone()[0]
        with closing(sqlite3.connect(self.database_path)) as connection:
            with self.assertRaisesRegex(sqlite3.IntegrityError, "append-only"):
                connection.execute(
                    "UPDATE knowledge_versions SET status = 'disproven' "
                    "WHERE knowledge_version_id = ?",
                    (version_id,),
                )
        self.assertEqual(linked_evidence, 2)
        self.assertEqual(history, "verified_knowledge")

    def test_append_only_audit_rejects_update_and_delete(self) -> None:
        self.store.initialize()
        self.store.register_source("source-a", "test")
        with closing(sqlite3.connect(self.database_path)) as connection:
            audit_id = connection.execute(
                "SELECT audit_id FROM audit_log LIMIT 1"
            ).fetchone()[0]
            with self.assertRaisesRegex(sqlite3.IntegrityError, "append-only"):
                connection.execute(
                    "UPDATE audit_log SET actor = 'changed' WHERE audit_id = ?",
                    (audit_id,),
                )
            with self.assertRaisesRegex(sqlite3.IntegrityError, "append-only"):
                connection.execute(
                    "DELETE FROM audit_log WHERE audit_id = ?",
                    (audit_id,),
                )

    def test_backup_is_explicit_and_refuses_overwrite(self) -> None:
        self.store.initialize()
        backup_path = Path(self.temp_dir.name) / "backup.db"
        self.assertEqual(self.store.backup_to(backup_path), backup_path.resolve())
        self.assertTrue(SQLiteMemoryStore(backup_path).validate().valid)
        with self.assertRaises(FileExistsError):
            self.store.backup_to(backup_path)


if __name__ == "__main__":
    unittest.main()
