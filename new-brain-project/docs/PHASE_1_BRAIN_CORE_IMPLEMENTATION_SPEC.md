STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 1 Brain Core Implementation Specification

## 1. Authority and purpose

This is the Developer Agent's proposed clean-room specification for the Phase 1 Brain Core workstream. Its controlling authority is the sole Project Lock, [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md). The Human Owner's final Phase 1 decisions are recorded as requirements below; recording them does not approve any code, file creation, database operation, test run, package, server or deployment.

The UI is a parallel but separate workstream specified in [`PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md`](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md). Core must remain functional with the UI absent and must not import or call UI code.

## 2. Human Owner's final constraints

These are mandatory requirements:

- This is a greenfield implementation. Do not reuse, copy, import or treat legacy Python, databases, tests, fixtures, UI code or assets as implementation evidence.
- The Core and UI workstreams begin in parallel in Phase 1.
- The UI is browser-based, targets Chrome and Edge, and is read-only.
- UI must not change Brain Memory or any database. It may not access a database directly.
- UI must run a standalone static preview without the Core.
- Runtime activity is displayed only when backed by actual Core telemetry. Unimplemented modules must never appear active.
- Phase 6 owns advanced 3D visualization and full Core/UI integration.

## 3. Proposed Core root and data flow

All paths are relative to `new-brain-project/`. The isolated Core implementation root is `phase1_greenfield/src/baby_brain/`; the fresh schema proposal is under `phase1_greenfield/database/`. Neither path may import or open existing prototype files or databases.

```text
Human text
  → Perception
  → Coordinator ⇄ Attention
  → Safety Governor ← Innate Core
  → Memory Foundation (only when write scope is approved)

Actual module events → Event/Telemetry Foundation → in-process read-only reader
                                                   → future approved UI adapter
```

`contracts.py` is the shared boundary. Core modules use typed inputs/outputs and injected interfaces, not shared mutable internals. No external AI API, sensor, Body adapter, network request, UI import, autonomous executor or background worker is in Phase 1. Web transport is not part of this Core workstream; live cross-process transport is reserved for Phase 6 and needs separate approval.

## 4. Developer file specification

Every listed file is proposed, not authorized. Create only after the Human Owner approves the exact Phase 1 scope and each new-file requirement under the Project Lock.

| Exact proposed path (relative to `new-brain-project/`) | Purpose and responsibilities | Dependencies / boundary | Acceptance criteria |
|---|---|---|---|
| `phase1_greenfield/src/baby_brain/__init__.py` | Establish the new package identity and export only deliberately selected public contracts. | No import-time work; no database, filesystem, network or UI access. | Importing the package has no side effects and cannot create/open state. |
| `phase1_greenfield/src/baby_brain/contracts.py` | Define immutable, versioned `InputEnvelope`, `Observation`, `AttentionAssessment`, `SafetyRequest`, `SafetyDecision`, `ModuleStatus`, `CoreEvent`, `TelemetrySnapshot`, `OperationError` and related IDs/statuses. | Standard library only; innermost shared dependency. | Invalid versions/fields are rejected explicitly; contracts preserve provenance, timestamps, privacy and status; UI-facing projections contain no write/command contract. |
| `phase1_greenfield/src/baby_brain/perception.py` | Validate Phase 1 human-submitted text; preserve the original reference; normalize deterministically; attach provenance, context, quality and uncertainty. | `contracts.py`; no database, UI, sensor, external API or network. | Accepted observations trace to input/source; ambiguous/unsupported input stays explicit; no truth promotion or fabricated event. |
| `phase1_greenfield/src/baby_brain/attention.py` | Produce bounded, explainable routing/priority from an observation and optional read-only memory snapshot. | `contracts.py`; no mutable storage or UI dependency. | Missing factors remain unknown; output includes rationale; no unapproved N/E/U/D score, truth decision or Safety override. |
| `phase1_greenfield/src/baby_brain/innate_core.py` | Provide immutable, versioned baseline rules and known operation classifications to Safety. | `contracts.py`; no Memory, UI, learned policy or mutation interface. | Deterministic read-only results; unknown operation/policy is explicit and cannot become allowed by fallback. |
| `phase1_greenfield/src/baby_brain/safety_governor.py` | Return traceable `ALLOW`, `DENY` or `DEFER` decisions for gated operations; fail closed. | `contracts.py`, Innate Core; no executor, UI approval callback, database writer or Body adapter. | Unknown/missing capability or unverified approval cannot allow; decisions never execute actions; errors cannot become success-shaped allows. |
| `phase1_greenfield/src/baby_brain/memory_foundation.py` | Define a narrow SQLite boundary for provenance-linked Phase 1 observations, reads and approved transactions. | `contracts.py`, standard-library `sqlite3`, and the separately approved schema; no UI import. | Never creates/opens a database implicitly; explicit path and approved write scope required; atomic commit/rollback; an error cannot report success; no legacy DB access. |
| `phase1_greenfield/src/baby_brain/coordinator.py` | Orchestrate one bounded intake cycle; correlate results/events; expose partial failure and unimplemented stages. | Injected contracts and Core interfaces; no UI, Body, network or dynamic code loading. | Stage status reflects actual calls/manifest; safety gate precedes gated writes; no UI needed for Core operation; accepted persistence follows successful commit only. |
| `phase1_greenfield/src/baby_brain/event_telemetry.py` | Record actual typed module transitions and provide an in-process, read-only snapshot/subscription interface with explicit freshness/gap state. | `contracts.py` and actual Core event producers; no web server or UI dependency. | Every event has source/time/correlation; gaps/restarts/overflow become stale/unknown; silence is not `IDLE`; reader exposes no mutation API. |
| `phase1_greenfield/database/schema.sql` | Specify a fresh schema for provenance, experiences, observations, knowledge-version foundation, events and audit history. | SQL design only; no existing DB import, migration or implicit initialization. | Foreign keys and append-only history are specified; knowledge state is constrained; creating the file does not create a database; schema/write approval precedes implementation. |

