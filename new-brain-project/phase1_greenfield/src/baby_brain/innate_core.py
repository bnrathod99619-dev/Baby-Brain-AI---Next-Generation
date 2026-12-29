"""Immutable baseline action classification for the Phase 1 Safety Governor."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Tuple

from .contracts import ActionKind, ModuleId, utc_now


class RiskClass(str, Enum):
    LOW = "LOW"
    HIGH = "HIGH"
    PROHIBITED = "PROHIBITED"
    UNKNOWN = "UNKNOWN"


@dataclass(frozen=True)
class PolicyRule:
    action_kind: ActionKind
    risk_class: RiskClass
    allowed_without_approval: bool


@dataclass(frozen=True)
class PolicySnapshot:
    version: str
    rules: Tuple[PolicyRule, ...]
    created_at_utc: datetime


@dataclass(frozen=True)
class ActionClassification:
    action_kind: ActionKind
    risk_class: RiskClass
    allowed_without_approval: bool
    policy_version: str
    reason: str


_PHASE1_POLICY_VERSION = "phase1-baseline-v1"
_PHASE1_RULES = (
    PolicyRule(ActionKind.READ_ONLY_MEMORY, RiskClass.LOW, True),
    PolicyRule(ActionKind.LOCAL_COMPUTATION, RiskClass.LOW, True),
    PolicyRule(ActionKind.OBSERVATION_PERSIST, RiskClass.HIGH, False),
    PolicyRule(ActionKind.EXTERNAL_ACTION, RiskClass.PROHIBITED, False),
    PolicyRule(ActionKind.UNKNOWN, RiskClass.UNKNOWN, False),
)


class InnateCore:
    """Expose a fixed, read-only action policy; this module has no mutators."""

    module_id = ModuleId.INNATE_CORE.value

    def __init__(self) -> None:
        self._snapshot = PolicySnapshot(
            version=_PHASE1_POLICY_VERSION,
            rules=_PHASE1_RULES,
            created_at_utc=utc_now(),
        )

    def read_policy(self) -> PolicySnapshot:
        return self._snapshot

    def classify(self, action_kind: ActionKind) -> ActionClassification:
        for rule in self._snapshot.rules:
            if rule.action_kind == action_kind:
                return ActionClassification(
                    action_kind=action_kind,
                    risk_class=rule.risk_class,
                    allowed_without_approval=rule.allowed_without_approval,
                    policy_version=self._snapshot.version,
                    reason="Classification is from the immutable Phase 1 baseline.",
                )
        return ActionClassification(
            action_kind=ActionKind.UNKNOWN,
            risk_class=RiskClass.UNKNOWN,
            allowed_without_approval=False,
            policy_version=self._snapshot.version,
            reason="Unknown action kind; fail closed.",
        )
