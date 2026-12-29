import unittest

from baby_brain.contracts import ActionKind, SafetyRequest, utc_now
from baby_brain.innate_core import InnateCore
from baby_brain.safety_governor import SafetyGovernor


class SafetyInputValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.innate_core = InnateCore()
        self.governor = SafetyGovernor(self.innate_core)
        self.request = SafetyRequest(
            request_id="request-1",
            action_kind=ActionKind.LOCAL_COMPUTATION,
            target="local",
            policy_version=self.innate_core.read_policy().version,
            risk_evidence=None,
            requires_human_approval=False,
            requested_at_utc=utc_now(),
        )

    def test_rejects_non_safety_request(self) -> None:
        with self.assertRaises(TypeError):
            self.governor.evaluate(None)  # type: ignore[arg-type]

    def test_rejects_empty_correlation_id(self) -> None:
        with self.assertRaises(ValueError):
            self.governor.evaluate(self.request, correlation_id="")


if __name__ == "__main__":
    unittest.main()
