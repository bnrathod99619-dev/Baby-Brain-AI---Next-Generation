"""Export a bounded, read-only sample of rule-based perception observations."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from baby_brain.contracts import InputEnvelope, SourceProvenance
from baby_brain.perception import MAX_INPUT_CHARACTERS, Perception


MAX_OUTPUT_CHARACTERS = 10_000
OUTPUT_PATH = (
    Path(__file__).resolve().parent
    / "ui"
    / "brain-ui"
    / "src"
    / "sample_output.json"
)
SAMPLE_TEXTS = (
    "This is a routine sample observation.",
    "Is this sample observation uncertain?",
    "આ નમૂનાની નોંધ કેમ અજાણી છે?",
)


def export_sample_output(output_path: Path = OUTPUT_PATH) -> None:
    source = SourceProvenance(
        source_id="verified-sample-source",
        producer="local-sample-export",
        acquisition_method="static-synthetic",
        acquired_at_utc=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )
    perception = Perception()
    observations = []

    for index, text in enumerate(SAMPLE_TEXTS, start=1):
        if len(text) > MAX_INPUT_CHARACTERS:
            raise ValueError("Sample input exceeds the perception character limit.")
        result = perception.process(
            InputEnvelope(
                input_id=f"sample-input-{index}",
                text=text,
                received_at_utc=source.acquired_at_utc,
                source=source,
            )
        )
        if result.error is not None or result.observation is None:
            raise RuntimeError(f"Sample observation {index} was rejected.")
        observation = result.observation
        observations.append(
            {
                "sample_id": f"sample-observation-{index}",
                "original_text": observation.original_text,
                "normalized_text": observation.normalized_text,
                "modality": observation.modality,
                "quality_status": observation.quality_status,
                "uncertainty_detected": observation.uncertainty is not None,
                "uncertainty": observation.uncertainty,
                "truth_status": "NOT_VERIFIED",
            }
        )

    payload = {
        "schema_version": 1,
        "label": "Verified Sample Data (Read-Only, Not Live)",
        "source": "perception.py",
        "read_only": True,
        "live": False,
        "uncertainty_is_truth": False,
        "observations": observations,
    }
    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if len(serialized) > MAX_OUTPUT_CHARACTERS:
        raise ValueError("Sample output exceeds the 10,000-character limit.")
    output_path.write_text(serialized, encoding="utf-8")


if __name__ == "__main__":
    export_sample_output()
