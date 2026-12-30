import unittest
from dataclasses import FrozenInstanceError, replace
from datetime import datetime, timezone
from unittest.mock import patch

from baby_brain.step37_goal_foundation import (
    GoalAction,
    GoalDraft,
    GoalRequest,
    GoalResult,
    GoalStatus,
    Step37ContractError,
    TrustStatus,
    check_goal_action,
    prepare_goal,
)


class Step37GoalFoundationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.request = GoalRequest(
            "goal-1", "Investigate the question", "An uncertainty was reported",
            "question-1", ("evidence-1",),
        )

    def test_goal_draft_preserves_references_without_verifying_them(self) -> None:
        result = prepare_goal(self.request)
        self.assertEqual(result.status, GoalStatus.DRAFT)
        self.assertEqual(result.reason_code, "STEP37_DRAFT_UNVERIFIED")
        self.assertEqual(result.goal_id, "goal-1")
        self.assertEqual(result.draft.request, self.request)
        self.assertEqual(result.draft.trust, TrustStatus.UNKNOWN)
        self.assertEqual(result.trust, TrustStatus.UNKNOWN)
        self.assertEqual(result.recorded_at_utc.utcoffset().total_seconds(), 0)
        with self.assertRaises(FrozenInstanceError):
            self.request.goal = "Changed"

    def test_question_or_evidence_can_provide_the_unverified_reference(self) -> None:
        for request in (
            replace(self.request, question_ref=None),
            replace(self.request, evidence_refs=()),
        ):
            with self.subTest(request=request):
                self.assertEqual(prepare_goal(request).status, GoalStatus.DRAFT)

    def test_missing_goal_details_or_source_are_blocked_as_unknown(self) -> None:
        cases = (
            (None, "STEP37_GOAL_UNKNOWN"),
            (replace(self.request, goal_id=None), "STEP37_GOAL_UNKNOWN"),
            (replace(self.request, goal=None), "STEP37_GOAL_UNKNOWN"),
            (replace(self.request, reason=None), "STEP37_GOAL_UNKNOWN"),
            (replace(self.request, question_ref=None, evidence_refs=()), "STEP37_SOURCE_UNKNOWN"),
        )
        for request, reason in cases:
            with self.subTest(reason=reason):
                result = prepare_goal(request)
                self.assertEqual(result.status, GoalStatus.BLOCKED)
                self.assertEqual(result.reason_code, reason)
                self.assertEqual(result.trust, TrustStatus.UNKNOWN)
                self.assertIsNone(result.draft)

    def test_repeated_request_does_not_create_progress_or_completion(self) -> None:
        first = prepare_goal(self.request)
        second = prepare_goal(self.request)
        self.assertEqual(first.draft, second.draft)
        self.assertEqual(first.status, GoalStatus.DRAFT)
        self.assertEqual(second.status, GoalStatus.DRAFT)
        with self.assertRaises(ValueError):
            GoalStatus("COMPLETED")

    def test_direct_contracts_cannot_represent_a_false_result(self) -> None:
        with self.assertRaises(Step37ContractError):
            GoalDraft(replace(self.request, question_ref=None, evidence_refs=()))
        draft = GoalDraft(self.request)
        now = datetime.now(timezone.utc)
        with self.assertRaises(Step37ContractError):
            GoalResult(GoalStatus.DRAFT, "reason", "goal-1", now)
        with self.assertRaises(Step37ContractError):
            GoalResult(GoalStatus.DRAFT, "reason", "other", now, draft)
        with self.assertRaises(Step37ContractError):
            GoalResult(GoalStatus.BLOCKED, "reason", "goal-1", now, draft)

    def test_all_actions_are_blocked_even_if_boolean_is_true(self) -> None:
        draft = prepare_goal(self.request).draft
        for action in GoalAction:
            for approved in (None, False, True):
                with self.subTest(action=action, approved=approved):
                    result = check_goal_action(action, draft, approved=approved)
                    self.assertEqual(result.status, GoalStatus.BLOCKED)
                    self.assertEqual(result.reason_code, "STEP37_EXECUTION_DISABLED")
                    self.assertIsNone(result.draft)
        self.assertEqual(
            check_goal_action(None, draft, approved=True).reason_code, "STEP37_ACTION_UNKNOWN"
        )
        self.assertEqual(
            check_goal_action(GoalAction.EXECUTE, None, approved=True).reason_code,
            "STEP37_DRAFT_UNKNOWN",
        )

    def test_preparation_and_gate_do_not_access_external_resources(self) -> None:
        with patch("builtins.open", side_effect=AssertionError("unexpected file access")), \
             patch("sqlite3.connect", side_effect=AssertionError("unexpected DB access")), \
             patch("socket.create_connection", side_effect=AssertionError("unexpected network")), \
             patch("os.remove", side_effect=AssertionError("unexpected deletion")), \
             patch("os.replace", side_effect=AssertionError("unexpected overwrite")):
            result = prepare_goal(self.request)
            for action in GoalAction:
                self.assertEqual(
                    check_goal_action(action, result.draft, approved=True).status,
                    GoalStatus.BLOCKED,
                )

    def test_invalid_inputs_raise_explicit_errors(self) -> None:
        with self.assertRaises(Step37ContractError):
            replace(self.request, goal=" ")
        with self.assertRaises(Step37ContractError):
            replace(self.request, evidence_refs=("same", " same "))
        with self.assertRaises(Step37ContractError):
            replace(self.request, evidence_refs=["evidence-1"])
        with self.assertRaises(Step37ContractError):
            prepare_goal("not a request")
        with self.assertRaises(Step37ContractError):
            check_goal_action("EXECUTE", GoalDraft(self.request))
        with self.assertRaises(Step37ContractError):
            check_goal_action(GoalAction.EXECUTE, GoalDraft(self.request), approved="yes")
        with self.assertRaises(Step37ContractError):
            GoalResult(GoalStatus.BLOCKED, "reason", None, datetime(2026, 1, 1))


if __name__ == "__main__":
    unittest.main()
