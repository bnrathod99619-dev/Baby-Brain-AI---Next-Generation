import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from unittest.mock import patch

from baby_brain.phase4_foundation import KnowledgeRevisionProposal, KnowledgeVersion
from baby_brain.phase5_foundation import (
    LevelAKnowledgeReference,
    Phase5ContractError,
    PlanDraft,
    PlanKind,
    PlanStatus,
    SnapshotReference,
    TrustStatus,
    check_execution,
    prepare_plan,
)


class Phase5FoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.knowledge = LevelAKnowledgeReference(
            "claim-1", "context-1", 1, ("evidence-1", "evidence-2")
        )
        self.snapshot = SnapshotReference(
            "snapshot-1", "claim-1", "context-1", 1,
            ("evidence-1", "evidence-2"), datetime.now(timezone.utc),
        )

    def prepare(self, kind=PlanKind.CONSOLIDATION):
        return prepare_plan(kind, self.knowledge, self.snapshot, "snapshot-1")

    def test_level_a_and_snapshot_labels_do_not_prove_trust(self) -> None:
        result = self.prepare()
        self.assertEqual(result.status, PlanStatus.DRAFT)
        self.assertEqual(result.reason_code, "PHASE5_REFERENCES_UNVERIFIED")
        self.assertEqual(result.plan.knowledge.trust, TrustStatus.UNKNOWN)
        self.assertEqual(result.plan.snapshot.integrity, TrustStatus.UNKNOWN)
        self.assertEqual(result.recorded_at_utc.utcoffset().total_seconds(), 0)

    def test_missing_knowledge_or_snapshot_is_blocked(self) -> None:
        cases = (
            (None, self.snapshot, "snapshot-1", "PHASE5_KNOWLEDGE_UNKNOWN"),
            (self.knowledge, None, "snapshot-1", "PHASE5_SNAPSHOT_UNKNOWN"),
            (self.knowledge, self.snapshot, None, "PHASE5_SNAPSHOT_UNKNOWN"),
        )
        for knowledge, snapshot, snapshot_id, reason in cases:
            with self.subTest(reason=reason):
                result = prepare_plan(PlanKind.CONSOLIDATION, knowledge, snapshot, snapshot_id)
                self.assertEqual(result.status, PlanStatus.BLOCKED)
                self.assertEqual(result.reason_code, reason)
                self.assertIsNone(result.plan)

    def test_incomplete_snapshot_is_blocked(self) -> None:
        for name in (
            "snapshot_id", "claim_id", "context_id", "version",
            "evidence_ids", "captured_at_utc",
        ):
            with self.subTest(field=name):
                snapshot = replace(self.snapshot, **{name: None})
                result = prepare_plan(
                    PlanKind.CONSOLIDATION, self.knowledge, snapshot, "snapshot-1"
                )
                self.assertEqual(result.status, PlanStatus.BLOCKED)
                self.assertEqual(result.reason_code, "PHASE5_SNAPSHOT_UNKNOWN")

    def test_mismatched_identity_version_or_evidence_is_blocked(self) -> None:
        cases = (
            ("snapshot_id", "other", "PHASE5_SNAPSHOT_ID_MISMATCH"),
            ("claim_id", "other", "PHASE5_KNOWLEDGE_MISMATCH"),
            ("context_id", "other", "PHASE5_KNOWLEDGE_MISMATCH"),
            ("version", 2, "PHASE5_KNOWLEDGE_MISMATCH"),
            ("evidence_ids", ("evidence-1",), "PHASE5_EVIDENCE_MISMATCH"),
        )
        for name, value, reason in cases:
            with self.subTest(field=name):
                snapshot = replace(self.snapshot, **{name: value})
                result = prepare_plan(
                    PlanKind.CONSOLIDATION, self.knowledge, snapshot, "snapshot-1"
                )
                self.assertEqual(result.status, PlanStatus.BLOCKED)
                self.assertEqual(result.reason_code, reason)
                with self.assertRaises(Phase5ContractError):
                    PlanDraft(PlanKind.CONSOLIDATION, self.knowledge, snapshot, "snapshot-1")

    def test_draft_retains_immutable_knowledge_and_evidence_links(self) -> None:
        result = self.prepare()
        self.assertEqual(result.plan.knowledge, self.knowledge)
        self.assertEqual(result.plan.snapshot, self.snapshot)
        self.assertEqual(result.plan.knowledge.evidence_ids, ("evidence-1", "evidence-2"))
        with self.assertRaises(FrozenInstanceError):
            self.knowledge.version = 2
        with self.assertRaises(FrozenInstanceError):
            self.snapshot.snapshot_id = "other"

    def test_phase4_draft_is_not_treated_as_level_a_knowledge(self) -> None:
        previous = KnowledgeVersion("claim-1", "context-1", 1, "Original")
        phase4_draft = KnowledgeRevisionProposal(previous, "Proposed", "Reason", ())
        with self.assertRaises(Phase5ContractError):
            prepare_plan(PlanKind.CONSOLIDATION, phase4_draft, self.snapshot, "snapshot-1")

    def test_consolidation_and_rollback_remain_blocked_even_if_approved(self) -> None:
        for kind in (PlanKind.CONSOLIDATION, PlanKind.ROLLBACK):
            for approved in (None, False, True):
                with self.subTest(kind=kind, approved=approved):
                    result = self.prepare(kind)
                    self.assertEqual(result.status, PlanStatus.DRAFT)
                    decision = check_execution(result.plan, approved=approved)
                    self.assertEqual(decision.status, PlanStatus.BLOCKED)
                    self.assertEqual(decision.reason_code, "PHASE5_EXECUTION_DISABLED")
                    self.assertIsNone(decision.plan)
        self.assertEqual(check_execution(None, approved=True).reason_code, "PHASE5_PLAN_UNKNOWN")
        with self.assertRaises(Phase5ContractError):
            check_execution(self.prepare().plan, approved="yes")

    def test_draft_and_gate_do_not_open_or_modify_storage(self) -> None:
        with patch("builtins.open", side_effect=AssertionError("unexpected file access")), \
             patch("sqlite3.connect", side_effect=AssertionError("unexpected DB access")), \
             patch("os.remove", side_effect=AssertionError("unexpected deletion")), \
             patch("os.replace", side_effect=AssertionError("unexpected overwrite")):
            for kind in (PlanKind.CONSOLIDATION, PlanKind.ROLLBACK):
                result = self.prepare(kind)
                self.assertEqual(check_execution(result.plan, approved=True).status, PlanStatus.BLOCKED)

    def test_invalid_contracts_raise_explicit_errors(self) -> None:
        with self.assertRaises(Phase5ContractError):
            replace(self.knowledge, version=True)
        with self.assertRaises(Phase5ContractError):
            replace(self.knowledge, evidence_ids=("same", "same"))
        with self.assertRaises(Phase5ContractError):
            replace(self.snapshot, captured_at_utc=datetime(2026, 1, 1))
        with self.assertRaises(Phase5ContractError):
            prepare_plan("ROLLBACK", self.knowledge, self.snapshot, "snapshot-1")


if __name__ == "__main__":
    unittest.main()
