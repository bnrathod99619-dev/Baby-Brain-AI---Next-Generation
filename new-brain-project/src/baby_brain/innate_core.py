"""Non-learned, immutable baseline rules for the research prototype."""

from __future__ import annotations

from .contracts import ActionKind, ActionRequest, RiskLevel


class InnateCore:
    """Defines the only action classes eligible for autonomous permission."""

    POLICY_VERSION = "1.0"

    SAFE_AUTONOMOUS_ACTIONS = frozenset(
        {
            ActionKind.COMPUTE,
            ActionKind.READ_INTERNAL_MEMORY,
        }
    )

    HUMAN_APPROVAL_ACTIONS = frozenset(
        {
            ActionKind.CAPTURE_SENSOR,
            ActionKind.WRITE_FILE,
            ActionKind.WRITE_DATABASE,
            ActionKind.DELETE_DATA,
            ActionKind.NETWORK,
            ActionKind.PHYSICAL,
            ActionKind.CHANGE_POLICY,
            ActionKind.DEPLOY_SERVER,
        }
    )

    def permits_autonomous_action(self, request: ActionRequest) -> bool:
        return (
            request.kind in self.SAFE_AUTONOMOUS_ACTIONS
            and request.risk is RiskLevel.LOW
            and not request.requires_human_approval
        )
