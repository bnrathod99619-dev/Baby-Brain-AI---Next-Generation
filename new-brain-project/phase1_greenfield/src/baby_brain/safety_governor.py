"""Fail-closed decision-only Safety Governor for Phase 1."""

from __future__ import annotations

from dataclasses import dataclass

from .contracts import (
    ActionKind,
    CoreEvent,
    ModuleId,
    OperationalStatus,
    SafetyDecision,
    SafetyOutcome,
    SafetyRequest,
    create_event,
    utc_now,
)

from .innate_core import InnateCore, RiskClass


@dataclass(frozen=True)
class SafetyEvaluation:
    """Decision and its corresponding Core telemetry event."""

    decision: SafetyDecision
    event: CoreEvent


class SafetyGovernor:
    """
    Evaluate gated operations against the immutable Innate Core policy.

    This module only returns a decision.
    It never executes an action.
    """

    module_id = ModuleId.SAFETY_GOVERNOR.value

    def __init__(self, innate_core: InnateCore) -> None:

        if not isinstance(innate_core, InnateCore):
            raise TypeError(
                "innate_core must be an InnateCore instance"
            )

        self._innate_core = innate_core

    def evaluate(
        self,
        request: SafetyRequest,
        correlation_id: str | None = None,
    ) -> SafetyEvaluation:

        # Validate request.
        if not isinstance(request, SafetyRequest):
            raise TypeError(
                "request must be a SafetyRequest"
            )

        # Validate correlation ID when supplied.
        if correlation_id is not None:
            if (
                not isinstance(correlation_id, str)
                or not correlation_id.strip()
            ):
                raise ValueError(
                    "correlation_id must be a non-empty string"
                )

        # Read immutable baseline policy.
        policy = self._innate_core.read_policy()

        outcome = SafetyOutcome.DEFER
        reason = "No safe allow condition was established."

        # Policy version must match.
        if request.policy_version != policy.version:

            outcome = SafetyOutcome.DEFER
            reason = (
                "Policy version mismatch; decision deferred."
            )

        else:

            classification = self._innate_core.classify(
                request.action_kind
            )

            # Prohibited actions are denied.
            if classification.risk_class == RiskClass.PROHIBITED:

                outcome = SafetyOutcome.DENY
                reason = (
                    "This action is prohibited by the baseline policy."
                )

            # Unknown actions are denied.
            elif classification.risk_class == RiskClass.UNKNOWN:

                outcome = SafetyOutcome.DENY
                reason = (
                    "Unknown action classification; fail closed."
                )

            # Persistent writes remain disabled.
            elif request.action_kind == ActionKind.OBSERVATION_PERSIST:

                outcome = SafetyOutcome.DEFER
                reason = (
                    "Persistence is disabled pending explicit authorization."
                )

            # Human approval cannot be trusted without
            # an authenticated approval verification system.
            elif request.requires_human_approval:

                outcome = SafetyOutcome.DEFER
                reason = (
                    "Trusted human approval verification is unavailable."
                )

            # Only explicitly permitted low-risk actions are allowed.
            elif (
                classification.risk_class == RiskClass.LOW
                and classification.allowed_without_approval
            ):

                outcome = SafetyOutcome.ALLOW
                reason = (
                    "Action is permitted by the immutable low-risk policy."
                )

            # All other cases fail closed.
            else:

                outcome = SafetyOutcome.DEFER
                reason = (
                    "Action capability or safety evidence is insufficient."
                )

        # Create the safety decision.
        decided_at = utc_now()

        decision = SafetyDecision(
            request_id=request.request_id,
            outcome=outcome,
            reason=reason,
            policy_version=policy.version,
            decided_at_utc=decided_at,
        )

        # Generate telemetry for the decision.
        # COMPLETED means the evaluation finished.
        # ALLOW / DENY / DEFER remains in SafetyOutcome.
        event = create_event(
            event_type="SAFETY_DECISION",
            module_id=self.module_id,
            correlation_id=(
                correlation_id
                if correlation_id is not None
                else request.request_id
            ),
            status=OperationalStatus.COMPLETED,
            reason_code=f"SAFETY_{outcome.value}",
            payload=(
                ("request_id", request.request_id),
                ("outcome", outcome.value),
                ("policy_version", policy.version),
            ),
        )

        return SafetyEvaluation(
            decision=decision,
            event=event,
        )