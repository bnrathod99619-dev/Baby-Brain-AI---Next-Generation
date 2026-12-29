from contextlib import closing
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
import tempfile
from typing import Mapping
import unittest

from baby_brain.attention import assess_attention
from baby_brain.contracts import NoveltyCategory, Provenance, TextPerceptionResult
from baby_brain.memory_store import SQLiteMemoryStore
from baby_brain.perception import process_text


class AttentionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "memory.db"
        self.store = SQLiteMemoryStore(self.path)
        self.store.initialize()

    def perception(
        self,
        text: str = "નવો અનુભવ",
        *,
        observation_id: str = "input",
        source_id: str = "source-a",
        source_kind: str = "user_text",
        context: Mapping[str, object] | None = None,
    ) -> TextPerceptionResult:
        return process_text(
            text,
            observation_id=observation_id,
            provenance=Provenance(
                source_id=source_id,
                source_kind=source_kind,
                captured_at=datetime(2026, 12, 3, tzinfo=timezone.utc),
            ),
            confidence=0.5,
            context=context,
        )

    def record(
        self,
        observation_id: str,
        text: str = "નવો અનુભવ",
        *,
        source_id: str = "source-a",
        context: Mapping[str, object] | None = None,
    ) -> None:
        observation = self.perception(
            text, observation_id=observation_id, source_id=source_id, context=context
        ).observation
        self.store.record_observation(observation)

    def test_empty_store_is_new_to_store(self) -> None:
        result = assess_attention(self.perception(), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.NEW_TO_STORE)
        self.assertEqual(result.processing_priority, 3)
        self.assertTrue(result.novelty.snapshot_complete)

    def test_different_text_is_new_to_store(self) -> None:
        self.record("old", "અલગ", context={"place": "home"})
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.NEW_TO_STORE)

    def test_same_text_source_and_context_is_repeated(self) -> None:
        self.record("old", context={"place": "home"})
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.REPEATED)
        self.assertEqual(result.processing_priority, 1)
        self.assertEqual(result.novelty.matches[0].reason, "same_source_same_context")

    def test_same_text_different_source(self) -> None:
        self.record("old", source_id="source-b", context={"place": "home"})
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE)
        self.assertEqual(result.processing_priority, 2)
        self.assertEqual(result.novelty.matches[0].reason, "different_source_same_context")

    def test_same_text_different_context(self) -> None:
        self.record("old", context={"place": "school"})
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE)
        self.assertEqual(result.novelty.matches[0].reason, "same_source_different_context")

    def test_same_text_different_source_and_context(self) -> None:
        self.record("old", source_id="source-b", context={"place": "school"})
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE)
        self.assertEqual(result.novelty.matches[0].reason, "different_source_different_context")

    def test_all_matches_are_preserved_and_repeat_takes_precedence(self) -> None:
        self.record("old-2", source_id="source-b", context={"place": "school"})
        self.record("old-1", context={"place": "home"})
        self.record("old-3")
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.REPEATED)
        self.assertEqual(
            [(match.observation_id, match.reason) for match in result.novelty.matches],
            [
                ("old-1", "same_source_same_context"),
                ("old-2", "different_source_different_context"),
                ("old-3", "same_source_unknown_context"),
            ],
        )

    def test_nfc_equivalent_gujarati_text_matches(self) -> None:
        self.record("old", "ગુજરાત e\u0301", context={"place": "home"})
        result = assess_attention(
            self.perception("ગુજરાત \u00e9", context={"place": "home"}), self.store
        )
        self.assertIs(result.novelty.category, NoveltyCategory.REPEATED)

    def test_case_and_whitespace_are_not_discarded(self) -> None:
        self.record("old", "Text", context={"place": "home"})
        for text in ("text", " Text", "Text "):
            with self.subTest(text=text):
                result = assess_attention(self.perception(text), self.store)
                self.assertIs(result.novelty.category, NoveltyCategory.NEW_TO_STORE)

    def test_empty_context_is_unknown(self) -> None:
        self.record("old", context={"place": "home"})
        result = assess_attention(self.perception(), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.UNKNOWN)
        self.assertIsNone(result.processing_priority)
        self.assertIsNone(result.novelty.matches[0].context_matches)

    def test_nested_context_key_order_does_not_matter(self) -> None:
        self.record("old", context={"a": {"b": 1, "c": [2, 3]}, "d": "x"})
        result = assess_attention(
            self.perception(context={"d": "x", "a": {"c": [2, 3], "b": 1}}),
            self.store,
        )
        self.assertIs(result.novelty.category, NoveltyCategory.REPEATED)

    def test_context_boolean_and_integer_are_different(self) -> None:
        self.record("old", context={"value": True})
        result = assess_attention(self.perception(context={"value": 1}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE)
        self.assertFalse(result.novelty.matches[0].context_matches)

    def test_missing_database_raises_without_creating_it(self) -> None:
        path = Path(self.temp_dir.name) / "missing.db"
        with self.assertRaisesRegex(RuntimeError, "not initialized"):
            assess_attention(self.perception(), SQLiteMemoryStore(path))
        self.assertFalse(path.exists())

    def test_malformed_stored_context_raises(self) -> None:
        self.record("old", context={"place": "home"})
        for invalid in ("{", '{"key":1,"key":2}', '{"value":NaN}', "[]"):
            with self.subTest(invalid=invalid):
                with closing(sqlite3.connect(self.path)) as connection:
                    connection.execute(
                        "UPDATE observations SET context_json = ? WHERE observation_id = ?",
                        (invalid, "old"),
                    )
                    connection.commit()
                with self.assertRaisesRegex(ValueError, "invalid context.*old"):
                    assess_attention(self.perception(), self.store)

    def test_incomplete_snapshot_is_unknown_even_if_matching(self) -> None:
        self.store.register_source("source-a", "user_text")
        with closing(sqlite3.connect(self.path)) as connection:
            connection.execute(
                "INSERT INTO episodes VALUES (?, ?, ?, ?)",
                ("episode", "source-a", "2026-12-03T00:00:00+00:00", "{}"),
            )
            connection.executemany(
                "INSERT INTO observations VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    (f"obs-{index:05}", "episode", "source-a", "text", "નવો અનુભવ",
                     0.5, '{"place":"home"}', "2026-12-03T00:00:00+00:00")
                    for index in range(10_000)
                ),
            )
            connection.commit()
        complete = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertTrue(complete.novelty.snapshot_complete)
        self.assertIs(complete.novelty.category, NoveltyCategory.REPEATED)
        with closing(sqlite3.connect(self.path)) as connection:
            connection.execute(
                "INSERT INTO observations VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                ("obs-10000", "episode", "source-a", "text", "નવો અનુભવ",
                 0.5, '{"place":"home"}', "2026-12-03T00:00:00+00:00"),
            )
            connection.commit()
        result = assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertIs(result.novelty.category, NoveltyCategory.UNKNOWN)
        self.assertIsNone(result.processing_priority)
        self.assertFalse(result.novelty.snapshot_complete)
        self.assertEqual(len(result.novelty.matches), 10_000)

    def test_results_are_deterministic(self) -> None:
        self.record("old", context={"place": "home"})
        perception = self.perception(context={"place": "home"})
        result = assess_attention(perception, self.store)
        self.assertEqual(result, assess_attention(perception, self.store))
        with self.assertRaises(FrozenInstanceError):
            result.processing_priority = 3  # type: ignore[misc]
        with self.assertRaises(FrozenInstanceError):
            result.novelty.matches[0].reason = "changed"  # type: ignore[misc]

    def test_read_only_preserves_database_and_creates_no_files(self) -> None:
        self.record("old", context={"place": "home"})
        before_bytes = self.path.read_bytes()
        before_files = sorted(path.name for path in self.path.parent.iterdir())
        with closing(sqlite3.connect(self.path)) as connection:
            before_observations = connection.execute(
                "SELECT * FROM observations ORDER BY observation_id"
            ).fetchall()
            before_audit = connection.execute("SELECT * FROM audit_log ORDER BY audit_id").fetchall()
            before_knowledge = connection.execute("SELECT * FROM knowledge_records").fetchall()
        assess_attention(self.perception(context={"place": "home"}), self.store)
        self.assertEqual(self.path.read_bytes(), before_bytes)
        self.assertEqual(sorted(path.name for path in self.path.parent.iterdir()), before_files)
        with closing(sqlite3.connect(self.path)) as connection:
            self.assertEqual(
                connection.execute("SELECT * FROM observations ORDER BY observation_id").fetchall(),
                before_observations,
            )
            self.assertEqual(
                connection.execute("SELECT * FROM audit_log ORDER BY audit_id").fetchall(),
                before_audit,
            )
            self.assertEqual(
                connection.execute("SELECT * FROM knowledge_records").fetchall(),
                before_knowledge,
            )

    def test_conflicting_source_kind_raises(self) -> None:
        self.store.register_source("source-a", "another_kind")
        with self.assertRaisesRegex(ValueError, "source identity"):
            assess_attention(self.perception(), self.store)

    def test_wal_database_is_rejected_without_side_effects(self) -> None:
        with closing(sqlite3.connect(self.path)) as connection:
            connection.execute("PRAGMA journal_mode = WAL")
            connection.execute("CREATE TABLE wal_test (id INTEGER)")
            connection.commit()
            before = {path.name: path.read_bytes() for path in self.path.parent.iterdir()}
            with self.assertRaisesRegex(RuntimeError, "does not support WAL"):
                assess_attention(self.perception(), self.store)
            after = {path.name: path.read_bytes() for path in self.path.parent.iterdir()}
            self.assertEqual(after, before)


if __name__ == "__main__":
    unittest.main()
