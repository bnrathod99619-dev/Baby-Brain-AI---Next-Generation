import unittest
from dataclasses import replace
from typing import Optional
from unittest.mock import Mock

from baby_brain.contracts import (
    FreshnessStatus,
    Observation,
    OperationalStatus,
    SourceProvenance,
    utc_now,
)
from baby_brain.coordinator import CycleResult
from baby_brain.phase2_adapter import Phase2Adapter, Phase2AdapterError
from baby_brain.phase2_foundation import (
    Phase2CycleRequest,
    Phase2MemorySnapshot,
    Phase2Status,
    SnapshotRevisionProof,
)


class Phase2AdapterTests(unittest.TestCase):
    @staticmethod
    def _observation() -> Observation:
        now = utc_now()
        return Observation(
            observation_id="observation-1",
            input_id="input-1",
            original_text="sample",
            normalized_text="sample",
            modality="TEXT",
            quality_status="ACCEPTED",
            uncertainty=None,
            source=SourceProvenance(
                source_id="source-1",
                producer="test",
                acquisition_method="synthetic",
                acquired_at_utc=now,
            ),
            context_ref=None,
            created_at_utc=now,
        )

    @classmethod
    def _cycle_result(
        cls,
        status: OperationalStatus = OperationalStatus.COMPLETED,
        perception_status: OperationalStatus = OperationalStatus.COMPLETED,
        observation: Optional[Observation] = None,
    ) -> CycleResult:
        return CycleResult(
            cycle_id="cycle-1",
            input_id="input-1",
            status=status,
            perception_status=perception_status,
            attention_status=OperationalStatus.UNKNOWN,
            memory_status=OperationalStatus.UNAVAILABLE,
            observation=observation,
            attention=None,
            events=(),
            errors=(),
        )

    @staticmethod
    def _snapshot(
        freshness: FreshnessStatus = FreshnessStatus.FRESH,
        complete: bool = True,
    ) -> Phase2MemorySnapshot:
        return Phase2MemorySnapshot(
            snapshot_id="snapshot-1",
            source_revision="revision-1",
            captured_at_utc=utc_now(),
            freshness=freshness,
            complete=complete,
            observations=(),
            correlation_id="cycle-1",
            revision_proof=SnapshotRevisionProof(
                start_revision=1,
                pinned_revision=1,
                end_revision=1,
                authoritative_count=0,
                scope_label="test_observations",
            ),
        )

    def test_completed_phase1_observation_becomes_correlated_request(self) -> None:
        cycle_result = self._cycle_result(observation=self._observation())

        request = Phase2Adapter.create_request(cycle_result)

        self.assertIsInstance(request, Phase2CycleRequest)
        self.assertEqual(request.correlation_id, cycle_result.cycle_id)
        self.assertEqual(request.observations, (cycle_result.observation,))
        self.assertIs(request.observations[0], cycle_result.observation)
        self.assertEqual(request.requested_at_utc.utcoffset().total_seconds(), 0)

    def test_failed_or_incomplete_phase1_result_cannot_create_request(self) -> None:
        failed_cycle = self._cycle_result(
            status=OperationalStatus.FAILED,
            perception_status=OperationalStatus.FAILED,
            observation=None,
        )
        missing_observation = self._cycle_result(observation=None)
        incomplete_perception = self._cycle_result(
            perception_status=OperationalStatus.FAILED
        )

        for result in (failed_cycle, missing_observation, incomplete_perception):
            with self.subTest(result=result):
                with self.assertRaises(Phase2AdapterError):
                    Phase2Adapter.create_request(result)

    def test_failed_phase1_cycle_does_not_call_phase2(self) -> None:
        coordinator = Mock()
        adapter = Phase2Adapter(coordinator=coordinator)
        failed_cycle = self._cycle_result(
            status=OperationalStatus.FAILED,
            perception_status=OperationalStatus.FAILED,
        )

        with self.assertRaises(Phase2AdapterError):
            adapter.run_cycle(failed_cycle, self._snapshot())

        coordinator.run_cycle.assert_not_called()

    def test_mismatched_phase1_input_identity_is_rejected(self) -> None:
        observation = self._observation()
        cycle_result = self._cycle_result(
            observation=Observation(
                observation_id=observation.observation_id,
                input_id="different-input",
                original_text=observation.original_text,
                normalized_text=observation.normalized_text,
                modality=observation.modality,
                quality_status=observation.quality_status,
                uncertainty=observation.uncertainty,
                source=observation.source,
                context_ref=observation.context_ref,
                created_at_utc=observation.created_at_utc,
            )
        )

        with self.assertRaises(Phase2AdapterError):
            Phase2Adapter.create_request(cycle_result)

    def test_missing_snapshot_returns_explicit_unavailable_result(self) -> None:
        result = Phase2Adapter().run_cycle(
            self._cycle_result(observation=self._observation()), snapshot=None
        )

        self.assertEqual(result.status, Phase2Status.UNAVAILABLE)
        self.assertEqual(
            result.reason_code, "PHASE2_MEMORY_SNAPSHOT_UNAVAILABLE"
        )
        self.assertIsNone(result.proposal_batch)

    def test_adapter_blocks_snapshot_without_revision_proof_by_default(self) -> None:
        result = Phase2Adapter().run_cycle(
            self._cycle_result(observation=self._observation()),
            replace(self._snapshot(), revision_proof=None),
        )

        self.assertEqual(result.status, Phase2Status.BLOCKED)
        self.assertEqual(
            result.reason_code, "PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED"
        )
        self.assertIsNone(result.proposal_batch)

    def test_adapter_accepts_cycle_matched_snapshot_with_proof(self) -> None:
        result = Phase2Adapter().run_cycle(
            self._cycle_result(observation=self._observation()),
            self._snapshot(),
        )

        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertIsNotNone(result.proposal_batch)

    def test_unusable_snapshot_never_becomes_a_successful_phase2_result(self) -> None:
        adapter = Phase2Adapter()

        stale = adapter.run_cycle(
            self._cycle_result(observation=self._observation()),
            self._snapshot(freshness=FreshnessStatus.STALE),
        )
        incomplete = adapter.run_cycle(
            self._cycle_result(observation=self._observation()),
            self._snapshot(complete=False),
        )

        self.assertEqual(stale.status, Phase2Status.STALE)
        self.assertIsNone(stale.proposal_batch)
        self.assertEqual(incomplete.status, Phase2Status.BLOCKED)
        self.assertIsNone(incomplete.proposal_batch)


if __name__ == "__main__":
    unittest.main()
