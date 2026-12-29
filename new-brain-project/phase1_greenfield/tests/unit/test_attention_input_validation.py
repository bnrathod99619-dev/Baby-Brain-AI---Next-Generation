import unittest

from baby_brain.attention import Attention
from baby_brain.contracts import Observation, SourceProvenance, utc_now


class AttentionInputValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        now = utc_now()
        source = SourceProvenance(
            source_id="source-1",
            producer="test",
            acquisition_method="synthetic",
            acquired_at_utc=now,
        )
        self.observation = Observation(
            observation_id="observation-1",
            input_id="input-1",
            original_text="sample",
            normalized_text="sample",
            modality="text",
            quality_status="ACCEPTED",
            uncertainty=None,
            source=source,
            context_ref=None,
            created_at_utc=now,
        )

    def test_rejects_non_observation(self) -> None:
        with self.assertRaises(TypeError):
            Attention().assess(None)  # type: ignore[arg-type]

    def test_rejects_boolean_user_priority(self) -> None:
        with self.assertRaises(TypeError):
            Attention().assess(self.observation, user_priority=True)

    def test_rejects_empty_correlation_id(self) -> None:
        with self.assertRaises(ValueError):
            Attention().assess(self.observation, correlation_id="")


if __name__ == "__main__":
    unittest.main()