## 5. Core safety and database boundary

- The Core remains independent of the UI; the UI has no Python import path, DB path, DB credential or SQL access.
- The proposed schema is not a database. No DB file may be created or opened without explicit approval for path and scope.
- No migration, deletion, reset, backup/restore or production write without separate explicit approval.
- Routine persistent-write policy, data retention, privacy/redaction, encryption, schema approval, telemetry durability and backup/recovery remain `HUMAN DECISION REQUIRED`.
- Phase 1 supports text intake only. Do not implement device actions, experiments, curiosity/reasoning/learning or verified-knowledge promotion.
- The UI may receive only a sanitized read projection through the approved telemetry boundary; no Core service may expose UI-triggered write operations.

## 6. Implementation order and permitted change boundary

1. Wait for explicit approval of the Phase 1 scope, greenfield root and exact files.
2. Freeze/version shared contracts, module IDs, status semantics and telemetry read model.
3. Implement side-effect-free package/contracts and immutable Innate Core.
4. Implement fail-closed Safety, Perception and Attention.
5. Implement Memory only if schema, privacy and persistent-write decisions are approved; otherwise leave persistence unavailable and explicit.
6. Implement Coordinator and actual event/telemetry reporting with injected dependencies.
7. Coordinate the read-only projection contract with the separate UI workstream; do not implement a UI bridge/server in this Core workstream.
8. Hand fresh Core test requirements to the independent Tester Agent.

Developer may create only the approved new paths in Section 4. No legacy files are modified, moved, deleted, copied or used as tests. No code, database, dependency, server or test is created or run as part of this architecture task.

## 7. Independent Tester Agent requirements

The Tester Agent authors new tests and validates independently, only after a separately approved test scope. Do not reuse legacy tests, fixtures, expected outputs or results.

Proposed new test paths:

```text
phase1_greenfield/tests/unit/test_contracts.py
phase1_greenfield/tests/unit/test_perception.py
phase1_greenfield/tests/unit/test_attention.py
phase1_greenfield/tests/unit/test_innate_core.py
phase1_greenfield/tests/unit/test_safety_governor.py
phase1_greenfield/tests/unit/test_memory_foundation.py
phase1_greenfield/tests/unit/test_coordinator.py
phase1_greenfield/tests/unit/test_event_telemetry.py
phase1_greenfield/tests/integration/test_phase1_flow.py
```

Required independent cases include:

- Contract validation, immutability, provenance, timestamps and schema-version rejection.
- Perception normalization, input edge cases, ambiguity and privacy-safe event payloads.
- Attention determinism, unknown/missing factors and no truth/Safety override.
- Safety allow/deny/defer matrix, missing/unknown evidence, and no executor path.
- Memory path/no-auto-create behavior, approved disposable DB only, constraints, commit/rollback and no success on failure.
- Coordinator ordering, failure propagation, safety-before-write and operation with UI absent.
- Telemetry event provenance, sequence/gap/restart/overflow/staleness, redaction and read-only reader surface.
- Cross-workstream security: UI-facing telemetry reads cannot reach a write-capable memory/database interface; read-only activity cannot mutate DB state.

No test is run by the Architect. Tester must report scope approval, exact commands/environment, evidence, failures and residual risks.

## 8. Core acceptance and completion report

Core acceptance requires all of the following:

- New implementation is isolated under `phase1_greenfield/`; no legacy code/database/tests/assets reused.
- Core works without UI, UI packages or browser host.
- Every implemented state/event is evidence-backed; unsupported stages are `NOT_IMPLEMENTED`, `UNKNOWN` or `UNAVAILABLE` as appropriate.
- Safety is fail-closed; no executor or real-world action exists.
- Storage is absent unless separately approved; failures never appear successful.
- Independent Tester evidence is complete under its own approval.

Developer's report must list exact files, per-file status and evidence, DB side effects (expected none absent separate approval), packages/external access (expected none absent approval), tests handed to Tester, known issues and deviations. Never report a proposal as implemented or approved.

## 9. HUMAN DECISION REQUIRED and start gate

The browser target (Chrome/Edge), web delivery, static standalone preview, read-only UI and Phase 6 integration boundary are final requirements. The following decisions remain open:

1. Approve the `phase1_greenfield/` implementation root and exact Core file list.
2. Approve schema, data privacy/retention, persistent-write path/scope and whether Phase 1 persistence is enabled.
3. Approve telemetry persistence, snapshot/sequence guarantees, backup and recovery policy.
4. Approve text size, raw-text retention and redaction requirements.
5. Approve the attention factors and bounds; N/E/U/D remains unused until defined.
6. Approve the UI stack, dependency versions/licenses, local preview runner and test tools.
7. Approve any live telemetry transport, origin/CORS/authentication and memory projection; full integration is Phase 6.
8. Approve the new 3D model source/license/provenance for Phase 6.
9. Separately approve Tester execution and any database, package, server, network or browser-test activity.

**Developer start status: NOT READY.** This document is `DRAFT / NOT APPROVED`; no implementation or test permission is granted by this specification.
