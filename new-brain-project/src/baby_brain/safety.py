"""Fail-closed policy evaluation; this module does not execute actions."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum

from .contracts import ActionKind, ActionRequest, RiskLevel
from .innate_core import InnateCore


class SafetyOutcome(str, Enum):
    ALLOW = "allow"
    DENY = "deny"
    DEFER = "defer"


@dataclass(frozen=True, slots=True)
class SafetyDecision:
    action_id: str
    outcome: SafetyOutcome
    reason_code: str
    reason: str
    decided_at: datetime

    def __post_init__(self) -> None:
        if not self.action_id.strip():
            raise ValueError("action_id cannot be empty")
        if not self.reason_code.strip() or not self.reason.strip():
            raise ValueError("safety decision must include a reason")
        if self.decided_at.tzinfo is None or self.decided_at.utcoffset() is None:
            raise ValueError("decided_at must be timezone-aware")


class SafetyGovernor:
    """Evaluates requests and fails closed for unimplemented approval paths."""

    def __init__(self) -> None:
        self._innate_core = InnateCore()

    def evaluate(self, request: ActionRequest) -> SafetyDecision:
        if request.kind is ActionKind.UNKNOWN:
            return self._decision(
                request,
                SafetyOutcome.DENY,
                "unknown_action",
                "Unknown action kinds are denied.",
            )

        if request.risk is RiskLevel.UNKNOWN:
            return self._decision(
                request,
                SafetyOutcome.DEFER,
                "risk_unassessed",
                "Risk must be assessed before this request can proceed.",
            )

        if request.kind is ActionKind.RUN_SANDBOX:
            return self._decision(
                request,
                SafetyOutcome.DEFER,
                "sandbox_not_implemented",
                "An isolated and verified sandbox is not available yet.",
            )

        if self._innate_core.permits_autonomous_action(request):
            return self._decision(
                request,
                SafetyOutcome.ALLOW,
                "safe_local_operation",
                "This low-risk local operation is eligible for autonomous processing.",
            )

        if request.kind in InnateCore.HUMAN_APPROVAL_ACTIONS or request.requires_human_approval:
            return self._decision(
                request,
                SafetyOutcome.DEFER,
                "approval_workflow_not_implemented",
                "A trusted human-approval workflow is not implemented; no action was executed.",
            )

        return self._decision(
            request,
            SafetyOutcome.DENY,
            "not_autonomously_permitted",
            "This action is outside the immutable autonomous allowlist.",
        )

    @staticmethod
    def _decision(
        request: ActionRequest,
        outcome: SafetyOutcome,
        reason_code: str,
        reason: str,
    ) -> SafetyDecision:
        return SafetyDecision(
            action_id=request.action_id,
            outcome=outcome,
            reason_code=reason_code,
            reason=reason,
            decided_at=datetime.now(timezone.utc),
        )
