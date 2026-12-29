"""Attention contract with no unapproved priority-scoring policy."""

from __future__ import annotations

from typing import Optional, Tuple

from .contracts import (
    AttentionAssessment,
    CoreEvent,
    MemorySnapshot,
    ModuleId,
    Observation,
    OperationalStatus,
    RoutingRecommendation,
    create_event,
    new_id,
    utc_now,
)


class Attention:
    """Return an explicit unknown route until its policy is approved."""

    module_id = ModuleId.ATTENTION.value

    def assess(
        self,
        observation: Observation,
        user_priority: Optional[int] = None,
        memory_snapshot: Optional[MemorySnapshot] = None,
        correlation_id: Optional[str] = None,
    ) -> Tuple[AttentionAssessment, CoreEvent]:
        if not isinstance(observation, Observation):
            raise TypeError("observation must be an Observation")
        if user_priority is not None and (
            not isinstance(user_priority, int) or isinstance(user_priority, bool)
        ):
            raise TypeError("user_priority must be an integer or None")
        if memory_snapshot is not None and not isinstance(
            memory_snapshot, MemorySnapshot
        ):
            raise TypeError("memory_snapshot must be a MemorySnapshot or None")
        if correlation_id is not None:
            if not isinstance(correlation_id, str):
                raise TypeError("correlation_id must be a string or None")
            if not correlation_id.strip():
                raise ValueError("correlation_id must be non-empty")
        correlation = correlation_id if correlation_id is not None else new_id()
        factors = (
            ("observation_quality_known", 1.0 if observation.quality_status else None),
            ("user_priority_provided", 1.0 if user_priority is not None else None),
            (
                "memory_snapshot_available",
                1.0 if memory_snapshot is not None else None,
            ),
        )
        assessment = AttentionAssessment(
            observation_id=observation.observation_id,
            factors=factors,
            routing=RoutingRecommendation.UNKNOWN,
            rationale=(
                "HUMAN DECISION REQUIRED: attention factors and routing policy "
                "are not approved; no priority score was computed."
            ),
            memory_snapshot_ref=(
                memory_snapshot.snapshot_id if memory_snapshot is not None else None
            ),
            assessed_at_utc=utc_now(),
        )
        event = create_event(
            "ATTENTION_POLICY_UNAVAILABLE",
            self.module_id,
            correlation,
            OperationalStatus.UNKNOWN,
            "ATTENTION_POLICY_UNCONFIGURED",
            (("observation_id", observation.observation_id),),
        )
        return assessment, event
