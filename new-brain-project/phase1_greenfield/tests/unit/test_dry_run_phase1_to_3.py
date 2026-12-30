import inspect
import unittest
from contextlib import ExitStack
from dataclasses import replace
from unittest.mock import patch

from baby_brain.attention import Attention
from baby_brain.contracts import (
    ActionKind,
    FreshnessStatus,
    InputEnvelope,
    Observation,
    OperationalStatus,
    SafetyOutcome,
    SafetyRequest,
    SourceProvenance,
    utc_now,
)
from baby_brain.coordinator import BrainCoordinator
from baby_brain.event_telemetry import InMemoryEventTelemetry
from baby_brain.innate_core import InnateCore
from baby_brain.memory_foundation import MemoryFoundation, PersistenceDisabledError
from baby_brain.perception import Perception
from baby_brain.phase2_adapter import Phase2Adapter
from baby_brain.phase2_foundation import (
    Phase2Coordinator,
    Phase2MemorySnapshot,
    Phase2Status,
    SnapshotRevisionProof,
)
from baby_brain.phase3_foundation import (
    ExperimentDesign,
    Phase3Status,
    check_experiment_safety,
    prepare_experiment_plan,
)
from baby_brain.safety_governor import SafetyGovernor


class Phase1To3DryRunTests(unittest.TestCase):
    def setUp(self) -> None:
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.io_guards = []
        for target in (
            "builtins.open",
            "io.open",
            "os.open",
            "os.remove",
            "os.unlink",
            "os.rename",
            "os.replace",
            "sqlite3.connect",
            "socket.create_connection",
            "socket.socket.connect",
            "subprocess.Popen",
            "os.system",
        ):
            guard = stack.enter_context(
                patch(target, side_effect=AssertionError("unexpected external operation"))
            )
            self.io_guards.append(guard)

        now = utc_now()
        source = SourceProvenance(
            source_id="synthetic-source",
            producer="dry-run-test",
            acquisition_method="synthetic",
            acquired_at_utc=now,
        )
        self.memory = MemoryFoundation()
        self.innate = InnateCore()
        self.governor = SafetyGovernor(self.innate)
        phase1 = BrainCoordinator(
            perception=Perception(),
            attention=Attention(),
            innate_core=self.innate,
            safety_governor=self.governor,
            memory=self.memory,
            telemetry=InMemoryEventTelemetry(capacity=50),
        )
        self.cycle = phase1.run_cycle(
            InputEnvelope(
                input_id="dry-run-input",
                text="A sample observation",
                received_at_utc=now,
                source=source,
            )
        )
        self.assertEqual(self.cycle.status, OperationalStatus.COMPLETED)
        self.assertIsNotNone(self.cycle.observation)
        self.request = Phase2Adapter.create_request(self.cycle)
        past_observation = Observation(
            observation_id="synthetic-past-observation",
            input_id="synthetic-past-input",
            original_text="Synthetic past observation",
            normalized_text="Synthetic past observation",
            modality="TEXT",
            quality_status="RAW",
            uncertainty="What additional evidence is needed?",
            source=source,
            context_ref=None,
            created_at_utc=now,
        )
        self.snapshot = Phase2MemorySnapshot(
            snapshot_id="synthetic-snapshot",
            source_revision="revision-1",
            captured_at_utc=now,
            freshness=FreshnessStatus.FRESH,
            complete=True,
            observations=(past_observation,),
            correlation_id=self.cycle.cycle_id,
            revision_proof=SnapshotRevisionProof(1, 1, 1, 1, "synthetic-test"),
        )

    def make_draft(self):
        phase2 = Phase2Coordinator().run_cycle(self.request, self.snapshot)
        self.assertEqual(phase2.status, Phase2Status.PROPOSALS_READY)
        self.assertIsNotNone(phase2.proposal_batch)
        self.assertEqual(len(phase2.proposal_batch.questions), 1)
        question = phase2.proposal_batch.questions[0]
        design = ExperimentDesign(
            question=question.content,
            hypothesis="A synthetic outcome matches the proposed condition",
            expected_outcome="Compare the supplied outcome with the condition",
            scope="Synthetic dry-run data only",
            method="A future comparison, not executed here",
            stop_condition="Stop if the required information is absent",
        )
        phase3 = prepare_experiment_plan(
            self.request, self.snapshot, phase2, question.proposal_id, design=design
        )
        return phase2, question, phase3

    def test_phase1_observation_reaches_an_unrun_phase3_question(self) -> None:
        phase2, question, phase3 = self.make_draft()

        self.assertIs(self.request.observations[0], self.cycle.observation)
        self.assertIsNone(self.cycle.observation.uncertainty)
        self.assertEqual(phase2.correlation_id, self.cycle.cycle_id)
        self.assertEqual(
            phase2.context.request_observation_ids,
            (self.cycle.observation.observation_id,),
        )
        self.assertEqual(
            question.evidence.supporting_observation_ids,
            ("synthetic-past-observation",),
        )
        self.assertEqual(phase3.status, Phase3Status.NOT_RUN)
        self.assertEqual(phase3.correlation_id, self.cycle.cycle_id)
        self.assertEqual(phase3.plan.evidence.proposal_id, question.proposal_id)
        self.assertEqual(phase3.plan.proposal_content, question.content)
        self.assertEqual(phase3.plan.design.question, question.content)
        self.assertEqual(phase3.plan.evidence.snapshot_id, self.snapshot.snapshot_id)
        self.assertEqual(check_experiment_safety(phase3.plan).status, Phase3Status.BLOCKED)

    def test_missing_proof_wrong_revision_and_wrong_cycle_do_not_advance(self) -> None:
        cases = (
            (replace(self.snapshot, revision_proof=None), "PHASE2_SNAPSHOT_REVISION_PROOF_REQUIRED"),
            (
                replace(self.snapshot, revision_proof=SnapshotRevisionProof(1, 1, 2, 1, "synthetic-test")),
                "PHASE2_SNAPSHOT_REVISION_MISMATCH",
            ),
            (replace(self.snapshot, correlation_id="different-cycle"), "PHASE2_SNAPSHOT_CYCLE_MISMATCH"),
        )
        for snapshot, reason in cases:
            with self.subTest(reason=reason):
                phase2 = Phase2Coordinator().run_cycle(self.request, snapshot)
                self.assertEqual(phase2.status, Phase2Status.BLOCKED)
                self.assertEqual(phase2.reason_code, reason)
                self.assertIsNone(phase2.proposal_batch)
                phase3 = prepare_experiment_plan(
                    self.request, snapshot, phase2, "no-question"
                )
                self.assertEqual(phase3.status, Phase3Status.BLOCKED)
                self.assertEqual(phase3.reason_code, reason)
                self.assertIsNone(phase3.plan)

    def test_boolean_approval_does_not_authorize_execution_or_persistence(self) -> None:
        _, _, phase3 = self.make_draft()
        self.assertNotIn("approved", inspect.signature(check_experiment_safety).parameters)
        self.assertEqual(check_experiment_safety(phase3.plan).status, Phase3Status.BLOCKED)

        for action, expected in (
            (ActionKind.LOCAL_COMPUTATION, SafetyOutcome.DEFER),
            (ActionKind.EXTERNAL_ACTION, SafetyOutcome.DENY),
            (ActionKind.OBSERVATION_PERSIST, SafetyOutcome.DEFER),
        ):
            with self.subTest(action=action):
                request = SafetyRequest(
                    request_id="synthetic-approval",
                    action_kind=action,
                    target="synthetic-target",
                    policy_version=self.innate.read_policy().version,
                    risk_evidence=None,
                    requires_human_approval=True,
                    approval_verified=True,
                    requested_at_utc=utc_now(),
                )
                decision = self.governor.evaluate(request, self.cycle.cycle_id).decision
                self.assertEqual(decision.outcome, expected)
        with self.assertRaises(PersistenceDisabledError):
            self.memory.store_observation(self.cycle.observation)

    def test_no_uncertainty_produces_no_question(self) -> None:
        snapshot = replace(
            self.snapshot,
            observations=(),
            revision_proof=SnapshotRevisionProof(1, 1, 1, 0, "synthetic-test"),
        )
        phase2 = Phase2Coordinator().run_cycle(self.request, snapshot)
        self.assertEqual(phase2.status, Phase2Status.PROPOSALS_READY)
        self.assertEqual(phase2.proposal_batch.questions, ())
        phase3 = prepare_experiment_plan(self.request, snapshot, phase2, "no-question")
        self.assertEqual(phase3.status, Phase3Status.BLOCKED)
        self.assertIsNone(phase3.plan)

    def test_dry_run_does_not_call_guarded_file_db_or_external_apis(self) -> None:
        _, _, phase3 = self.make_draft()
        self.assertEqual(check_experiment_safety(phase3.plan).status, Phase3Status.BLOCKED)
        for guard in self.io_guards:
            guard.assert_not_called()


if __name__ == "__main__":
    unittest.main()
