import unittest

from baby_brain.contracts import (
    ActionKind,
    OperationalStatus,
    SafetyOutcome,
    SafetyRequest,
    utc_now,
)
from baby_brain.innate_core import InnateCore
from baby_brain.safety_governor import SafetyGovernor


class SafetyGovernorDecisionTests(unittest.TestCase):

    def setUp(self) -> None:
        self.innate_core = InnateCore()
        self.governor = SafetyGovernor(self.innate_core)
        self.policy_version = self.innate_core.read_policy().version

    def make_request(
        self,
        action_kind: ActionKind,
        requires_human_approval: bool = False,
        policy_version: str | None = None,
    ) -> SafetyRequest:

        return SafetyRequest(
            request_id="test-request-001",
            action_kind=action_kind,
            target="local",
            policy_version=(
                policy_version
                if policy_version is not None
                else self.policy_version
            ),
            risk_evidence=None,
            requires_human_approval=requires_human_approval,
            requested_at_utc=utc_now(),
        )

    def test_low_risk_local_computation_is_allowed(self) -> None:
        request = self.make_request(ActionKind.LOCAL_COMPUTATION)

        result = self.governor.evaluate(request, "test-cycle-001")

        self.assertEqual(result.decision.outcome, SafetyOutcome.ALLOW)
        self.assertEqual(result.event.status, OperationalStatus.COMPLETED)
        self.assertEqual(result.event.event_type, "SAFETY_DECISION")

    def test_external_action_is_denied(self) -> None:
        request = self.make_request(ActionKind.EXTERNAL_ACTION)

        result = self.governor.evaluate(request, "test-cycle-002")

        self.assertEqual(result.decision.outcome, SafetyOutcome.DENY)

    def test_unknown_action_is_denied(self) -> None:
        request = self.make_request(ActionKind.UNKNOWN)

        result = self.governor.evaluate(request, "test-cycle-003")

        self.assertEqual(result.decision.outcome, SafetyOutcome.DENY)

    def test_observation_persistence_is_deferred(self) -> None:
        request = self.make_request(ActionKind.OBSERVATION_PERSIST)

        result = self.governor.evaluate(request, "test-cycle-004")

        self.assertEqual(result.decision.outcome, SafetyOutcome.DEFER)

    def test_human_approval_requirement_is_deferred(self) -> None:
        request = self.make_request(
            ActionKind.LOCAL_COMPUTATION,
            requires_human_approval=True,
        )

        result = self.governor.evaluate(request, "test-cycle-005")

        self.assertEqual(result.decision.outcome, SafetyOutcome.DEFER)

    def test_policy_version_mismatch_is_deferred(self) -> None:
        request = self.make_request(
            ActionKind.LOCAL_COMPUTATION,
            policy_version="wrong-policy-version",
        )

        result = self.governor.evaluate(request, "test-cycle-006")

        self.assertEqual(result.decision.outcome, SafetyOutcome.DEFER)

    def test_event_uses_supplied_correlation_id(self) -> None:
        request = self.make_request(ActionKind.LOCAL_COMPUTATION)

        result = self.governor.evaluate(request, "my-test-correlation")

        self.assertEqual(
            result.event.correlation_id,
            "my-test-correlation",
        )


if __name__ == "__main__":
    unittest.main()