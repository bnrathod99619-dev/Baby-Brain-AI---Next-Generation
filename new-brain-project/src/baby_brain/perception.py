"""Side-effect-free text observation validation and normalization."""

from __future__ import annotations

from typing import Mapping
import unicodedata

from .contracts import Observation, ObservationQuality, Provenance, TextPerceptionResult


def process_text(
    text: str,
    *,
    observation_id: str,
    provenance: Provenance,
    confidence: float,
    context: Mapping[str, object] | None = None,
) -> TextPerceptionResult:
    """Preserve the original text and return its NFC-normalized representation."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not isinstance(provenance, Provenance):
        raise TypeError("provenance must be a Provenance")
    if provenance.body_id is not None:
        raise ValueError("body_id cannot be persisted by the current memory schema")
    if len(text) > 10_000:
        raise ValueError("text exceeds the 10000 character limit")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as error:
        raise ValueError("text must contain valid Unicode scalar values") from error
    if any(
        unicodedata.category(character) == "Cc" and character not in "\n\r\t"
        for character in text
    ):
        raise ValueError("text contains unsupported control characters")
    if not any(
        not character.isspace() and not unicodedata.category(character).startswith("C")
        for character in text
    ):
        raise ValueError("text must contain visible content")

    normalized = unicodedata.normalize("NFC", text)
    if len(normalized) > 10_000:
        raise ValueError("normalized text exceeds the 10000 character limit")
    observation = Observation(
        observation_id=observation_id,
        modality="text",
        content=text,
        provenance=provenance,
        confidence=confidence,
        context={} if context is None else context,
    )
    issues = ("surrounding_whitespace",) if text != text.strip() else ()
    return TextPerceptionResult(
        observation=observation,
        normalized_content=normalized,
        quality=ObservationQuality(
            character_count=len(text),
            normalization_changed=normalized != text,
            issues=issues,
        ),
    )
