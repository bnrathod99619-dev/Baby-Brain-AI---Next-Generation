import unittest
from dataclasses import replace
from unittest.mock import patch
from typing import Optional

from baby_brain.contracts import (
    FreshnessStatus,
    Observation,
    SourceProvenance,
    utc_now,
)
from baby_brain.phase2_foundation import (
    CONTEXT_ASSEMBLY_TARGET_MS,
    MAX_CONTEXT_CHARACTERS,
    MAX_EXISTING_MEMORY_OBSERVATIONS,
    MAX_NEW_OBSERVATIONS,
    MAX_CONTEXT_OBSERVATIONS,
    Phase2ContextBundle,
    Phase2ContextLimits,
    Phase2ContractError,
    Phase2Coordinator,
    Phase2CycleRequest,
    Phase2MemorySnapshot,
    Phase2Proposal,
    Phase2ProposalBatch,
    Phase2ProposalEvidence,
    Phase2Status,
    ProposalKind,
    ProposalStatus,
    ReasoningStatus,
    SnapshotRevisionProof,
    VerificationStatus,
)


class Phase2FoundationTests(unittest.TestCase):
    @staticmethod
    def _observation(
        observation_id: str,
        original_text: str = "",
        normalized_text: str = "",
        uncertainty: Optional[str] = None,
    ) -> Observation:
        now = utc_now()
        return Observation(
            observation_id=observation_id,
            input_id="input-" + observation_id,
            original_text=original_text,
            normalized_text=normalized_text,
            modality="text",
            quality_status="RAW",
            uncertainty=uncertainty,
            source=SourceProvenance(
                source_id="source-" + observation_id,
                producer="phase2-unit-test",
                acquisition_method="caller_supplied",
                acquired_at_utc=now,
            ),
            context_ref=None,
            created_at_utc=now,
        )

    @classmethod
    def _request(cls, observations=(), schema_version=1) -> Phase2CycleRequest:
        return Phase2CycleRequest(
            correlation_id="cycle-1",
            requested_at_utc=utc_now(),
            observations=tuple(observations),
            schema_version=schema_version,
        )

    @classmethod
    def _snapshot(
        cls,
        observations=(),
        freshness=FreshnessStatus.FRESH,
        complete=True,
        schema_version=1,
    ) -> Phase2MemorySnapshot:
        observations = tuple(observations)
        return Phase2MemorySnapshot(
            snapshot_id="snapshot-1",
            source_revision="revision-1",
            captured_at_utc=utc_now(),
            freshness=freshness,
            complete=complete,
            observations=observations,
            schema_version=schema_version,
            correlation_id="cycle-1",
            revision_proof=SnapshotRevisionProof(
                start_revision=1,
                pinned_revision=1,
                end_revision=1,
                authoritative_count=len(observations),
                scope_label="test_observations",
            ),
        )

    def test_owner_approved_context_limits_are_the_defaults(self) -> None:
        limits = Phase2ContextLimits()

        self.assertEqual(limits.max_new_observations, 20)
        self.assertEqual(limits.max_existing_memory_observations, 20)
        self.assertEqual(limits.max_total_observations, 40)
        self.assertEqual(limits.max_context_characters, 10_000)
        self.assertEqual(limits.context_assembly_target_ms, 500)
        self.assertEqual(MAX_NEW_OBSERVATIONS, 20)
        self.assertEqual(MAX_EXISTING_MEMORY_OBSERVATIONS, 20)
        self.assertEqual(MAX_CONTEXT_OBSERVATIONS, 40)
        self.assertEqual(MAX_CONTEXT_CHARACTERS, 10_000)
        self.assertEqual(CONTEXT_ASSEMBLY_TARGET_MS, 500)

    def test_context_limits_reject_invalid_or_more_permissive_values(self) -> None:
        invalid_limits = (
            {"max_new_observations": 0},
            {"max_existing_memory_observations": -1},
            {"max_context_characters": -1},
            {"context_assembly_target_ms": True},
            {"max_new_observations": 21},
            {"max_existing_memory_observations": 21},
            {"max_context_characters": 10_001},
            {"context_assembly_target_ms": 501},
        )
        for overrides in invalid_limits:
            with self.subTest(overrides=overrides):
                with self.assertRaises(Phase2ContractError):
                    Phase2ContextLimits(**overrides)

    def test_exact_observation_limit_is_accepted(self) -> None:
        request = self._request(
            self._observation("request-{}".format(index))
            for index in range(MAX_NEW_OBSERVATIONS)
        )
        snapshot = self._snapshot(
            self._observation("snapshot-{}".format(index))
            for index in range(MAX_EXISTING_MEMORY_OBSERVATIONS)
        )

        result = Phase2Coordinator().run_cycle(request, snapshot)

        self.assertIsNotNone(result.context)
        self.assertEqual(
            len(result.context.request_observation_ids)
            + len(result.context.snapshot_observation_ids),
            MAX_CONTEXT_OBSERVATIONS,
        )

    def test_each_observation_group_is_limited_independently(self) -> None:
        oversized_request = self._request(
            self._observation("request-{}".format(index))
            for index in range(MAX_NEW_OBSERVATIONS + 1)
        )
        oversized_snapshot = self._snapshot(
            self._observation("snapshot-{}".format(index))
            for index in range(MAX_EXISTING_MEMORY_OBSERVATIONS + 1)
        )
        coordinator = Phase2Coordinator()

        request_result = coordinator.run_cycle(oversized_request, self._snapshot())
        snapshot_result = coordinator.run_cycle(self._request(), oversized_snapshot)

        self.assertEqual(request_result.status, Phase2Status.BLOCKED)
        self.assertEqual(
            request_result.reason_code, "PHASE2_NEW_OBSERVATION_LIMIT"
        )
        self.assertIsNone(request_result.context)
        self.assertEqual(snapshot_result.status, Phase2Status.BLOCKED)
        self.assertEqual(
            snapshot_result.reason_code, "PHASE2_MEMORY_OBSERVATION_LIMIT"
        )
        self.assertIsNone(snapshot_result.context)

    def test_exact_character_limit_is_accepted(self) -> None:
        request = self._request(
            (
                self._observation(
                    "text-1",
                    original_text="x" * 6_000,
                    normalized_text="y" * 4_000,
                ),
            )
        )

        result = Phase2Coordinator().run_cycle(request, self._snapshot())

        self.assertIsNotNone(result.context)
        self.assertEqual(result.reason_code, "PHASE2_NAMED_RULES_UNAVAILABLE")

    def test_character_limit_excess_is_blocked(self) -> None:
        request = self._request(
            (
                self._observation(
                    "text-1",
                    original_text="x" * 6_000,
                    normalized_text="y" * (MAX_CONTEXT_CHARACTERS - 5_999),
                ),
            )
        )

        result = Phase2Coordinator().run_cycle(request, self._snapshot())

        self.assertEqual(result.status, Phase2Status.BLOCKED)
        self.assertEqual(result.reason_code, "PHASE2_CONTEXT_CHARACTER_LIMIT")
        self.assertIsNone(result.context)

    def test_uncertainty_annotation_counts_toward_context_character_limit(self) -> None:
        request = self._request(
            (
                self._observation(
                    "text-1",
                    original_text="x" * MAX_CONTEXT_CHARACTERS,
                    uncertainty="u",
                ),
            )
        )

        result = Phase2Coordinator().run_cycle(request, self._snapshot())

        self.assertEqual(result.status, Phase2Status.BLOCKED)
        self.assertEqual(result.reason_code, "PHASE2_CONTEXT_CHARACTER_LIMIT")
        self.assertIsNone(result.context)

    def test_assembly_target_boundary_is_reported_without_blocking(self) -> None:
        request = self._request((self._observation("text-1"),))
        snapshot = self._snapshot()
        boundary_ns = CONTEXT_ASSEMBLY_TARGET_MS * 1_000_000

        with patch(
            "baby_brain.phase2_foundation.monotonic_ns",
            side_effect=[0, boundary_ns],
        ):
            result = Phase2Coordinator().run_cycle(request, snapshot)

        self.assertEqual(result.reason_code, "PHASE2_NAMED_RULES_UNAVAILABLE")
        self.assertIsNotNone(result.context)
        self.assertEqual(result.context.assembly_duration_ms, 500)
        self.assertFalse(result.context.assembly_target_exceeded)

    def test_assembly_target_overrun_is_reported_but_does_not_block(self) -> None:
        request = self._request((self._observation("text-1"),))
        snapshot = self._snapshot()
        over_target_ns = CONTEXT_ASSEMBLY_TARGET_MS * 1_000_000 + 1

        with patch(
            "baby_brain.phase2_foundation.monotonic_ns",
            side_effect=[0, over_target_ns],
        ):
            result = Phase2Coordinator().run_cycle(request, snapshot)

        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(result.reason_code, "PHASE2_NAMED_RULES_UNAVAILABLE")
        self.assertIsNotNone(result.context)
        self.assertGreater(result.context.assembly_duration_ms, 500)
        self.assertTrue(result.context.assembly_target_exceeded)

    def test_missing_snapshot_and_explicitly_missing_limits_fail_closed(self) -> None:
        request = self._request()
        coordinator = Phase2Coordinator()

        no_snapshot = coordinator.run_cycle(request, None)
        no_limits = coordinator.run_cycle(request, self._snapshot(), limits=None)

        self.assertEqual(no_snapshot.status, Phase2Status.UNAVAILABLE)
        self.assertEqual(
            no_snapshot.reason_code, "PHASE2_MEMORY_SNAPSHOT_UNAVAILABLE"
        )
        self.assertEqual(no_limits.status, Phase2Status.BLOCKED)
        self.assertEqual(no_limits.reason_code, "PHASE2_CONTEXT_LIMITS_REQUIRED")

    def test_default_coordinator_blocks_missing_cycle_id_or_revision_proof(self) -> None:
        snapshot = self._snapshot()
        coordinator = Phase2Coordinator()

        no_cycle = coordinator.run_cycle(
            self._request(), replace(snapshot, correlation_id=None)
        )
        no_proof = coordinator.run_cycle(
            self._request(), replace(snapshot, revision_proof=None)
        )

        self.assertEqual(no_cycle.status, Phase2Status.BLOCKED)
        self.assertEqual(no_cycle.reason_code, "PHASE2_SNAPSHOT_CYCLE_ID_REQUIRED")
        self.assertIsNone(no_cycle.proposal_batch)
        self.assertEqual(no_proof.status, Phase2Status.BLOCKED)
        self.assertEqual(
            no_proof.reason_code, "PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED"
        )
        self.assertIsNone(no_proof.proposal_batch)

    def test_default_coordinator_blocks_inconsistent_snapshot_evidence(self) -> None:
        snapshot = self._snapshot()
        proof = snapshot.revision_proof
        if proof is None:
            self.fail("Test snapshot must include a revision proof.")
        cases = (
            (replace(snapshot, correlation_id="other-cycle"),
             "PHASE2_SNAPSHOT_CYCLE_MISMATCH"),
            (replace(snapshot, revision_proof=replace(proof, end_revision=2)),
             "PHASE2_SNAPSHOT_REVISION_MISMATCH"),
            (replace(snapshot, revision_proof=replace(proof, authoritative_count=1)),
             "PHASE2_SNAPSHOT_COUNT_MISMATCH"),
            (replace(snapshot, source_revision="revision-2"),
             "PHASE2_SNAPSHOT_REVISION_MISMATCH"),
        )
        coordinator = Phase2Coordinator()
        for invalid_snapshot, reason in cases:
            with self.subTest(reason=reason):
                result = coordinator.run_cycle(self._request(), invalid_snapshot)
                self.assertEqual(result.status, Phase2Status.BLOCKED)
                self.assertEqual(result.reason_code, reason)
                self.assertIsNone(result.proposal_batch)

    def test_snapshot_freshness_states_are_not_collapsed(self) -> None:
        cases = (
            (FreshnessStatus.STALE, Phase2Status.STALE, "PHASE2_SNAPSHOT_STALE"),
            (
                FreshnessStatus.UNKNOWN,
                Phase2Status.BLOCKED,
                "PHASE2_SNAPSHOT_FRESHNESS_UNKNOWN",
            ),
            (
                FreshnessStatus.UNAVAILABLE,
                Phase2Status.UNAVAILABLE,
                "PHASE2_SNAPSHOT_UNAVAILABLE",
            ),
        )
        for freshness, expected_status, expected_reason in cases:
            with self.subTest(freshness=freshness):
                result = Phase2Coordinator().run_cycle(
                    self._request(), self._snapshot(freshness=freshness)
                )

                self.assertEqual(result.status, expected_status)
                self.assertEqual(result.reason_code, expected_reason)
                self.assertIsNone(result.context)

    def test_incomplete_snapshot_and_duplicate_cross_source_ids_block(self) -> None:
        observation = self._observation("duplicate-id")
        coordinator = Phase2Coordinator()

        incomplete = coordinator.run_cycle(
            self._request(), self._snapshot(complete=False)
        )
        duplicate = coordinator.run_cycle(
            self._request((observation,)), self._snapshot((observation,))
        )

        self.assertEqual(incomplete.status, Phase2Status.BLOCKED)
        self.assertEqual(incomplete.reason_code, "PHASE2_SNAPSHOT_INCOMPLETE")
        self.assertEqual(duplicate.status, Phase2Status.BLOCKED)
        self.assertEqual(duplicate.reason_code, "PHASE2_DUPLICATE_OBSERVATION_ID")

    def test_schema_version_must_be_an_integer(self) -> None:
        for schema_version in (1.0, True):
            with self.subTest(schema_version=schema_version):
                with self.assertRaises(Phase2ContractError):
                    self._request(schema_version=schema_version)

    def test_explicit_uncertainty_produces_traceable_gap_and_question(self) -> None:
        observation = self._observation(
            "uncertain-1", uncertainty="need another source"
        )
        snapshot = self._snapshot()

        result = Phase2Coordinator().run_cycle(
            self._request((observation,)), snapshot
        )

        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(len(result.proposal_batch.gaps), 1)
        self.assertEqual(len(result.proposal_batch.questions), 1)
        for proposal in (
            result.proposal_batch.gaps[0],
            result.proposal_batch.questions[0],
        ):
            self.assertEqual(
                proposal.evidence.supporting_observation_ids,
                ("uncertain-1",),
            )
            self.assertEqual(proposal.evidence.snapshot_id, snapshot.snapshot_id)
            self.assertEqual(proposal.status, ProposalStatus.PROPOSAL)
            self.assertEqual(
                proposal.verification_status, VerificationStatus.UNVERIFIED
            )
        self.assertEqual(
            result.proposal_batch.questions[0].parent_proposal_ids,
            (result.proposal_batch.gaps[0].proposal_id,),
        )

    def test_duplicate_uncertainty_proposals_merge_evidence(self) -> None:
        observations = (
            self._observation("uncertain-1", uncertainty="Need   another source"),
            self._observation("uncertain-2", uncertainty=" need another SOURCE "),
        )
        result = Phase2Coordinator().run_cycle(
            self._request(observations), self._snapshot()
        )

        self.assertEqual(len(result.proposal_batch.gaps), 1)
        self.assertEqual(len(result.proposal_batch.questions), 1)
        for proposal in (
            result.proposal_batch.gaps[0],
            result.proposal_batch.questions[0],
        ):
            self.assertEqual(
                proposal.evidence.supporting_observation_ids,
                ("uncertain-1", "uncertain-2"),
            )

    def test_gap_and_question_proposals_are_capped_and_report_truncation(self) -> None:
        observations = tuple(
            self._observation(
                "uncertain-{}".format(index),
                uncertainty="distinct uncertainty {}".format(index),
            )
            for index in range(6)
        )
        result = Phase2Coordinator().run_cycle(
            self._request(observations), self._snapshot()
        )

        self.assertEqual(len(result.proposal_batch.gaps), 5)
        self.assertEqual(len(result.proposal_batch.questions), 5)
        self.assertEqual(
            result.proposal_batch.truncated_categories,
            (ProposalKind.GAP, ProposalKind.QUESTION),
        )

    def test_no_explicit_uncertainty_creates_no_gap_or_question(self) -> None:
        result = Phase2Coordinator().run_cycle(
            self._request((self._observation("known-1"),)), self._snapshot()
        )

        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(result.proposal_batch.gaps, ())
        self.assertEqual(result.proposal_batch.questions, ())

    def test_hypotheses_and_reasoning_wait_for_approved_named_rules(self) -> None:
        result = Phase2Coordinator().run_cycle(self._request(), self._snapshot())

        self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(result.reason_code, "PHASE2_NAMED_RULES_UNAVAILABLE")
        self.assertEqual(
            result.proposal_batch.reasoning_status, ReasoningStatus.NEEDS_REVIEW
        )
        self.assertEqual(
            result.proposal_batch.reasoning_reason_code,
            "PHASE2_NAMED_RULES_UNAVAILABLE",
        )
        self.assertEqual(result.proposal_batch.hypotheses, ())
        self.assertEqual(result.proposal_batch.reasoning_proposals, ())
        self.assertEqual(
            result.completed_stages,
            ("context_assembly", "gap_detection", "question_proposal"),
        )
        self.assertIsInstance(result.context, Phase2ContextBundle)

    def test_proposal_contract_requires_evidence_and_unverified_state(self) -> None:
        with self.assertRaises(Phase2ContractError):
            Phase2ProposalEvidence(
                supporting_observation_ids=(), snapshot_id="snapshot-1"
            )
        with self.assertRaises(Phase2ContractError):
            Phase2Proposal(
                proposal_id="proposal-1",
                kind=ProposalKind.GAP,
                content="candidate",
                evidence=Phase2ProposalEvidence(
                    supporting_observation_ids=("observation-1",),
                    snapshot_id="snapshot-1",
                ),
                verification_status="VERIFIED",
            )

    def test_hypothesis_and_reasoning_proposals_share_the_five_item_cap(self) -> None:
        evidence = Phase2ProposalEvidence(
            supporting_observation_ids=("observation-1",),
            snapshot_id="snapshot-1",
        )

        def candidate(index, kind):
            return Phase2Proposal(
                proposal_id="proposal-{}".format(index),
                kind=kind,
                content="candidate {}".format(index),
                evidence=evidence,
            )

        with self.assertRaises(Phase2ContractError):
            Phase2ProposalBatch(
                correlation_id="cycle-1",
                snapshot_id="snapshot-1",
                context_observation_ids=("observation-1",),
                gaps=(),
                questions=(),
                hypotheses=tuple(
                    candidate(index, ProposalKind.HYPOTHESIS)
                    for index in range(3)
                ),
                reasoning_proposals=tuple(
                    candidate(index + 3, ProposalKind.REASONING)
                    for index in range(3)
                ),
                reasoning_status=ReasoningStatus.NEEDS_REVIEW,
                reasoning_reason_code="PHASE2_NAMED_RULES_UNAVAILABLE",
            )


if __name__ == "__main__":
    unittest.main()
