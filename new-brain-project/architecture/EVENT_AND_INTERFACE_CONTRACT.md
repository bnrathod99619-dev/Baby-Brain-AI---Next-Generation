# Event and Interface Contract

**Historical envelope [R02]:** નીચેની મૂળ field list જાળવેલી છે, પરંતુ completeness માટે તે **SUPERSEDED** છે. Proposed current telemetry contract માટે [Final Contracts and Events](../docs/FINAL_CONTRACTS_AND_EVENTS.md) જુઓ; કોઈ event, bridge કે server implemented/approved હોવાનો દાવો નહીં.

## 1. Event Envelope

દરેક internal event માટે normalized envelope:

```text
event_id
event_type
timestamp
correlation_id
source_module
target_module optional
body_id optional
payload
provenance
confidence optional
risk optional
schema_version
```

આનો હેતુ module isolation અને UI traceability છે. actual code implementation પછી schema formalize થશે.

Proposed telemetry માટે વધારાના `stream_id`, `epoch_id` અને scopeમાં committed contiguous `sequence`; snapshotમાં matching `checkpoint_sequence`. Read-only subscription snapshot પહેલાં register/buffer; checkpoint પછી confirmed watermark સુધી contiguous buffered/replayed events અને પછી live stream. Gap/out-of-order/conflicting duplicate/epoch change પર `STALE` અને નવા snapshotથી resync; replay/coverage ન મળે તો `STALE`/`UNKNOWN`. No event એટલે `IDLE` નહીં. Full handoff/filtered-stream details final contractમાં છે; replay/durability **OPEN — HUMAN DECISION REQUIRED**.

## 2. Core Event Families

- `SENSORY_OBSERVATION_RECEIVED`
- `ATTENTION_SET_UPDATED`
- `RISK_SIGNAL_UPDATED`
- `GAP_DETECTED`
- `QUESTION_CREATED`
- `HYPOTHESIS_CREATED`
- `EXPERIMENT_PROPOSED`
- `EXPERIMENT_COMPLETED`
- `EVIDENCE_ADDED`
- `VERIFICATION_COMPLETED`
- `KNOWLEDGE_PROPOSED`
- `KNOWLEDGE_PROMOTED`
- `KNOWLEDGE_DISPROVEN`
- `CONSOLIDATION_PROPOSED`
- `CORRECTION_PROPOSED`
- `ACTION_REQUESTED`
- `ACTION_DENIED`
- `ACTION_APPROVED`
- `ACTION_FEEDBACK_RECEIVED`
- `CYCLE_STARTED`
- `CYCLE_COMPLETED`

## 3. Interface Rules

- modules schema-validated events exchange કરે;
- direct cross-module mutable object access prohibited ગણાય;
- each event immutable હોવો;
- UI read-only snapshot consume કરે;
- UI direct memory/code mutation endpoint નહીં ધરાવે;
- body commands capability descriptor અને policy decision સાથે જોડાયેલા હોવા;
- every denied action reason code અને audit ID સાથે હોવી.
- `ACTION_APPROVED` નામનું event એકલું authenticated human approval receipt નથી; applicable trusted approval અને Safety recheck જરૂરી.

## 4. Versioning

- event payload schema semantic versioned;
- old event replay compatibility record;
- breaking change human approval અને migration plan પછી જ;
- test fixtures old/new contracts cover કરે.
