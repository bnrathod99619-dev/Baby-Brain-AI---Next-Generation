"""Bounded Phase 1 intake coordinator with persistence disabled."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from .attention import Attention
from .contracts import (
    AttentionAssessment,
    CoreEvent,
    InputEnvelope,
    ModuleId,
    Observation,
    OperationError,
    OperationalStatus,
    SafetyDecision,
    SafetyRequest,
    ActionKind,
    create_event,
    new_id,
    utc_now,
)
from .event_telemetry import InMemoryEventTelemetry
from .innate_core import InnateCore
from .memory_foundation import MemoryFoundation
from .perception import Perception
from .safety_governor import SafetyGovernor


@dataclass(frozen=True)
class CycleResult:
    cycle_id: str
    input_id: str
    status: OperationalStatus
    perception_status: OperationalStatus
    attention_status: OperationalStatus
    memory_status: OperationalStatus
    observation: Optional[Observation]
    attention: Optional[AttentionAssessment]
    events: Tuple[CoreEvent, ...]
    errors: Tuple[OperationError, ...]


class CycleAndTelemetryFailure(RuntimeError):
    """Preserve both a cycle failure and the failure to report it."""

    def __init__(
        self, operation_error: Exception, telemetry_error: Exception
    ) -> None:
        self.operation_error = operation_error
        self.telemetry_error = telemetry_error
        super().__init__(
            "Cycle failed with {}; failure telemetry failed with {}.".format(
                type(operation_error).__name__, type(telemetry_error).__name__
            )
        )


class BrainCoordinator:
    """Run one text intake cycle without writing to Memory or a database."""

    module_id = ModuleId.COORDINATOR.value

    def __init__(
        self,
        perception: Perception,
        attention: Attention,
        innate_core: InnateCore,
        safety_governor: SafetyGovernor,
        memory: MemoryFoundation,
        telemetry: InMemoryEventTelemetry,
    ) -> None:
        self._perception = perception
        self._attention = attention
        self._innate_core = innate_core
        self._safety_governor = safety_governor
        self._memory = memory
        self._telemetry = telemetry

    def run_cycle(self, envelope: InputEnvelope) -> CycleResult:
        cycle_id = new_id()
        input_id = envelope.input_id if isinstance(envelope, InputEnvelope) else "unknown"
        published: List[CoreEvent] = []
        errors: List[OperationError] = []
        start = create_event(
            "COORDINATOR_CYCLE_STARTED",
            self.module_id,
            cycle_id,
            OperationalStatus.ACTIVE,
        )
        try:
            published.append(self._telemetry.publish(start))
            return self._run_started_cycle(envelope, cycle_id, input_id, published, errors)
        except Exception as error:
            failed = create_event(
                "COORDINATOR_CYCLE_FAILED",
                self.module_id,
                cycle_id,
                OperationalStatus.FAILED,
                "UNEXPECTED_CYCLE_FAILURE",
            )
            try:
                self._telemetry.publish(failed)
            except Exception as telemetry_error:
                raise CycleAndTelemetryFailure(error, telemetry_error) from error
            raise

    def _run_started_cycle(
        self,
        envelope: InputEnvelope,
        cycle_id: str,
        input_id: str,
        published: List[CoreEvent],
        errors: List[OperationError],
    ) -> CycleResult:
        perception_result = self._perception.process(envelope, cycle_id)
        for event in perception_result.events:
            published.append(self._telemetry.publish(event))
        if perception_result.error is not None:
            errors.append(perception_result.error)
            failed = create_event(
                "COORDINATOR_CYCLE_FAILED",
                self.module_id,
                cycle_id,
                OperationalStatus.FAILED,
                perception_result.error.code,
            )
            published.append(self._telemetry.publish(failed))
            return CycleResult(
                cycle_id=cycle_id,
                input_id=input_id,
                status=OperationalStatus.FAILED,
                perception_status=OperationalStatus.FAILED,
                attention_status=OperationalStatus.UNKNOWN,
                memory_status=OperationalStatus.UNAVAILABLE,
                observation=None,
                attention=None,
                events=tuple(published),
                errors=tuple(errors),
            )

        observation = perception_result.observation
        if observation is None:
            raise RuntimeError("Perception returned neither observation nor error")

        assessment, attention_event = self._attention.assess(
            observation=observation,
            user_priority=envelope.user_priority,
            memory_snapshot=None,
            correlation_id=cycle_id,
        )
        published.append(self._telemetry.publish(attention_event))
        completed = create_event(
            "COORDINATOR_CYCLE_COMPLETED",
            self.module_id,
            cycle_id,
            OperationalStatus.COMPLETED,
            payload=(
                ("observation_id", observation.observation_id),
                ("attention_status", assessment.routing.value),
                ("memory_status", self._memory.status().operational_status.value),
            ),
        )
        published.append(self._telemetry.publish(completed))
        return CycleResult(
            cycle_id=cycle_id,
            input_id=input_id,
            status=OperationalStatus.COMPLETED,
            perception_status=OperationalStatus.COMPLETED,
            attention_status=OperationalStatus.UNKNOWN,
            memory_status=OperationalStatus.UNAVAILABLE,
            observation=observation,
            attention=assessment,
            events=tuple(published),
            errors=tuple(errors),
        )

    def evaluate_persistence_request(self, observation: Observation) -> SafetyDecision:
        """Return the Safety decision; never invokes a Memory write."""
        request = SafetyRequest(
            request_id=new_id(),
            action_kind=ActionKind.OBSERVATION_PERSIST,
            target=observation.observation_id,
            policy_version=self._innate_core.read_policy().version,
            risk_evidence="Phase 1 persistence policy is disabled.",
            requires_human_approval=True,
            approval_verified=None,
            requested_at_utc=utc_now(),
        )
        evaluation = self._safety_governor.evaluate(request)
        self._telemetry.publish(evaluation.event)
        return evaluation.decision
