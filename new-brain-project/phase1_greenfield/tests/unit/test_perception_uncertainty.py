import unittest
import unicodedata

from baby_brain.attention import Attention
from baby_brain.contracts import (
    FreshnessStatus,
    InputEnvelope,
    OperationalStatus,
    SourceProvenance,
    utc_now,
)
from baby_brain.coordinator import BrainCoordinator
from baby_brain.event_telemetry import InMemoryEventTelemetry
from baby_brain.innate_core import InnateCore
from baby_brain.memory_foundation import MemoryFoundation
from baby_brain.perception import Perception
from baby_brain.phase2_adapter import Phase2Adapter
from baby_brain.phase2_foundation import (
    Phase2MemorySnapshot,
    Phase2Status,
    SnapshotRevisionProof,
)
from baby_brain.safety_governor import SafetyGovernor


class PerceptionUncertaintyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SourceProvenance(
            source_id="synthetic-source",
            producer="test",
            acquisition_method="synthetic",
            acquired_at_utc=utc_now(),
        )

    def envelope(self, text: str) -> InputEnvelope:
        return InputEnvelope(
            input_id="input-1",
            text=text,
            received_at_utc=utc_now(),
            source=self.source,
        )

    def cycle_and_snapshot(self, text: str):
        innate = InnateCore()
        coordinator = BrainCoordinator(
            perception=Perception(),
            attention=Attention(),
            innate_core=innate,
            safety_governor=SafetyGovernor(innate),
            memory=MemoryFoundation(),
            telemetry=InMemoryEventTelemetry(capacity=50),
        )
        cycle = coordinator.run_cycle(self.envelope(text))
        self.assertEqual(cycle.status, OperationalStatus.COMPLETED)
        snapshot = Phase2MemorySnapshot(
            snapshot_id="synthetic-snapshot",
            source_revision="revision-1",
            captured_at_utc=utc_now(),
            freshness=FreshnessStatus.FRESH,
            complete=True,
            observations=(),
            correlation_id=cycle.cycle_id,
            revision_proof=SnapshotRevisionProof(1, 1, 1, 0, "synthetic-test"),
        )
        return cycle, snapshot

    def test_question_mark_preserves_original_text_without_truncation(self) -> None:
        for text in (" e\u0301? ", "x" * 9999 + "?"):
            with self.subTest(length=len(text)):
                result = Perception().process(self.envelope(text))
                self.assertIsNone(result.error)
                self.assertEqual(result.observation.uncertainty, text)
                self.assertEqual(result.observation.original_text, text)
                self.assertEqual(
                    result.observation.normalized_text, unicodedata.normalize("NFC", text)
                )

    def test_gujarati_cues_are_words_not_word_parts(self) -> None:
        matching = (
            "આ કેમ થયું", "શું થયું", "શા   માટે થયું",
            "અજાણ્યું છે", "મને\nખબર નથી", "(કેમ)",
        )
        for text in matching:
            with self.subTest(text=text):
                result = Perception().process(self.envelope(text))
                self.assertEqual(result.observation.uncertainty, text)

        nonmatching = (
            "કેમિકલ", "નકેમ", "શુંક", "અજાણ્યુંપણું",
            "શા માટેનું", "મને ખબર નથીપણ", "કેમ\u200dક",
        )
        for text in nonmatching:
            with self.subTest(text=text):
                result = Perception().process(self.envelope(text))
                self.assertIsNone(result.observation.uncertainty)

    def test_text_without_a_cue_has_no_uncertainty(self) -> None:
        result = Perception().process(self.envelope("આ એક સામાન્ય નોંધ છે."))
        self.assertIsNone(result.error)
        self.assertIsNone(result.observation.uncertainty)

    def test_phase1_to_phase2_question_and_exact_context_limit(self) -> None:
        text = "વાદળ કેમ બને છે"
        cycle, snapshot = self.cycle_and_snapshot(text)
        result = Phase2Adapter().run_cycle(cycle, snapshot)
        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(cycle.observation.uncertainty, text)
        self.assertEqual(len(result.proposal_batch.questions), 1)
        question = result.proposal_batch.questions[0]
        self.assertIn(text, question.content)
        self.assertEqual(
            question.evidence.supporting_observation_ids,
            (cycle.observation.observation_id,),
        )
        self.assertEqual(
            Phase2Adapter().run_cycle(cycle, None).status,
            Phase2Status.UNAVAILABLE,
        )

        for reductions, expected_count, expected_status in (
            (2, 10_000, Phase2Status.PROPOSALS_READY),
            (1, 10_001, Phase2Status.BLOCKED),
        ):
            with self.subTest(context_characters=expected_count):
                boundary_text = "e\u0301" * reductions + "x" * (3333 - 2 * reductions) + "?"
                cycle, snapshot = self.cycle_and_snapshot(boundary_text)
                observation = cycle.observation
                self.assertEqual(observation.uncertainty, boundary_text)
                self.assertEqual(
                    len(observation.original_text)
                    + len(observation.normalized_text)
                    + len(observation.uncertainty),
                    expected_count,
                )
                result = Phase2Adapter().run_cycle(cycle, snapshot)
                self.assertEqual(result.status, expected_status)
                if expected_status is Phase2Status.BLOCKED:
                    self.assertEqual(result.reason_code, "PHASE2_CONTEXT_CHARACTER_LIMIT")
                    self.assertIsNone(result.proposal_batch)
                else:
                    self.assertEqual(len(result.proposal_batch.questions), 1)


if __name__ == "__main__":
    unittest.main()
