"""Deterministic processing priority based on prior text observations."""

from __future__ import annotations

import json
import unicodedata
from typing import Mapping

from .contracts import (
    AttentionResult,
    NoveltyCategory,
    NoveltyResult,
    ObservationMatch,
    TextPerceptionResult,
)
from .memory_store import SQLiteMemoryStore, _json_text


def _unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_json_constant(value: str) -> object:
    raise ValueError(f"invalid JSON number: {value}")


def _stored_context(context_json: str, observation_id: str) -> Mapping[str, object]:
    try:
        context = json.loads(
            context_json,
            object_pairs_hook=_unique_object,
            parse_constant=_reject_json_constant,
        )
        if not isinstance(context, dict):
            raise ValueError("context must be a JSON object")
        _json_text(context).encode("utf-8", errors="strict")
        return context
    except (ValueError, TypeError, UnicodeEncodeError) as error:
        raise ValueError(
            f"invalid context for observation {observation_id}: {error}"
        ) from error


def assess_attention(
    perception: TextPerceptionResult, memory_store: SQLiteMemoryStore
) -> AttentionResult:
    """Assess exact novelty; priority is not a truth, risk, or importance score."""
    if not isinstance(perception, TextPerceptionResult):
        raise TypeError("perception must be a TextPerceptionResult")
    observation = perception.observation
    if observation.modality != "text":
        raise ValueError("attention requires a text observation")
    if perception.normalized_content != unicodedata.normalize("NFC", observation.content):
        raise ValueError("normalized content does not match the observation")

    snapshot = memory_store.read_text_observation_snapshot(
        observation.provenance.source_id
    )
    if (
        snapshot.input_source_kind is not None
        and snapshot.input_source_kind != observation.provenance.source_kind
    ):
        raise ValueError("source identity conflicts with the stored source kind")
    input_context = _json_text(observation.context)
    matches: list[ObservationMatch] = []
    for row in snapshot.observations:
        if row.source_kind is None:
            raise ValueError(f"missing source for observation {row.observation_id}")
        context = _stored_context(row.context_json, row.observation_id)
        if unicodedata.normalize("NFC", row.content) != perception.normalized_content:
            continue
        source_matches = row.source_id == observation.provenance.source_id
        context_matches = (
            _json_text(context) == input_context
            if context and observation.context
            else None
        )
        source_reason = "same_source" if source_matches else "different_source"
        context_reason = (
            "unknown_context" if context_matches is None
            else "same_context" if context_matches
            else "different_context"
        )
        matches.append(
            ObservationMatch(
                observation_id=row.observation_id,
                source_matches=source_matches,
                context_matches=context_matches,
                reason=f"{source_reason}_{context_reason}",
            )
        )

    if not snapshot.complete:
        category = NoveltyCategory.UNKNOWN
        reason = "incomplete_snapshot"
    elif not matches:
        category = NoveltyCategory.NEW_TO_STORE
        reason = "no_matching_text_in_snapshot"
    elif any(match.source_matches and match.context_matches is True for match in matches):
        category = NoveltyCategory.REPEATED
        reason = "matching_text_source_and_context"
    elif any(match.context_matches is None for match in matches):
        category = NoveltyCategory.UNKNOWN
        reason = "context_unavailable"
    else:
        category = NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE
        reason = "matching_text_with_different_source_or_context"

    priorities = {
        NoveltyCategory.NEW_TO_STORE: 3,
        NoveltyCategory.KNOWN_TEXT_NEW_CIRCUMSTANCE: 2,
        NoveltyCategory.REPEATED: 1,
        NoveltyCategory.UNKNOWN: None,
    }
    return AttentionResult(
        novelty=NoveltyResult(
            category=category,
            matches=tuple(matches),
            snapshot_complete=snapshot.complete,
            reason=reason,
        ),
        processing_priority=priorities[category],
    )
