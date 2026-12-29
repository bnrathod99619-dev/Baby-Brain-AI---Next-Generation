from datetime import datetime, timezone
from typing import Mapping
import unittest

from baby_brain.contracts import Provenance, TextPerceptionResult
from baby_brain.perception import process_text


class TextPerceptionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.provenance = Provenance(
            source_id="user-1",
            source_kind="user_text",
            captured_at=datetime(2026, 12, 3, tzinfo=timezone.utc),
        )

    def process(
        self, text: str, *, context: Mapping[str, object] | None = None
    ) -> TextPerceptionResult:
        return process_text(
            text,
            observation_id="obs-1",
            provenance=self.provenance,
            confidence=0.5,
            context=context,
        )

    def test_gujarati_text_and_provenance_are_preserved(self) -> None:
        text = "મને નવો અનુભવ થયો"
        tags = ["અનુભવ"]
        context = {"location": "ઘર", "tags": tags}
        result = self.process(text, context=context)
        tags.append("બદલાયેલ")

        self.assertEqual(result.observation.content, text)
        self.assertEqual(result.normalized_content, text)
        self.assertEqual(result.observation.provenance, self.provenance)
        self.assertEqual(result.observation.context["tags"], ("અનુભવ",))
        self.assertEqual(result.quality.character_count, len(text))
        self.assertEqual(result.quality.issues, ())

    def test_normalization_preserves_raw_text_and_reports_whitespace(self) -> None:
        text = "  ગુજરાત e\u0301  "
        result = self.process(text)

        self.assertEqual(result.observation.content, text)
        self.assertEqual(result.normalized_content, "  ગુજરાત \u00e9  ")
        self.assertTrue(result.quality.normalization_changed)
        self.assertEqual(result.quality.issues, ("surrounding_whitespace",))

    def test_invalid_text_is_rejected(self) -> None:
        for text in ("", " \n\t ", "\u200d", "\ud800", "અ\x00બ", "x" * 10_001):
            with self.subTest(text=repr(text)):
                with self.assertRaises(ValueError):
                    self.process(text)

    def test_limit_and_gujarati_joiner_are_supported(self) -> None:
        self.assertEqual(len(self.process("ક" * 10_000).observation.content), 10_000)
        self.assertEqual(self.process("ક\u200dષ").normalized_content, "ક\u200dષ")

    def test_normalization_cannot_bypass_length_limit(self) -> None:
        with self.assertRaisesRegex(ValueError, "normalized text"):
            self.process("\u0344" * 5_001)

    def test_unsupported_body_provenance_is_not_silently_discarded(self) -> None:
        provenance = Provenance(
            source_id="body-source",
            source_kind="user_text",
            captured_at=datetime(2026, 12, 3, tzinfo=timezone.utc),
            body_id="body-1",
        )
        with self.assertRaisesRegex(ValueError, "body_id"):
            process_text(
                "અનુભવ",
                observation_id="obs-1",
                provenance=provenance,
                confidence=0.5,
            )

    def test_context_and_confidence_validation_is_preserved(self) -> None:
        with self.assertRaises(TypeError):
            self.process("અનુભવ", context={"bad": object()})
        with self.assertRaisesRegex(ValueError, "confidence"):
            process_text(
                "અનુભવ",
                observation_id="obs-1",
                provenance=self.provenance,
                confidence=2.0,
            )


if __name__ == "__main__":
    unittest.main()
