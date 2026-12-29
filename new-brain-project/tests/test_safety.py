from datetime import datetime, timezone
import unittest

from baby_brain.contracts import ActionKind, ActionRequest, RiskLevel
from baby_brain.safety import SafetyGovernor, SafetyOutcome


def request(
    kind: ActionKind,
    risk: RiskLevel = RiskLevel.LOW,
    requires_human_approval: bool = False,
) -> ActionRequest:
    return ActionRequest(
        action_id="action-1",
        kind=kind,
        target="local-test-target",
        risk=risk,
        requested_at=datetime.now(timezone.utc),
        description="test request",
        requires_human_approval=requires_human_approval,
    )


class SafetyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.governor = SafetyGovernor()

    def test_allows_only_low_risk_local_allowlist_actions(self) -> None:
        decision = self.governor.evaluate(request(ActionKind.COMPUTE))
        self.assertIs(decision.outcome, SafetyOutcome.ALLOW)

    def test_unknown_risk_is_deferred(self) -> None:
        decision = self.governor.evaluate(
            request(ActionKind.COMPUTE, risk=RiskLevel.UNKNOWN)
        )
        self.assertIs(decision.outcome, SafetyOutcome.DEFER)
        self.assertEqual(decision.reason_code, "risk_unassessed")

    def test_physical_action_cannot_bypass_unimplemented_approval_workflow(self) -> None:
        decision = self.governor.evaluate(request(ActionKind.PHYSICAL))
        self.assertIs(decision.outcome, SafetyOutcome.DEFER)
        self.assertEqual(decision.reason_code, "approval_workflow_not_implemented")

    def test_database_mutation_is_not_autonomously_permitted(self) -> None:
        decision = self.governor.evaluate(request(ActionKind.WRITE_DATABASE))
        self.assertIs(decision.outcome, SafetyOutcome.DEFER)

    def test_sandbox_is_not_claimed_safe_before_isolation_exists(self) -> None:
        decision = self.governor.evaluate(request(ActionKind.RUN_SANDBOX))
        self.assertIs(decision.outcome, SafetyOutcome.DEFER)
        self.assertEqual(decision.reason_code, "sandbox_not_implemented")

    def test_unknown_action_is_denied(self) -> None:
        decision = self.governor.evaluate(request(ActionKind.UNKNOWN))
        self.assertIs(decision.outcome, SafetyOutcome.DENY)


if __name__ == "__main__":
    unittest.main()
