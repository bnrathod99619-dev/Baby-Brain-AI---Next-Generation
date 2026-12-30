import unittest
from dataclasses import replace
from datetime import datetime

from baby_brain.contracts import FreshnessStatus, Observation, SourceProvenance, utc_now
from baby_brain.phase2_foundation import (
    Phase2ContextAssembler,
    Phase2Coordinator,
    Phase2CycleRequest,
    Phase2MemorySnapshot,
    Phase2Status,
    ProposalKind,
    SnapshotRevisionProof,
)
from baby_brain.phase3_foundation import (
    EvidenceLink,
    EvidenceSource,
    EvidenceStatus,
    ExperimentDesign,
    ExperimentPlanDraft,
    Phase3ContractError,
    Phase3Result,
    Phase3Status,
    assess_evidence,
    check_experiment_safety,
    prepare_experiment_plan,
)


class Phase3FoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        now = utc_now()
        observation = Observation(
            observation_id="observation-1",
            input_id="input-1",
            original_text="An uncertain observation",
            normalized_text="an uncertain observation",
            modality="text",
            quality_status="RAW",
            uncertainty="what happened",
            source=SourceProvenance(
                source_id="source-1",
                producer="test",
                acquisition_method="synthetic",
                acquired_at_utc=now,
            ),
            context_ref=None,
            created_at_utc=now,
        )
        self.request = Phase2CycleRequest("cycle-1", now, (observation,))
        self.snapshot = Phase2MemorySnapshot(
            snapshot_id="snapshot-1",
            source_revision="revision-1",
            captured_at_utc=now,
            freshness=FreshnessStatus.FRESH,
            complete=True,
            observations=(),
            correlation_id="cycle-1",
            revision_proof=SnapshotRevisionProof(1, 1, 1, 0, "test"),
        )
        self.result = Phase2Coordinator().run_cycle(self.request, self.snapshot)
        self.assertEqual(self.result.status, Phase2Status.PROPOSALS_READY)
        self.assertIsNotNone(self.result.proposal_batch)
        self.proposal = self.result.proposal_batch.questions[0]
        self.design = ExperimentDesign(
            question=self.proposal.content,
            hypothesis="The measured outcome meets the stated condition",
            expected_outcome="Compare the measured outcome with the condition",
            scope="The supplied test inputs only",
            method="Compare the measurements",
            stop_condition="Stop if an input or measurement is missing",
        )

    def prepare(self, request=None, snapshot=None, result=None, proposal_id=None):
        return prepare_experiment_plan(
            self.request if request is None else request,
            self.snapshot if snapshot is None else snapshot,
            self.result if result is None else result,
            self.proposal.proposal_id if proposal_id is None else proposal_id,
            design=self.design,
        )

    def test_valid_proposal_yields_only_a_traced_not_run_draft(self) -> None:
        result = self.prepare()

        self.assertEqual(result.status, Phase3Status.NOT_RUN)
        self.assertEqual(result.reason_code, "PHASE3_PLAN_DRAFT_NOT_RUN")
        self.assertEqual(result.correlation_id, "cycle-1")
        self.assertEqual(result.recorded_at_utc.utcoffset().total_seconds(), 0)
        self.assertIsNotNone(result.plan)
        self.assertEqual(result.plan.status, Phase3Status.NOT_RUN)
        self.assertEqual(result.plan.proposal_content, self.proposal.content)
        self.assertEqual(result.plan.evidence.proposal_id, self.proposal.proposal_id)
        self.assertEqual(result.plan.evidence.snapshot_id, "snapshot-1")
        self.assertEqual(result.plan.evidence.correlation_id, "cycle-1")
        self.assertEqual(result.plan.evidence.observation_ids, ("observation-1",))
        self.assertEqual(result.plan.evidence.source_revision, "revision-1")
        self.assertEqual(result.plan.design, self.design)

    def test_execution_is_always_blocked_and_unknown_plan_is_blocked(self) -> None:
        plan = self.prepare().plan
        decision = check_experiment_safety(plan)
        unknown = check_experiment_safety(None)

        self.assertEqual(decision.status, Phase3Status.BLOCKED)
        self.assertEqual(decision.reason_code, "PHASE3_EXECUTION_NOT_IMPLEMENTED")
        self.assertEqual(decision.correlation_id, "cycle-1")
        self.assertIsNone(decision.plan)
        self.assertEqual(unknown.status, Phase3Status.BLOCKED)
        self.assertEqual(unknown.reason_code, "PHASE3_PLAN_UNKNOWN")

    def test_missing_inputs_are_blocked_with_reasons(self) -> None:
        cases = (
            (None, self.snapshot, self.result, self.proposal.proposal_id, "PHASE3_REQUEST_UNKNOWN"),
            (self.request, self.snapshot, None, self.proposal.proposal_id, "PHASE3_PHASE2_RESULT_UNKNOWN"),
            (self.request, None, self.result, self.proposal.proposal_id, "PHASE3_SNAPSHOT_UNKNOWN"),
            (self.request, self.snapshot, self.result, None, "PHASE3_PROPOSAL_UNKNOWN"),
        )
        for request, snapshot, result, proposal_id, reason in cases:
            with self.subTest(reason=reason):
                decision = prepare_experiment_plan(request, snapshot, result, proposal_id)
                self.assertEqual(decision.status, Phase3Status.BLOCKED)
                self.assertEqual(decision.reason_code, reason)
                self.assertIsNone(decision.plan)

    def test_non_ready_phase2_statuses_never_create_a_plan(self) -> None:
        for status in (Phase2Status.BLOCKED, Phase2Status.STALE, Phase2Status.UNAVAILABLE):
            with self.subTest(status=status):
                result = replace(
                    self.result,
                    status=status,
                    reason_code="PHASE2_TEST_" + status.value,
                    proposal_batch=None,
                )
                decision = self.prepare(result=result)
                self.assertEqual(decision.status, Phase3Status.BLOCKED)
                self.assertEqual(decision.reason_code, result.reason_code)
                self.assertIsNone(decision.plan)

    def test_permissive_phase2_cannot_bypass_revision_proof_or_cycle_id(self) -> None:
        coordinator = Phase2Coordinator(
            context_assembler=Phase2ContextAssembler(require_revision_proof=False)
        )
        cases = (
            (replace(self.snapshot, revision_proof=None), "PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED"),
            (replace(self.snapshot, correlation_id=None), "PHASE2_SNAPSHOT_CYCLE_ID_REQUIRED"),
        )
        for snapshot, reason in cases:
            with self.subTest(reason=reason):
                result = coordinator.run_cycle(self.request, snapshot)
                self.assertEqual(result.status, Phase2Status.PROPOSALS_READY)
                decision = self.prepare(snapshot=snapshot, result=result)
                self.assertEqual(decision.status, Phase3Status.BLOCKED)
                self.assertEqual(decision.reason_code, reason)
                self.assertIsNone(decision.plan)

    def test_bad_snapshot_proof_and_freshness_block_even_after_phase2(self) -> None:
        cases = (
            (replace(self.snapshot, freshness=FreshnessStatus.STALE), "PHASE2_SNAPSHOT_STALE"),
            (replace(self.snapshot, freshness=FreshnessStatus.UNKNOWN), "PHASE2_SNAPSHOT_FRESHNESS_UNKNOWN"),
            (replace(self.snapshot, freshness=FreshnessStatus.UNAVAILABLE), "PHASE2_SNAPSHOT_UNAVAILABLE"),
            (replace(self.snapshot, complete=False), "PHASE2_SNAPSHOT_INCOMPLETE"),
            (replace(self.snapshot, correlation_id="other"), "PHASE2_SNAPSHOT_CYCLE_MISMATCH"),
            (replace(self.snapshot, revision_proof=SnapshotRevisionProof(1, 1, 2, 0, "test")), "PHASE2_SNAPSHOT_REVISION_MISMATCH"),
            (replace(self.snapshot, revision_proof=SnapshotRevisionProof(1, 1, 1, 1, "test")), "PHASE2_SNAPSHOT_COUNT_MISMATCH"),
            (replace(self.snapshot, source_revision="revision-2"), "PHASE2_SNAPSHOT_REVISION_MISMATCH"),
        )
        for snapshot, reason in cases:
            with self.subTest(reason=reason):
                decision = self.prepare(snapshot=snapshot)
                self.assertEqual(decision.status, Phase3Status.BLOCKED)
                self.assertEqual(decision.reason_code, reason)
                self.assertIsNone(decision.plan)

    def test_cycle_snapshot_context_and_observation_mismatches_are_blocked(self) -> None:
        batch = self.result.proposal_batch
        context = self.result.context
        cases = (
            (replace(self.result, correlation_id="other"), "PHASE3_CYCLE_MISMATCH"),
            (replace(self.result, context=None), "PHASE3_PHASE2_CONTEXT_UNKNOWN"),
            (replace(self.result, context=replace(context, snapshot_id="other")), "PHASE3_CONTEXT_MISMATCH"),
            (replace(self.result, proposal_batch=replace(batch, correlation_id="other")), "PHASE3_CYCLE_MISMATCH"),
            (replace(self.result, proposal_batch=replace(batch, context_observation_ids=("observation-1", "extra"))), "PHASE3_OBSERVATION_MISMATCH"),
        )
        for result, reason in cases:
            with self.subTest(reason=reason):
                decision = self.prepare(result=result)
                self.assertEqual(decision.status, Phase3Status.BLOCKED)
                self.assertEqual(decision.reason_code, reason)
                self.assertIsNone(decision.plan)

        other_snapshot = replace(self.snapshot, snapshot_id="other")
        decision = self.prepare(snapshot=other_snapshot)
        self.assertEqual(decision.status, Phase3Status.BLOCKED)
        self.assertEqual(decision.reason_code, "PHASE3_CONTEXT_MISMATCH")

        other_batch = Phase2Coordinator().run_cycle(
            self.request, other_snapshot
        ).proposal_batch
        decision = self.prepare(result=replace(self.result, proposal_batch=other_batch))
        self.assertEqual(decision.status, Phase3Status.BLOCKED)
        self.assertEqual(decision.reason_code, "PHASE3_SNAPSHOT_MISMATCH")

    def test_snapshot_observation_can_be_linked_without_becoming_verified(self) -> None:
        old_observation = replace(self.request.observations[0], observation_id="old-1")
        request = replace(self.request, observations=())
        snapshot = replace(
            self.snapshot,
            observations=(old_observation,),
            revision_proof=SnapshotRevisionProof(1, 1, 1, 1, "test"),
        )
        result = Phase2Coordinator().run_cycle(request, snapshot)
        proposal = result.proposal_batch.questions[0]

        decision = prepare_experiment_plan(
            request, snapshot, result, proposal.proposal_id,
            design=replace(self.design, question=proposal.content),
        )

        self.assertEqual(decision.status, Phase3Status.NOT_RUN)
        self.assertEqual(decision.plan.evidence.observation_ids, ("old-1",))
        self.assertEqual(check_experiment_safety(decision.plan).status, Phase3Status.BLOCKED)

    def test_missing_or_ambiguous_proposal_is_blocked(self) -> None:
        missing = self.prepare(proposal_id="not-in-the-batch")
        self.assertEqual(missing.status, Phase3Status.BLOCKED)
        self.assertEqual(missing.reason_code, "PHASE3_PROPOSAL_UNKNOWN_OR_AMBIGUOUS")

        batch = self.result.proposal_batch
        duplicate = replace(batch, questions=batch.questions + batch.questions)
        ambiguous = self.prepare(result=replace(self.result, proposal_batch=duplicate))
        self.assertEqual(ambiguous.status, Phase3Status.BLOCKED)
        self.assertEqual(ambiguous.reason_code, "PHASE3_PROPOSAL_UNKNOWN_OR_AMBIGUOUS")

    def test_invalid_input_types_raise_instead_of_looking_successful(self) -> None:
        with self.assertRaises(TypeError):
            prepare_experiment_plan(self.request, self.snapshot, self.result, True)
        with self.assertRaises(TypeError):
            check_experiment_safety(True)

    def test_invalid_contracts_cannot_represent_a_successful_plan(self) -> None:
        with self.assertRaises(Phase3ContractError):
            EvidenceLink("cycle", "proposal", "snapshot", "revision", ())
        evidence = EvidenceLink("cycle", "proposal", "snapshot", "revision", ("obs",))
        with self.assertRaises(Phase3ContractError):
            ExperimentPlanDraft(ProposalKind.HYPOTHESIS, "claim", evidence, self.design)
        with self.assertRaises(Phase3ContractError):
            Phase3Result(Phase3Status.NOT_RUN, "reason", utc_now(), "cycle")
        plan = ExperimentPlanDraft(
            ProposalKind.QUESTION, self.design.question, evidence, self.design
        )
        with self.assertRaises(Phase3ContractError):
            Phase3Result(Phase3Status.BLOCKED, "reason", utc_now(), "cycle", plan)
        with self.assertRaises(Phase3ContractError):
            Phase3Result(Phase3Status.NOT_RUN, "reason", utc_now(), "other", plan)

    def test_missing_or_mismatched_design_is_blocked(self) -> None:
        missing = prepare_experiment_plan(
            self.request, self.snapshot, self.result, self.proposal.proposal_id
        )
        self.assertEqual(missing.status, Phase3Status.BLOCKED)
        self.assertEqual(missing.reason_code, "PHASE3_DESIGN_UNKNOWN")
        mismatch = prepare_experiment_plan(
            self.request, self.snapshot, self.result, self.proposal.proposal_id,
            design=replace(self.design, question="A different question"),
        )
        self.assertEqual(mismatch.status, Phase3Status.BLOCKED)
        self.assertEqual(mismatch.reason_code, "PHASE3_QUESTION_MISMATCH")

    def test_design_requires_each_explicit_field(self) -> None:
        for name in (
            "question", "hypothesis", "expected_outcome",
            "scope", "method", "stop_condition",
        ):
            with self.subTest(field=name), self.assertRaises(Phase3ContractError):
                replace(self.design, **{name: " "})
        with self.assertRaises(TypeError):
            prepare_experiment_plan(
                self.request, self.snapshot, self.result, self.proposal.proposal_id,
                design=True,
            )

    def test_missing_evidence_metadata_is_unknown(self) -> None:
        source = EvidenceSource("origin-1", "measurement", utc_now())
        self.assertEqual(assess_evidence(()).status, EvidenceStatus.UNKNOWN)
        for name in ("original_source", "acquisition_method", "acquired_at_utc"):
            with self.subTest(field=name):
                assessment = assess_evidence((replace(source, **{name: None}),))
                self.assertEqual(assessment.status, EvidenceStatus.UNKNOWN)
                self.assertEqual(assessment.reason_code, "PHASE3_EVIDENCE_METADATA_UNKNOWN")
        with self.assertRaises(Phase3ContractError):
            EvidenceSource("origin", "measurement", datetime(2026, 1, 1))
        with self.assertRaises(Phase3ContractError):
            EvidenceSource(" ", "measurement", utc_now())
        with self.assertRaises(Phase3ContractError):
            assess_evidence(("not a source",))

    def test_duplicate_and_distinct_origins_are_not_verified(self) -> None:
        now = utc_now()
        source = EvidenceSource("origin-1", "measurement", now)
        duplicate = EvidenceSource(" origin-1 ", "another measurement", now)
        assessment = assess_evidence((source, duplicate))
        self.assertEqual(assessment.status, EvidenceStatus.INCONCLUSIVE)
        self.assertEqual(assessment.reason_code, "PHASE3_DUPLICATE_SOURCE")

        other = EvidenceSource("origin-2", "measurement", now)
        assessment = assess_evidence((source, other))
        self.assertEqual(assessment.status, EvidenceStatus.INCONCLUSIVE)
        self.assertEqual(assessment.reason_code, "PHASE3_EVIDENCE_TRUST_UNVERIFIED")


if __name__ == "__main__":
    unittest.main()
