"""Text-only Phase 1 perception boundary."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Optional, Tuple

from .contracts import (
    CoreEvent,
    InputEnvelope,
    ModuleId,
    Observation,
    OperationError,
    OperationalStatus,
    create_event,
    new_id,
    utc_now,
)

MAX_INPUT_CHARACTERS = 10_000

_UNCERTAINTY_WORDS = re.compile(r"કેમ|શું|શા\s+માટે|અજાણ્યું|મને\s+ખબર\s+નથી")


def _is_word_character(character: str) -> bool:
    return (
        character.isalnum()
        or character == "_"
        or unicodedata.category(character).startswith("M")
        or character in "\u200c\u200d"
    )


def _has_uncertainty_signal(text: str) -> bool:
    if "?" in text:
        return True
    for match in _UNCERTAINTY_WORDS.finditer(text):
        start, end = match.span()
        if (
            (start == 0 or not _is_word_character(text[start - 1]))
            and (end == len(text) or not _is_word_character(text[end]))
        ):
            return True
    return False


@dataclass(frozen=True)
class PerceptionResult:
    observation: Optional[Observation]
    error: Optional[OperationError]
    events: Tuple[CoreEvent, ...]

    def __post_init__(self) -> None:
        if (self.observation is None) == (self.error is None):
            raise ValueError("exactly one of observation or error is required")


class Perception:
    """Normalize human-submitted text without inferring truth."""

    module_id = ModuleId.PERCEPTION.value

    def process(
        self, envelope: InputEnvelope, correlation_id: Optional[str] = None
    ) -> PerceptionResult:
        correlation = correlation_id or new_id()
        if not isinstance(envelope, InputEnvelope):
            error = OperationError(
                code="INVALID_INPUT_ENVELOPE",
                module_id=self.module_id,
                message="Input must be an InputEnvelope.",
                correlation_id=correlation,
                retryable=False,
            )
            return PerceptionResult(
                observation=None,
                error=error,
                events=(
                    create_event(
                        "PERCEPTION_REJECTED",
                        self.module_id,
                        correlation,
                        OperationalStatus.FAILED,
                        error.code,
                    ),
                ),
            )

        if len(envelope.text) > MAX_INPUT_CHARACTERS:
            error = OperationError(
                code="INPUT_TOO_LARGE",
                module_id=self.module_id,
                message=(
                    "Text input exceeds the maximum of {} characters.".format(
                        MAX_INPUT_CHARACTERS
                    )
                ),
                correlation_id=correlation,
                retryable=False,
            )
            event = create_event(
                "PERCEPTION_REJECTED",
                self.module_id,
                correlation,
                OperationalStatus.FAILED,
                error.code,
            )
            return PerceptionResult(None, error, (event,))

        if not envelope.text.strip():
            error = OperationError(
                code="EMPTY_TEXT_INPUT",
                module_id=self.module_id,
                message="Text input is empty or contains only whitespace.",
                correlation_id=correlation,
                retryable=False,
            )
            event = create_event(
                "PERCEPTION_REJECTED",
                self.module_id,
                correlation,
                OperationalStatus.FAILED,
                error.code,
            )
            return PerceptionResult(None, error, (event,))

        normalized = unicodedata.normalize("NFC", envelope.text)
        observation = Observation(
            observation_id=new_id(),
            input_id=envelope.input_id,
            original_text=envelope.text,
            normalized_text=normalized,
            modality="TEXT",
            quality_status="ACCEPTED",
            uncertainty=envelope.text if _has_uncertainty_signal(normalized) else None,
            source=envelope.source,
            context_ref=envelope.context_ref or envelope.source.context_ref,
            created_at_utc=utc_now(),
        )
        event = create_event(
            "PERCEPTION_COMPLETED",
            self.module_id,
            correlation,
            OperationalStatus.COMPLETED,
            payload=(
                ("observation_id", observation.observation_id),
                ("modality", "TEXT"),
            ),
        )
        return PerceptionResult(observation, None, (event,))
