import unittest
from dataclasses import FrozenInstanceError, replace
from unittest.mock import patch

from baby_brain.step38_attention_foundation import (
    AttentionReference,
    BudgetReference,
    DecisionStatus,
    QueueReference,
    SafetyClaim,
    Step38ContractError,
    UnknownStatus,
    check_action,
    check_queue,
    review_attention,
)


class Step38AttentionFoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.attention = AttentionReference("cycle-1", "observation-1", 1)
        self.budget = BudgetReference("resource-1", 5, 2)
        self.previous = QueueReference("queue-1", ("old-1", "old-2"))
        self.proposed = QueueReference("queue-1", ("old-1", "old-2", "new-1"))

    def test_reported_priority_never_establishes_truth_or_approved_priority(self) -> None:
        for priority in (None, 0, 1000000):
            with self.subTest(priority=priority):
                review = review_attention(replace(self.attention, reported_priority=priority))
                self.assertEqual(review.priority, UnknownStatus.UNKNOWN)
                self.assertEqual(review.truth, UnknownStatus.UNKNOWN)
                self.assertEqual(review.reason_code, "STEP38_PRIORITY_POLICY_UNAPPROVED")
                self.assertEqual(review.recorded_at_utc.utcoffset().total_seconds(), 0)
        self.assertEqual(review_attention(None).reason_code, "STEP38_ATTENTION_UNKNOWN")
        self.assertEqual(
            review_attention(replace(self.attention, observation_ref=None)).reason_code,
            "STEP38_ATTENTION_UNKNOWN",
        )

    def test_priority_and_boolean_cannot_override_safety(self) -> None:
        for priority in (None, 0, 1000000):
            reference = replace(self.attention, reported_priority=priority)
            for safety in (None, SafetyClaim.UNKNOWN, SafetyClaim.DENIED, SafetyClaim.CLAIMED_SAFE):
                for approved in (None, False, True):
                    with self.subTest(priority=priority, safety=safety, approved=approved):
                        decision = check_action(reference, safety, approved=approved)
                        self.assertEqual(decision.status, DecisionStatus.BLOCKED)
        self.assertEqual(
            check_action(self.attention, SafetyClaim.DENIED, approved=True).reason_code,
            "STEP38_SAFETY_DENIED",
        )
        self.assertEqual(
            check_action(self.attention, SafetyClaim.CLAIMED_SAFE, approved=True).reason_code,
            "STEP38_SAFETY_UNVERIFIED",
        )

    def test_missing_and_exhausted_budget_block_admission(self) -> None:
        cases = (
            (None, "STEP38_BUDGET_UNKNOWN"),
            (replace(self.budget, resource_id=None), "STEP38_BUDGET_UNKNOWN"),
            (replace(self.budget, limit=None), "STEP38_BUDGET_UNKNOWN"),
            (replace(self.budget, used=None), "STEP38_BUDGET_UNKNOWN"),
            (replace(self.budget, used=5), "STEP38_BUDGET_EXHAUSTED"),
            (replace(self.budget, used=6), "STEP38_BUDGET_EXHAUSTED"),
        )
        for budget, reason in cases:
            with self.subTest(reason=reason):
                decision = check_queue(budget, self.previous, self.proposed)
                self.assertEqual(decision.status, DecisionStatus.BLOCKED)
                self.assertEqual(decision.reason_code, reason)

    def test_available_caller_budget_does_not_authorize_admission_or_fairness(self) -> None:
        decision = check_queue(self.budget, self.previous, self.proposed)
        self.assertEqual(decision.status, DecisionStatus.BLOCKED)
        self.assertEqual(decision.reason_code, "STEP38_QUEUE_AND_BUDGET_UNVERIFIED")
        self.assertEqual(decision.fairness, UnknownStatus.UNKNOWN)
        self.assertEqual(decision.missing_item_ids, ())

    def test_missing_queue_history_or_mismatched_identity_is_blocked(self) -> None:
        cases = (
            (None, self.proposed, "STEP38_QUEUE_UNKNOWN"),
            (self.previous, None, "STEP38_QUEUE_UNKNOWN"),
            (replace(self.previous, item_ids=None), self.proposed, "STEP38_QUEUE_UNKNOWN"),
            (self.previous, replace(self.proposed, queue_id=None), "STEP38_QUEUE_UNKNOWN"),
            (self.previous, replace(self.proposed, queue_id="other"), "STEP38_QUEUE_MISMATCH"),
        )
        for previous, proposed, reason in cases:
            with self.subTest(reason=reason):
                decision = check_queue(self.budget, previous, proposed)
                self.assertEqual(decision.status, DecisionStatus.BLOCKED)
                self.assertEqual(decision.reason_code, reason)
                self.assertEqual(decision.fairness, UnknownStatus.UNKNOWN)

    def test_missing_old_items_are_reported_without_mutating_inputs(self) -> None:
        proposed = QueueReference("queue-1", ("new-1",))
        decision = check_queue(None, self.previous, proposed)
        self.assertEqual(decision.status, DecisionStatus.BLOCKED)
        self.assertEqual(decision.reason_code, "STEP38_QUEUE_ITEMS_MISSING")
        self.assertEqual(decision.missing_item_ids, ("old-1", "old-2"))
        self.assertEqual(self.previous.item_ids, ("old-1", "old-2"))
        self.assertEqual(proposed.item_ids, ("new-1",))
        with self.assertRaises(FrozenInstanceError):
            self.previous.item_ids = ()

    def test_no_scheduler_external_access_or_storage_is_used(self) -> None:
        with patch("builtins.open", side_effect=AssertionError("unexpected file access")), \
             patch("sqlite3.connect", side_effect=AssertionError("unexpected DB access")), \
             patch("socket.create_connection", side_effect=AssertionError("unexpected network")), \
             patch("os.remove", side_effect=AssertionError("unexpected deletion")), \
             patch("os.replace", side_effect=AssertionError("unexpected overwrite")):
            self.assertEqual(review_attention(self.attention).truth, UnknownStatus.UNKNOWN)
            self.assertEqual(check_queue(self.budget, self.previous, self.proposed).status, DecisionStatus.BLOCKED)
            self.assertEqual(check_action(self.attention, SafetyClaim.CLAIMED_SAFE, approved=True).status, DecisionStatus.BLOCKED)

    def test_invalid_inputs_raise_explicit_errors(self) -> None:
        with self.assertRaises(Step38ContractError):
            replace(self.attention, reported_priority=True)
        with self.assertRaises(Step38ContractError):
            replace(self.budget, limit=-1)
        with self.assertRaises(Step38ContractError):
            replace(self.budget, used=True)
        with self.assertRaises(Step38ContractError):
            QueueReference("queue-1", ("same", "same"))
        with self.assertRaises(Step38ContractError):
            QueueReference("queue-1", ["item"])
        with self.assertRaises(Step38ContractError):
            check_action(self.attention, "SAFE", approved=True)
        with self.assertRaises(Step38ContractError):
            check_action(self.attention, SafetyClaim.UNKNOWN, approved="yes")
        with self.assertRaises(Step38ContractError):
            check_queue(self.budget, "not a queue", self.proposed)


if __name__ == "__main__":
    unittest.main()
