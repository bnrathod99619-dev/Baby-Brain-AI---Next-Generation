import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone

from baby_brain.phase4_foundation import (
    ContradictionStatus,
    DecisionStatus,
    EvidenceRecord,
    EvidenceStance,
    EvidenceStatus,
    KnowledgeRevisionProposal,
    KnowledgeVersion,
    Phase4ContractError,
    ProposalStatus,
    check_knowledge_change,
    review_evidence,
)


class Phase4FoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.version = KnowledgeVersion("claim-1", "context-1", 1, "Original statement")
        self.evidence = EvidenceRecord(
            evidence_id="evidence-1",
            claim_id="claim-1",
            context_id="context-1",
            claim_version=1,
            original_source="source-1",
            acquisition_method="measurement",
            acquired_at_utc=datetime.now(timezone.utc),
            stance=EvidenceStance.SUPPORTS,
        )

    def test_missing_evidence_and_metadata_are_unknown(self) -> None:
        review = review_evidence(self.version, ())
        self.assertEqual(review.status, EvidenceStatus.UNKNOWN)
        self.assertEqual(review.contradiction, ContradictionStatus.UNKNOWN)
        for name in (
            "claim_id", "context_id", "claim_version", "original_source",
            "acquisition_method", "acquired_at_utc",
        ):
            with self.subTest(field=name):
                review = review_evidence(
                    self.version, (replace(self.evidence, **{name: None}),)
                )
                self.assertEqual(review.status, EvidenceStatus.UNKNOWN)
                self.assertEqual(review.contradiction, ContradictionStatus.UNKNOWN)
        unknown = replace(self.evidence, stance=EvidenceStance.UNKNOWN)
        self.assertEqual(
            review_evidence(self.version, (unknown,)).status, EvidenceStatus.UNKNOWN
        )

    def test_distinct_source_names_do_not_verify_independence_or_truth(self) -> None:
        second = replace(self.evidence, evidence_id="evidence-2", original_source="source-2")
        review = review_evidence(self.version, (self.evidence, second))
        self.assertEqual(review.status, EvidenceStatus.INCONCLUSIVE)
        self.assertEqual(review.reason_code, "PHASE4_EVIDENCE_TRUST_UNVERIFIED")
        self.assertEqual(review.contradiction, ContradictionStatus.UNKNOWN)
        self.assertEqual(review.recorded_at_utc.utcoffset().total_seconds(), 0)

    def test_wrong_claim_context_or_version_is_not_linked(self) -> None:
        for name, value in (("claim_id", "other"), ("context_id", "other"), ("claim_version", 2)):
            with self.subTest(field=name):
                item = replace(self.evidence, **{name: value})
                review = review_evidence(self.version, (item,))
                self.assertEqual(review.status, EvidenceStatus.UNKNOWN)
                self.assertEqual(review.reason_code, "PHASE4_EVIDENCE_CONTEXT_MISMATCH")
                with self.assertRaises(Phase4ContractError):
                    KnowledgeRevisionProposal(self.version, "New", "Reason", (item,))

    def test_opposing_evidence_is_reported_not_declared_proven(self) -> None:
        opposing = replace(
            self.evidence, evidence_id="opposing", stance=EvidenceStance.OPPOSES
        )
        review = review_evidence(self.version, (self.evidence, opposing))
        self.assertEqual(review.status, EvidenceStatus.INCONCLUSIVE)
        self.assertEqual(review.contradiction, ContradictionStatus.OPPOSING_EVIDENCE_REPORTED)
        self.assertEqual(review.opposing_evidence_ids, ("opposing",))

        missing_source = replace(opposing, original_source=None)
        review = review_evidence(self.version, (missing_source,))
        self.assertEqual(review.status, EvidenceStatus.UNKNOWN)
        self.assertEqual(review.opposing_evidence_ids, ("opposing",))

    def test_unmatched_opposition_is_not_assigned_to_the_claim(self) -> None:
        opposing = replace(
            self.evidence, claim_id="another-claim", stance=EvidenceStance.OPPOSES
        )
        review = review_evidence(self.version, (opposing,))
        self.assertEqual(review.status, EvidenceStatus.UNKNOWN)
        self.assertEqual(review.contradiction, ContradictionStatus.UNKNOWN)
        self.assertEqual(review.opposing_evidence_ids, ())

    def test_revision_is_a_draft_and_original_stays_unchanged(self) -> None:
        proposal = KnowledgeRevisionProposal(
            self.version, "Proposed statement", "Correction for review", (self.evidence,)
        )
        self.assertEqual(proposal.status, ProposalStatus.DRAFT)
        self.assertEqual(proposal.proposed_version, 2)
        self.assertEqual(proposal.previous, self.version)
        self.assertEqual(self.version.statement, "Original statement")
        self.assertEqual(proposal.review().status, EvidenceStatus.INCONCLUSIVE)
        with self.assertRaises(FrozenInstanceError):
            self.version.statement = "Overwritten"

    def test_proposal_rejects_missing_link_and_can_record_unknown_evidence(self) -> None:
        incomplete = replace(self.evidence, claim_version=None)
        with self.assertRaises(Phase4ContractError):
            KnowledgeRevisionProposal(self.version, "New", "Reason", (incomplete,))
        proposal = KnowledgeRevisionProposal(self.version, "New", "Reason", ())
        self.assertEqual(proposal.review().status, EvidenceStatus.UNKNOWN)

    def test_changes_are_blocked_even_for_boolean_approval(self) -> None:
        proposal = KnowledgeRevisionProposal(self.version, "New", "Reason", (self.evidence,))
        for approved in (None, False, True):
            with self.subTest(approved=approved):
                decision = check_knowledge_change(proposal, approved=approved)
                self.assertEqual(decision.status, DecisionStatus.BLOCKED)
                self.assertEqual(decision.reason_code, "PHASE4_PERSISTENCE_DISABLED")
        missing = check_knowledge_change(None, approved=True)
        self.assertEqual(missing.status, DecisionStatus.BLOCKED)
        self.assertEqual(missing.reason_code, "PHASE4_PROPOSAL_UNKNOWN")
        with self.assertRaises(Phase4ContractError):
            check_knowledge_change(proposal, approved="yes")

    def test_invalid_contracts_raise_explicit_errors(self) -> None:
        with self.assertRaises(Phase4ContractError):
            replace(self.version, version=True)
        with self.assertRaises(Phase4ContractError):
            replace(self.evidence, acquired_at_utc=datetime(2026, 1, 1))
        with self.assertRaises(Phase4ContractError):
            replace(self.evidence, stance="SUPPORTS")
        with self.assertRaises(Phase4ContractError):
            review_evidence(self.version, (self.evidence, self.evidence))
        with self.assertRaises(Phase4ContractError):
            KnowledgeRevisionProposal(self.version, " ", "Reason", ())


if __name__ == "__main__":
    unittest.main()
