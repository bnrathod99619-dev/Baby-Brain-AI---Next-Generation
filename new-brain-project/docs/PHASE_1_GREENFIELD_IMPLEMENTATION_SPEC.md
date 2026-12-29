STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 1 Greenfield Implementation Specification

## 1. Purpose, authority and scope

This specification defines a proposed clean-room Phase 1 implementation for the eight requested foundation modules. It is an Architect Agent handoff document only. It creates no code, database, test, package, UI, server or runtime artifact.

The sole and highest Project Lock is [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md), as explicitly confirmed by the Human Owner. Do not copy, rename, replace or alias it as `PROJECT_LOCK.md`. If this specification or any older document conflicts with the Project Lock, the Project Lock controls.

Separate Developer handoffs: [`PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md`](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md) and [`PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md`](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md). Both remain `DRAFT / NOT APPROVED`.

The current scope is Phase 1 foundation only:

1. Perception
2. Attention
3. Innate Core
4. Safety Governor
5. Memory Foundation
6. Brain Coordinator
7. Event and Telemetry Foundation
8. 3D Holographic Brain UI Foundation

This is a functional architecture inspired by human brain roles, not a claim of biological equivalence, consciousness, sentience or human-level intelligence. The Brain Core and 3D UI Foundation are separate Phase 1 workstreams that start in parallel. Phase 1 establishes an independently runnable conceptual 3D shell and truthful visualization contracts; Phase 6 is reserved for full Core/UI integration and advanced visualization. Phase 1 does not implement curiosity, reasoning, hypothesis generation, experiment execution, verification, learning, self-correction, consolidation, autonomous action, body adapters or the advanced anatomical 3D experience.

## 2. Greenfield boundary and proposed project layout

To keep the new implementation isolated from the existing prototype, use this proposed new subtree:

All paths in this specification are relative to `new-brain-project/`.

```text
new-brain-project/
  phase1_greenfield/
    src/
      baby_brain/
        __init__.py
        contracts.py
        perception.py
        attention.py
        innate_core.py
        safety_governor.py
        memory_foundation.py
        coordinator.py
        event_telemetry.py
    database/
      schema.sql
    ui/
      brain-ui/
        package.json
        package-lock.json
        tsconfig.json
        vite.config.ts
        index.html
        src/
          main.ts
          app.ts
          brain/
            brainScene.ts
            regionCatalog.ts
            connections.ts
          telemetry/
            contracts.ts
            telemetryReader.ts
          status/
            moduleStatusPanel.ts
            statusMapping.ts
          timeline/
            activityTimeline.ts
          accessibility/
            statusTable.ts
          styles/
            brain.css
        public/
          assets/
    tests/
      unit/
      integration/
      ui/
```

The path and package name are proposed for Human Owner approval before implementation. They intentionally do not overlap the current `src/baby_brain/`, `tests/`, database or root model assets. No old Python source, database, UI code, GLB, fixtures, test cases or test results may be copied or treated as new implementation evidence. Prior files may be consulted only as read-only reference, and their behavior must be independently specified and reimplemented.

Phase 1 has two independent, parallel workstreams:

1. **Brain Core:** the Python modules, contracts, storage proposal and actual event/telemetry producer under `phase1_greenfield/src/baby_brain/` (with the proposed schema under `phase1_greenfield/database/`).
2. **3D UI Foundation:** the browser UI shell, conceptual scene, module/connection catalog, status mapping, accessibility view and read-only telemetry client under `phase1_greenfield/ui/brain-ui/`.

The UI workstream depends only on the versioned read-model/event contract, not on Core imports, a running Core process, a database or Core startup. The final browser target is Chrome and Edge. Its standalone mode renders the static conceptual shell and explicit disconnected/unimplemented statuses. It must not use fabricated runtime events or demo activity. The recommended lightweight stack is native HTML/CSS and strict TypeScript with Three.js, built/previewed by Vite; this recommendation is not approved. Dependencies and any local preview server remain subject to Human Owner approval; this specification runs none.

Python runtime design targets the standard library only, including `sqlite3`; no external AI API or key. No Python packaging/build manifest is needed to define this architecture. If a packaging manifest or third-party dependency is later proposed, it requires explicit Human Owner approval before creation or installation.

## 3. Shared contracts and rules

`contracts.py` owns immutable, validated types used across modules. Each module communicates through these values or explicit interfaces, not shared mutable internals.

### 3.1 Common fields

Where applicable, records carry:

- Stable unique ID (UUID form proposed; exact generator is implementation detail).
- UTC timestamp in an unambiguous ISO-8601 representation.
- `schema_version`.
- `correlation_id` and, where relevant, `cycle_id`.
- `source_id` / provenance reference and context reference.
- `body_id` only when known, plus an explicit provenance status; never infer a body.
- Current status and a reason/error code when not successful.
- Privacy classification so raw input is not automatically copied to general telemetry.

### 3.2 Phase 1 data structures

| Structure | Required information | Phase 1 constraint |
|---|---|---|
| `InputEnvelope` | input ID, text, received time, source/producer, optional user-supplied context/priority, consent scope | Human-submitted text only; no sensor capture. |
| `SourceProvenance` | source ID/type, producer, acquisition time/method, origin/reference, context and uncertainty | Identity or source label is not proof of truth or independence. |
| `Observation` | observation ID, input/experience ID, original text reference, normalized text, modality, quality, uncertainty, source/context, body provenance | `TEXT` modality only; unsupported content remains explicit. |
| `AttentionAssessment` | observation ID, factors available/unknown, routing priority, rationale, memory snapshot reference | No calibrated N/E/U/D score or truth judgment. |
| `SafetyRequest` | request ID, action kind, target, risk/capability evidence, policy version, approval reference if applicable | Decision only; never executes the request. |
| `SafetyDecision` | `ALLOW`, `DENY` or `DEFER`, reason, policy version, request ID, timestamp | `DEFER` is not approval; unknown risk/capability fails closed. |
| `KnowledgeRecord` | stable record ID and claim/context identity | Phase 1 may create only the approved raw/observation-level foundation; no verified promotion. |
| `KnowledgeVersion` | record ID, monotonically increasing version, Lock-aligned state, content/provenance refs, reason and time | Append-only history; transitions above observation require a later approved phase/guard. |
| `ModuleStatus` | module ID, implementation status, operational status, evidence source and last observed time | Status must come from actual registration/events, not UI assumptions. |
| `CoreEvent` | event ID/type, schema version, stream/epoch/sequence where available, module, correlation, timestamp, status, reason, minimal redacted payload | Only actual operations/transitions; no simulated activity. |
| `TelemetrySnapshot` | stream/epoch, checkpoint sequence, snapshot time, module capability/status map | A snapshot is authoritative only if its consistency/freshness is established. |
| `OperationError` | stable code, module, operation/correlation IDs, safe message and retryability | Errors are surfaced; never turned into success-shaped empty values. |

### 3.3 Knowledge states

The schema may represent the Lock's states: `RAW_EXPERIENCE`, `OBSERVATION`, `HYPOTHESIS`, `UNDER_INVESTIGATION`, `VERIFIED`, `EXCEPTION`, `DISPROVEN`, and `NEEDS_REVIEW`. Phase 1 only records states explicitly supported by its implemented intake contract. Hypothesis and later transitions are not activated in Phase 1; `VERIFIED` cannot be set by Perception, Attention, Memory or the Coordinator. State transitions and records are versioned and auditable; no silent overwrite/deletion.

### 3.4 Event status semantics

`IDLE`, `ACTIVE`, `COMPLETED`, `FAILED`, and `NOT_IMPLEMENTED` are distinct. `UNKNOWN`, `STALE`, and `UNAVAILABLE` are required for incomplete or unreliable telemetry. No event is not evidence of `IDLE`. `NOT_IMPLEMENTED` must come from a trusted capability manifest; an unavailable/unknown manifest must not be represented as a definitive status.

## 4. Module specifications

### 4.1 Perception

- **Module purpose:** Accept the Phase 1 text modality and create a faithful, source-linked observation without claiming interpretation is truth.
- **New Python file:** `phase1_greenfield/src/baby_brain/perception.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Validate text input; retain a protected reference to the original; apply deterministic Unicode normalization; detect empty, malformed or unsupported input; record quality and uncertainty; attach source, context and consent metadata.
- **Input:** `InputEnvelope` with human-submitted text and producer/context metadata. No microphone, camera, GPS, image, audio, video, external service or network input in this phase.
- **Processing:** Validate required fields and size limits (limits require Human Owner approval); normalize for analysis without destroying the original; produce a quality assessment; do not infer unsupported claims or silently repair ambiguous meaning.
- **Output:** `Observation` plus an actual `PERCEPTION_COMPLETED` or explicit rejected/failed event.
- **Data structures:** `InputEnvelope`, `SourceProvenance`, `Observation`, `OperationError`.
- **Dependencies:** `contracts.py`; standard-library Unicode/time/ID utilities; no database or UI dependency.
- **Communication contracts:** Coordinator invokes an explicit perception interface and receives a typed result. The event layer receives only a minimal, redacted state/result reference.
- **Error handling:** Invalid/empty/oversized input returns a typed validation error; unsupported/ambiguous content is `UNKNOWN`/`NEEDS_ANNOTATION`; storage errors are not hidden by Perception.
- **Safety requirements:** Text only; respect privacy/consent boundaries; no external calls; raw text excluded from general telemetry by default.
- **Unit testing requirements (new tests only):** Unicode normalization and original-reference preservation; empty and malformed inputs; unsupported annotations; source/context/time round-trip; private text redaction; deterministic output.
- **Acceptance criteria:** Every accepted observation links to its source and original input; ambiguity is explicit; no unsupported claim is created; one input cannot become verified knowledge.

### 4.2 Attention

- **Module purpose:** Identify what should be processed next using transparent, bounded signals, without deciding truth or safety.
- **New Python file:** `phase1_greenfield/src/baby_brain/attention.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Evaluate input quality, explicit human priority and available bounded memory context; return an explainable ordering/routing recommendation; report missing comparison context.
- **Input:** `Observation`, optional user-supplied priority and an optional read-only memory snapshot with its timestamp/version.
- **Processing:** Apply only deterministic, explainable Phase 1 rules. Report individual factors and their availability; do not silently treat missing values as zero. Do not reuse the existing prototype's implementation or its exact-text algorithm.
- **Output:** `AttentionAssessment` with rationale and `PROCESS_NOW`, `QUEUE`, `DEFER` or `UNKNOWN` routing value. These values are scheduling suggestions, not Safety decisions.
- **Data structures:** `Observation`, `AttentionAssessment`, snapshot reference and explicit factor availability.
- **Dependencies:** `contracts.py`, Perception output, optional read-only Memory interface; no body, UI or mutable storage dependency.
- **Communication contracts:** Coordinator passes observations and snapshot references; Attention returns an assessment only. It cannot issue writes or action requests.
- **Error handling:** Missing/stale memory snapshot produces `UNKNOWN` or a stated limited assessment; invalid factors return an explicit error. No silent score fallback.
- **Safety requirements:** Priority never bypasses Safety, approval or resource limits. Do not implement the Lock's N/E/U/D formula until the Human Owner defines and approves each term, scale and calibration.
- **Unit testing requirements (new tests only):** Stable deterministic ordering; explicit user priority; missing/stale context; unknown-factor propagation; no score-based truth or Safety override; bounded result.
- **Acceptance criteria:** Every recommendation includes rationale and available/missing factors; no unapproved composite score or hidden default; output cannot execute an action or promote knowledge.

### 4.3 Innate Core

- **Module purpose:** Provide a non-learned, immutable baseline of fundamental constraints and the permitted low-risk action classification used by Safety.
- **New Python file:** `phase1_greenfield/src/baby_brain/innate_core.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Expose read-only policy version/rules; classify known Phase 1 operation kinds; keep prohibited and unknown action types outside the autonomous allowlist.
- **Input:** Typed operation/action classification request; no learned memory as policy input.
- **Processing:** Deterministic lookup against immutable rules shipped with the approved implementation. No policy mutation interface, hot reload or learning-based override.
- **Output:** Immutable rule/classification result and policy version for the Safety Governor.
- **Data structures:** `ActionKind`, `RiskClass`, `PolicyRule`, `PolicySnapshot`, `OperationError`.
- **Dependencies:** `contracts.py`; no Memory, Coordinator, UI or Body implementation dependency.
- **Communication contracts:** Safety queries the Innate Core through a read-only interface; policy result is version-stamped and auditable.
- **Error handling:** Unknown action kind or policy version returns an explicit unknown/error that Safety treats as fail-closed.
- **Safety requirements:** The module cannot alter or weaken its own rules; no user/API/UI input can write policy state; policy changes require separate Human Owner approval.
- **Unit testing requirements (new tests only):** Immutable/read-only behavior; known action classifications; unknown action; unknown policy version; no learned-memory influence; invariance after coordinator activity.
- **Acceptance criteria:** Policy output is deterministic and traceable; unknown operations are not autonomously allowed; there is no policy mutation or execution functionality.

### 4.4 Safety Governor

- **Module purpose:** Make a centralized allow/deny/defer decision before any gated operation; it is not an executor or authenticated approval service.
- **New Python file:** `phase1_greenfield/src/baby_brain/safety_governor.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Evaluate action class, risk, available capability, Innate rules and required human approval; fail closed on unknown/unavailable inputs; return a reasoned decision.
- **Input:** `SafetyRequest`, `PolicySnapshot`, current capability facts and an approval reference only where an approved verifier exists.
- **Processing:** Validate request binding and policy version; classify risk; deny prohibited operations; defer where approval/isolation/capability evidence is missing; allow only intrinsically permitted low-risk operations present in the immutable allowlist. If an operation requires human approval and no trusted verifier exists, return `DEFER`.
- **Output:** `SafetyDecision`; never a command to execute and never a receipt asserting that an unauthenticated human approved.
- **Data structures:** `SafetyRequest`, `SafetyDecision`, `RiskClass`, `CapabilityFact`, `ApprovalReference`, `OperationError`.
- **Dependencies:** Innate Core and shared contracts. No executor, Body adapter, device, filesystem writer, network or UI dependency.
- **Communication contracts:** Coordinator asks for a decision before gated persistence or externally affecting work. The caller must separately own any authorized operation and must not interpret `ALLOW` as proof that an external action succeeded.
- **Error handling:** Missing policy, invalid request, unknown risk, unavailable approval check or internal error returns `DENY`/`DEFER` with reason; never broad-catch and return allow.
- **Safety requirements:** No autonomous real-world action, no Safety-policy change, no bypass via UI/coordinator/goal. `DEFER` is not approval; no trusted approval service is claimed in Phase 1.
- **Unit testing requirements (new tests only):** Decision matrix for allow/deny/defer; unknown risk/action; missing or stale policy; missing approval; unauthenticated `approved=true`; no executor invocation; error fail-closed.
- **Acceptance criteria:** All prohibited/unknown cases fail closed; every decision is traceable to request and policy version; no execution path exists.

### 4.5 Memory Foundation

- **Module purpose:** Provide a fresh, explicit-path SQLite storage boundary for provenance-linked experiences, observations, append-only audit and future knowledge versions.
- **New Python file:** `phase1_greenfield/src/baby_brain/memory_foundation.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Open only an explicitly supplied database path after caller authorization; validate schema version; expose narrow typed transactions; store provenance and timestamps; preserve immutable history; produce backup/integrity results through an approved operation.
- **Input:** Typed source/experience/observation records and explicit transaction intent. No automatic initialization on import or construction.
- **Processing:** Validate IDs and foreign-key references; use parameterized SQL; keep each logical write atomic; emit a success event only after commit; rollback and surface error on failure. No promotion or deletion in Phase 1.
- **Output:** Stored record references, read-only snapshots, explicit transaction status and integrity/backup report.
- **Data structures:** `SourceProvenance`, `Observation`, `KnowledgeRecord`, `KnowledgeVersion`, `MemorySnapshot`, `TransactionResult`, `OperationError`.
- **Dependencies:** `contracts.py`; Python `sqlite3`; `phase1_greenfield/database/schema.sql` is a proposed new schema artifact. No current database, data or schema may be opened or copied.
- **Communication contracts:** Coordinator invokes a typed store interface; Memory returns committed references. UI and general telemetry get only read-only projections, not SQL access.
- **Error handling:** Invalid path, absent/unapproved DB, schema mismatch, constraint failure, lock/commit failure and backup/integrity failure are explicit. Failed transaction leaves no accepted record/event. Never initialize, migrate or create a persistent database implicitly.
- **Safety requirements:** Separate explicit Human Owner approval is required for schema creation, database initialization and each permitted persistent-write policy. Test DBs must be disposable and isolated under a separately approved test scope. No production DB or legacy DB access.
- **Unit testing requirements (new tests only):** Fresh isolated in-memory/disposable DB; FK and uniqueness constraints; transaction atomicity and rollback; provenance/body status round-trip; append-only version/audit behavior; explicit-path/no-auto-init; backup/restore candidate integrity. Tests must not use prior tests or databases.
- **Acceptance criteria:** No DB appears or changes without explicit approved invocation; committed records retain source/time/context; failure never emits success; prior records/versions cannot be silently overwritten or deleted.

### 4.6 Brain Coordinator

- **Module purpose:** Orchestrate one bounded Phase 1 intake cycle and expose each stage's real result/status.
- **New Python file:** `phase1_greenfield/src/baby_brain/coordinator.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Validate cycle envelope; invoke Perception, Attention, Safety and Memory interfaces in the approved order; correlate events/errors; return incomplete later stages as `NOT_IMPLEMENTED`.
- **Input:** Human-submitted `InputEnvelope`, explicit dependencies/capabilities and cycle/resource limits.
- **Processing:** Assign correlation/cycle IDs; call Perception → Attention → requested approved Memory operation; ask Safety before gated operations; record actual stage transitions; stop safely at failed/blocked dependencies. Do not create a database or start background work.
- **Output:** `CycleResult` containing input/observation references, stage states, assessment, persistence result if authorized, emitted event IDs and explicit errors.
- **Data structures:** `CycleContext`, `CycleResult`, `ModuleStatus`, `OperationError`.
- **Dependencies:** Shared contracts, injected Perception/Attention/Innate/Safety/Memory/Event interfaces. Does not import UI or Body implementations.
- **Communication contracts:** Synchronous typed calls for Phase 1; bounded operation/iteration; no cross-module mutable state. Curiosity/reasoning/experiments/learning stages report `NOT_IMPLEMENTED` and are not simulated.
- **Error handling:** Stop or return a partial result with a precise failure status; no swallowing exceptions into empty successful cycles. Persistence acceptance is reported only after commit.
- **Safety requirements:** No dynamic module loading, code modification, body action, network request, unapproved write or permission escalation.
- **Unit testing requirements (new tests only):** Ordering and correlation; dependency injection; errors at every boundary; Safety gate before writes; commit-before-accepted event; bounded calls; unimplemented stage status; Core operation without UI.
- **Acceptance criteria:** Each stage status matches an actual invocation or trusted capability manifest; there is no fake learning; failed persistence cannot yield `OBSERVATION_ACCEPTED`; cycle terminates within approved limits.

### 4.7 Event and Telemetry Foundation

- **Module purpose:** Produce structured, timestamped and traceable events for actual Phase 1 operations and provide an in-process read-only snapshot/subscription interface.
- **New Python file:** `phase1_greenfield/src/baby_brain/event_telemetry.py`.
- **Exact folder:** `phase1_greenfield/src/baby_brain/`.
- **Responsibilities:** Validate event envelope; assign event/stream/epoch/sequence IDs; correlate module transitions; redact private payloads; expose read-only snapshots and bounded subscriptions; flag gaps/staleness.
- **Input:** Actual module lifecycle/state transitions and minimal validated payloads. No UI-created event may masquerade as Core activity.
- **Processing:** Enforce schema version and status semantics; order events within a process epoch; distinguish committed persistent events from volatile events; mark overflow, restart, gaps and missing snapshot consistency. The event subsystem does not start a network listener.
- **Output:** `CoreEvent`, `TelemetrySnapshot`, `ReadOnlyTelemetryReader`, or explicit `STALE`/`UNKNOWN`/`UNAVAILABLE`.
- **Data structures:** Event envelope fields from Section 3, sequence/checkpoint, capability manifest and redaction metadata.
- **Dependencies:** Shared contracts and module event producers. Optional durable `event_log` storage is gated by the Memory/write policy and Human Owner's telemetry durability decision.
- **Communication contracts:** Modules emit only actual events; the UI consumes through a read-only interface. Human input/approval uses a separate channel. In-process sequence is not a durability guarantee across process restarts.
- **Error handling:** Invalid schema/version is rejected and reported; buffer overflow or sequence gap marks data `STALE`; missing/invalid snapshot is `UNKNOWN`/`UNAVAILABLE`; event loss is never represented as `IDLE`.
- **Safety requirements:** No network/server, no raw private input in the general stream, no UI writes, no fabricated heartbeat or neural activity, and no implication that telemetry proves capability quality.
- **Unit testing requirements (new tests only):** Envelope validation/version; actual status mapping; order/epoch/gap/overflow; read-only enforcement; redaction; restart/unknown behavior; no event ≠ idle; module event correlation.
- **Acceptance criteria:** Every displayed event maps to an actual operation and timestamp; snapshot/stream uncertainty is visible; read-only boundary is enforceable; unimplemented modules remain explicitly unimplemented.

### 4.8 3D Holographic Brain UI Foundation

- **Module purpose:** Establish the Phase 1 parallel, independently runnable, Gujarati-friendly conceptual 3D UI foundation and truthful region/status vocabulary without coupling UI to Core or inventing activity.
- **New Python file:** None. UI is a separate frontend boundary. Python telemetry is owned by `event_telemetry.py`; do not add a Python server for the UI in Phase 1.
- **Exact folder:** `phase1_greenfield/ui/brain-ui/`, including the proposed toolchain files, `index.html`, `src/`, `src/brain/`, `src/telemetry/`, `src/status/`, `src/timeline/`, `src/accessibility/`, `src/styles/`, and `public/assets/` subfolders.
- **Responsibilities:** Render a conceptual 3D brain/region catalog and contract edges; distinguish static structure from observed runtime activity; expose module status, timestamps, reasons, memory/observation references and errors; provide a 2D accessible fallback; work in a standalone disconnected mode; keep human input separate from telemetry.
- **Input:** In standalone mode, static region/contract metadata only and a disconnected telemetry result. In connected read-only mode, validated `TelemetrySnapshot`, capability manifest and actual ordered `CoreEvent` values from an authorized adapter.
- **Processing:** Map every Phase 1 module ID to a conceptual visual region; map each documented software interface to a static contract edge; map actual event IDs to time-bounded activity indicators; validate schema, sequence, freshness and capability evidence; never infer `IDLE` from silence.
- **Output:** A visual and accessible read-only status view; no action command, database write, approval receipt or policy mutation.
- **Data structures:** Frontend equivalents of `TelemetrySnapshot`, `CoreEvent`, `ModuleStatus`, `RegionDescriptor`, `ActivityReference`, `ConnectionDescriptor` (`CONTRACT`) and `UiMode` (`STATIC_PREVIEW`, `LIVE_READ_ONLY`, `DISCONNECTED`).
- **Dependencies:** UI depends on the versioned event/read-model contract only; Core does not import UI. Recommended stack: native HTML/CSS, TypeScript, Three.js and Vite; no React/R3F. This remains a recommendation pending approval of packages, versions, licenses and package manager.
- **Communication contracts:** The UI exposes a read-only `TelemetryReader` boundary with snapshot, capability-manifest and event-subscription reads only. It has no write, command, approval, Safety, database or Body method. Standalone preview must not require Core imports or Core startup. Phase 1 defines the adapter seam; live cross-process transport/bridge is reserved for Phase 6 and needs separate approval.
- **Error handling:** Disconnected/no manifest → `UNAVAILABLE`; trusted manifest explicitly marks a module unimplemented → `NOT_IMPLEMENTED`; invalid/missing manifest → `UNKNOWN`; stale/gapped stream → `STALE`; rendering failure retains a textual status table and does not affect Core.
- **Safety requirements:** Do not reuse old UI, code, tests, GLB or other model. Any new anatomical model requires source/license/provenance review and separate approval. Structural lines/regions must be labelled conceptual/static; no pulse/glow implies active work without actual telemetry. Test fixtures must be clearly test-only and never enter standalone/runtime presentation.
- **Unit/UI testing requirements (new tests only):** Standalone launch with no Core; no fabricated events/activity; catalog coverage for all modules; valid connection endpoints and contract labels; `NOT_IMPLEMENTED`/`UNKNOWN`/`STALE`/`UNAVAILABLE` mapping; actual event-to-region/time traceability; read-only adapter surface; no-event/no-active indicator; keyboard and non-color status; Gujarati labels; 2D fallback.
- **Acceptance criteria:** The UI foundation is a separate workstream and can render/run its static shell without Core; every Phase 1 module has a labelled visual representation; static edges are distinguishable from actual event activity; active visuals cite actual event/snapshot and time; unimplemented and unavailable states are not conflated; no fabricated runtime activity or Core mutation path exists.

#### Module-by-module 3D visualization specification

These are functional visual metaphors, not anatomical claims. Phase 1 establishes conceptual geometry and module selection/status; Phase 6 supplies full integration and advanced visualization.

| Module | Phase 1 conceptual 3D representation | Runtime overlay allowed only from actual telemetry |
|---|---|---|
| Perception | Edge-of-scene sensory-input node labelled `Perception`, with a source/provenance detail panel. | Actual input accepted/rejected event, timestamp and source reference; never animate an unobserved sensor. |
| Attention | A focal ring around the selected observation node; the ring is neutral/static until an assessment event exists. | Actual assessment/routing result and rationale; no importance glow without a corresponding event. |
| Innate Core | Fixed foundational node/inner ring, visually stable to communicate read-only policy baseline. | Actual policy version/read event if emitted; no visual change suggesting policy mutation. |
| Safety Governor | Guard/gate node on gated paths, with a separate decision badge. | Actual `ALLOW`/`DENY`/`DEFER` decision, reason and request reference; never render a UI approval as a Core decision. |
| Memory Foundation | Layered store/archive node, separate from the live activity path. | Actual committed read/write reference and timestamp only; a write is not shown as committed before transaction commit. |
| Brain Coordinator | Central routing hub with labelled inbound/outbound contract edges and stage list. | Actual cycle/stage events and correlation ID; do not animate downstream stages that were not invoked. |
| Event and Telemetry Foundation | A peripheral event-relay node with stream/epoch/checkpoint metadata. | Actual event cursor, gap/freshness state and event count from a validated snapshot; a heartbeat is not brain activity. |
| 3D UI Foundation | The visualization shell/overlay surrounding the conceptual scene; it is not represented as a Brain Core region. | Local UI connection/render state only; it cannot report Core activity on Core's behalf. |

#### Nervous-system-like software connections

Edges form an interconnected diagram but represent typed software contracts, not biological nerves. The static Phase 1 graph is:

```text
Human text → Perception → Brain Coordinator ⇄ Attention
                              │
                              ├── gated request → Safety Governor → decision ──┐
                              │                         ↑                       │
                              │                    Innate Core                  │
                              └── authorized persistence only ───────────────→ Memory

Actual events from Core modules → Event/Telemetry → UI ReadOnlyTelemetryReader
```

`connections.ts` contains the allowlisted edge IDs, source/target module IDs, direction and `CONTRACT` label. Every edge must correspond to an interface in this specification; no inferred direct edge or UI-to-Core command edge is permitted. Structural edges remain static. A separate transient activity marker may traverse an edge only when a matching actual event, timestamp and correlation reference are available.

#### Actual telemetry read-only interface and UI modes

The Core owns event creation and capability truth. The UI adapter consumes a versioned read model through only:

- `readSnapshot()`: returns a validated snapshot, cursor and freshness/consistency state.
- `readCapabilities()`: returns the Core-owned module implementation/observability manifest with evidence and version.
- `subscribe(afterCursor)`: returns actual ordered events and explicit gap/restart/overflow outcomes.

These are conceptual read methods, not a selected transport. The adapter exposes no mutation, command, SQL, approval or policy API. In Phase 1, the standalone UI may operate with a disconnected reader and display the static shell; it must display `UNAVAILABLE` or `UNKNOWN` for live Core state. A future adapter can connect to actual Core telemetry only through a separately approved read-only transport; Phase 6 owns full transport integration.

| UI mode/status | Evidence and presentation rule |
|---|---|
| `STATIC_PREVIEW` | Static conceptual geometry and `CONTRACT` edges only; persistent visible `STATIC / NO LIVE CORE TELEMETRY` label; no runtime activity markers. |
| `LIVE_READ_ONLY` | Enter only after a valid snapshot/manifest and ordered stream are verified; show source event, timestamp and freshness for each activity marker. |
| `NOT_IMPLEMENTED` | Use only when a valid Core capability manifest explicitly says that module is not implemented. |
| `UNAVAILABLE` | Core/adapter is disconnected or data cannot be obtained; never replace it with idle/active. |
| `UNKNOWN` | Manifest, module identity, schema or status is missing/invalid or cannot be trusted. |
| `STALE` | Snapshot/event stream has an expired freshness bound, gap, overflow or unresolved sequence discontinuity. |
| `IDLE`, `ACTIVE`, `COMPLETED`, `FAILED` | Use only when supported by explicit actual Core state/event evidence; no event does not mean `IDLE`. |

## 5. Greenfield SQLite schema proposal

This is a proposed fresh schema contract, not SQL executed or an approved database operation. The only schema file proposed for later creation is `phase1_greenfield/database/schema.sql`. It must not import or migrate any existing database. The Human Owner must approve schema creation and write scope before Developer implementation.

### 5.1 Tables and relationships

| Table | Key fields / responsibility | Relationships and constraints |
|---|---|---|
| `schema_meta` | `schema_version`, `created_at_utc`, schema identity | One schema identity; no automatic migration in Phase 1. |
| `sources` | `source_id`, `source_type`, `producer`, `origin_ref`, `acquired_at_utc`, `context_ref`, `uncertainty`, `body_id` nullable, `body_provenance_status` | One source to many experiences. No inferred identity; source labels are not trust proof. |
| `experiences` | `experience_id`, `source_id`, `received_at_utc`, `occurred_at_utc` optional, modality, protected raw-content reference/content, consent/privacy scope | FK to source; append-only after commit. |
| `observations` | `observation_id`, `experience_id`, `normalized_content`, modality, quality status, uncertainty, `created_at_utc`, schema version | One experience to many observations; Phase 1 supports text only. |
| `knowledge_items` | `knowledge_id`, claim/context identity, created time | Stable logical identity; not a truth verdict. Current version is derived from the highest committed version number to avoid a circular current-version foreign key. |
| `knowledge_versions` | `knowledge_version_id`, `knowledge_id`, version number, Lock-aligned state, content/reference, evidence status, reason, actor, created time, supersedes ref | Unique `(knowledge_id, version_number)`; immutable history. No Phase 1 promotion to `VERIFIED`. |
| `evidence_records` | `evidence_id`, source/observation ref, origin/derivation lineage, context, acquired time, quality/relevance state, uncertainty | Unassessed evidence remains unverified; no independence inferred from labels. |
| `knowledge_evidence` | `knowledge_version_id`, `evidence_id`, relation type and assessment reference | Many-to-many FK; cannot itself establish claim truth. |
| `event_log` | event ID, stream/epoch/sequence, module, event type/version, UTC time, correlation, status, reason, redacted payload | Append-only proposal; durable persistence/sequence policy remains a Human Decision. |
| `audit_log` | audit ID, transaction/correlation, actor, action, entity/version refs, reason, UTC time | Append-only; committed with the state change it describes where approved. Not a proof against a compromised host. |

Use foreign keys, unique IDs, parameterized SQL and indexes for foreign keys, timestamps, state and event sequence as appropriate. UTC timestamps are for traceability, not concurrency ordering. Use a transaction/revision sequence for ordering. Raw content retention, encryption-at-rest and deletion policy require explicit Human Owner decisions; do not silently retain more than the approved scope.

### 5.2 Knowledge state and Phase 1 limits

Store Lock-aligned state labels as constrained values. Phase 1 can record raw experience and observation state only. The schema may reserve later states, but no Phase 1 module may mark a record `VERIFIED`, `EXCEPTION` or `DISPROVEN`; verification and promotion belong to a later approved phase with current-evidence guards. No state downgrade or replacement deletes old versions. A missing or ambiguous state is an explicit error/unknown.

### 5.3 Transaction boundaries

Subject to explicit write approval:

1. **Input transaction:** insert/resolve source, insert experience, insert observation and their audit entry atomically. If durable event logging is approved, include the corresponding committed event in the same transaction. Commit failure rolls back all inserts and returns an error.
2. **Knowledge version transaction:** insert a new immutable version, evidence links and audit record together. Phase 1 does not promote to verified.
3. **Read transaction:** return a consistent snapshot with its version/checkpoint. UI only receives this read-only projection.
4. **No transaction** spans an external device/service action. Phase 1 has no such executor.
5. An accepted/persisted event is emitted only after commit. Volatile telemetry is marked as volatile and cannot be called a durable audit record.

### 5.4 Backup and recovery proposal

- No database is created in this task. Database initialization, writes, backups, restore or migration require explicit scope approval.
- After approval, use SQLite's supported backup API to a separately approved destination; do not copy an open database file blindly.
- Record backup ID, source schema version, creation time, integrity-check result and authorized scope in the audit/report.
- Restore only into an isolated candidate path first; run integrity and schema checks, compare audit/event/version high-water marks and reconcile intervening records.
- Never overwrite a production database from an older backup without a separate explicit Human Owner approval and reviewed recovery plan.
- Journal mode/WAL, event durability, backup retention, encryption and recovery-point objectives remain Human Decisions. Until selected, no implementation may claim a durable stream or approved recovery guarantee.

## 6. Module dependencies and end-to-end Phase 1 flow

```text
Human text
    ↓
Perception → Observation
    ↓             ↘ actual event
Attention → Coordinator ← Innate Core
                 ↓
           Safety Governor
                 ↓ (only if scope approved)
        Memory Foundation → SQLite transaction
                 ↓ committed result
      Event/Telemetry read-only snapshot/stream
                 ↓
       UI Foundation (read-only consumer)
```

Dependency rules:

- `contracts.py` is the innermost shared dependency.
- Perception and Attention do not import the Coordinator or UI.
- Innate Core does not depend on Memory or learned state.
- Safety Governor depends on contracts and Innate Core; it has no executor.
- Memory Foundation depends on contracts and `sqlite3`; it does not depend on UI.
- Coordinator composes injected interfaces and does not import UI or a Body.
- Event/Telemetry consumes actual module events and exposes a read-only interface; it does not run a server.
- UI depends on event contracts only; it cannot reach into SQLite or invoke Safety/Body operations.

### 6.1 Cycle sequence

1. Validate human text and input metadata.
2. Perception returns an observation or explicit error.
3. Attention returns a reasoned route or unknown status.
4. Coordinator checks Safety for any gated persistence operation.
5. If allowed under explicit scope, Memory performs one atomic transaction.
6. On commit only, Coordinator reports the observation as accepted and Event/Telemetry emits the actual transition.
7. UI may render the read-only event/snapshot; no bridge/server is started in Phase 1.
8. Later learning stages return `NOT_IMPLEMENTED`; no fake reasoning/learning.

## 7. Error, safety and recovery requirements

- Fail closed for unknown action, risk, policy, body capability, invalid approval or unavailable Safety.
- Reject invalid schema/input explicitly; do not silently coerce to truth or verified status.
- No database auto-creation, production write, migration, reset, delete or restore without separate approval.
- No external AI API/key, unapproved network, package install, web service or sensor capture.
- No body action, experiment executor, code modification or safety-policy mutation.
- If an event stream is missing, stale or incomplete, show `UNKNOWN`/`STALE`/`UNAVAILABLE`; never invent `IDLE` or activity.
- If a storage transaction fails, roll back and report the exact failure; do not emit accepted/persisted success.
- Recovery from DB or UI failure must not change policy or erase history. UI failure leaves Core unaffected.
- Keep operational errors structured and human-readable; Gujarati-friendly wording is a UI goal, not permission to hide technical causes.

## 8. Fresh test plan and acceptance requirements

No old test file, fixture, golden output or prior result may be reused as a new Phase 1 test. The Tester Agent independently authors and executes the new tests after explicit Human Owner approval. Developer may provide testability hooks/specs but must not claim independent validation.

### 8.1 New test files proposed for Tester Agent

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
phase1_greenfield/tests/ui/brain_scene.test.ts
phase1_greenfield/tests/ui/region_catalog.test.ts
phase1_greenfield/tests/ui/connections.test.ts
phase1_greenfield/tests/ui/status_mapping.test.ts
phase1_greenfield/tests/ui/static_preview.test.ts
phase1_greenfield/tests/ui/telemetry_reader.test.ts
phase1_greenfield/tests/ui/read_only_security.test.ts
phase1_greenfield/tests/ui/browser_compatibility.spec.ts
```

Tests use new cases and disposable in-memory/temp databases only under the approved test scope. No test points at an existing database or modifies production data.

### 8.2 UI Foundation testing requirements and acceptance criteria

The Tester Agent tests the UI workstream independently from Core tests, under its own approved scope:

- Launch/render the standalone shell without a Core process, database or live telemetry transport; assert that it presents static mode and does not invent activity.
- Check that every Core module is represented exactly once in the region catalog and that every connection endpoint resolves to a documented module/interface.
- Verify structural edges are labelled `CONTRACT` and remain static unless a matching actual event with timestamp/correlation reference exists.
- Verify the read-only adapter exposes snapshot/capability/event reads only, and disconnected, missing-manifest, invalid-schema, gap, stale, overflow and restart outcomes map to the specified explicit statuses.
- Verify a valid actual event maps to the correct module/region and timeline entry without becoming a write or command.
- Verify unimplemented status requires a valid manifest; silence does not become `IDLE`; test fixtures cannot enter runtime/standalone presentation.
- Verify keyboard navigation, non-color status cues, Gujarati-friendly labels and accessible 2D status fallback.

UI Foundation acceptance is separate from Core acceptance:

- The conceptual scene and textual/accessibility views can run with Core absent, and visibly distinguish `STATIC_PREVIEW` from `LIVE_READ_ONLY`.
- All eight listed modules have a labeled conceptual representation; UI itself is explicitly outside the Core-region map.
- Contract connections are accurate, static by default and have no UI-to-Core command/write edge.
- Runtime activity is rendered only with valid Core telemetry evidence; unavailable/unimplemented/unknown/stale states are not conflated.
- UI failures or disconnection cannot affect Core operation, memory or Safety decisions.
- Tester evidence covers the UI criteria separately; no UI runtime, package or test is run as part of this Architect documentation task.

### 8.3 Required acceptance evidence

- Each module's typed input/output and failure cases are independently tested.
- Safety unknown/missing/unavailable cases do not invoke any executor; Phase 1 contains no executor.
- Perception preserves source and uncertainty; Attention exposes its rationale and never changes truth/safety.
- Memory is explicit-path, no auto-initialization; atomic rollback and audit behavior are demonstrated in a disposable fresh DB.
- Coordinator emits accepted only after commit and accurately reports unimplemented modules.
- Event/status mapping is evidence-based; no event is not `IDLE`; gap/restart/overflow is stale/unknown.
- UI read path is read-only and disconnected/static view cannot imply real activity.
- No legacy implementation, database, test or asset is used.
- All relevant tests pass with artifacts, but test execution is not authorized by this specification.

## 9. Developer Agent handoff

### 9.1 Implementation order

1. Wait for Human Owner approval of this specification, the proposed greenfield subtree, exact code scope, and any relevant Human Decisions.
2. Perform a read-only inventory of legacy files only as references. Do not import/copy them. For every planned new responsibility, record whether it duplicates any existing responsibility and why clean-room implementation is needed.
3. Agree the versioned Core event/read-model/status contract and module IDs; keep its UI projection read-only.
4. Start the Brain Core workstream: implement approved contracts, Innate Core, Safety Governor, Perception, Attention, Memory (only within approved storage scope), Coordinator, and actual event/telemetry reporting in dependency order.
5. In parallel after the shared contract in step 3 is stable, start the 3D UI Foundation workstream: create the approved standalone shell, module/connection catalog, status mapping, accessible views and read-only adapter seam. The disconnected/static mode must not require Core startup.
6. Create the new schema file only after schema and persistent-write approval; create no DB as a side effect. This is a Core workstream dependency, not a prerequisite for the disconnected UI shell.
7. Keep Phase 1 UI-to-Core live transport/bridge out of scope; reserve full telemetry transport integration and advanced visualization for Phase 6, subject to separate approvals.
8. Hand the fresh Core and UI test specifications to the Tester Agent. Tester creates/runs new tests only under its independent approved scope and reports failures.
9. Submit Core and UI workstream reports and evidence separately to the Human Owner; no self-approval.

The two workstreams may progress independently after their shared interface is agreed. A local UI preview runner is separate from a Core telemetry bridge; selection, installation and execution of any runner still require the applicable Human Owner approval.

### 9.2 New files Developer Agent may create after approval

Core and storage source files:

```text
phase1_greenfield/src/baby_brain/__init__.py
phase1_greenfield/src/baby_brain/contracts.py
phase1_greenfield/src/baby_brain/perception.py
phase1_greenfield/src/baby_brain/attention.py
phase1_greenfield/src/baby_brain/innate_core.py
phase1_greenfield/src/baby_brain/safety_governor.py
phase1_greenfield/src/baby_brain/memory_foundation.py
phase1_greenfield/src/baby_brain/coordinator.py
phase1_greenfield/src/baby_brain/event_telemetry.py
phase1_greenfield/database/schema.sql
```

The schema file is created only after the schema/write decision is approved. No SQLite database file is included in this file list.

UI source and toolchain files (only after the Human Owner approves the file scope, recommended stack, dependencies and licenses):

```text
phase1_greenfield/ui/brain-ui/package.json
phase1_greenfield/ui/brain-ui/package-lock.json
phase1_greenfield/ui/brain-ui/tsconfig.json
phase1_greenfield/ui/brain-ui/vite.config.ts
phase1_greenfield/ui/brain-ui/index.html
phase1_greenfield/ui/brain-ui/src/main.ts
phase1_greenfield/ui/brain-ui/src/app.ts
phase1_greenfield/ui/brain-ui/src/brain/brainScene.ts
phase1_greenfield/ui/brain-ui/src/brain/regionCatalog.ts
phase1_greenfield/ui/brain-ui/src/brain/connections.ts
phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts
phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts
phase1_greenfield/ui/brain-ui/src/status/moduleStatusPanel.ts
phase1_greenfield/ui/brain-ui/src/status/statusMapping.ts
phase1_greenfield/ui/brain-ui/src/timeline/activityTimeline.ts
phase1_greenfield/ui/brain-ui/src/accessibility/statusTable.ts
phase1_greenfield/ui/brain-ui/src/styles/brain.css
```

No model asset, `package.json`, dependency lockfile, server/bridge or build configuration is authorized until the relevant asset/tooling/dependency decision and implementation scope are approved. A standalone UI preview must not depend on Core or a database; the concrete runner remains a separate approved choice. The UI files above are a proposed structure, not mandatory separate files if the approved framework or file audit justifies a different cohesive structure.

Tester Agent owns the new Core and UI test paths in Section 8.1; they are not Developer implementation files. No tests are created or run as part of this Architect task.

### 9.3 Allowed changes after approval

- Create only the approved new files beneath `phase1_greenfield/`.
- Implement only Phase 1 contracts and module behavior in this specification.
- Use Python standard library only unless a separate dependency approval is granted.
- Use fresh, disposable test data only within the approved test scope.
- Add files only after demonstrating a unique responsibility and receiving approval.

### 9.4 Forbidden changes

- Modify, rename, copy, or replace `PROJECT_LOCK_Gujarati_Master_v4.md`; create no `PROJECT_LOCK.md` alias.
- Reuse/copy/import old Python code, old database, old tests/fixtures/results, old UI code, old GLB or other old-project logic/assets.
- Modify existing prototype files or its database as part of greenfield implementation.
- Create or mutate a persistent/production database, run a migration, delete/reset data, or restore a backup without separate explicit approval.
- Install packages, access a network/external service, start a server, use sensors/devices, or execute experiments without separate approval.
- Implement unapproved curiosity/reasoning/learning/verification/body behavior in Phase 1.
- Claim `VERIFIED`, fake module activity, treat no event as `IDLE`, or report proposed features as implemented.
- Weaken Safety, bypass approval, make policy changes or self-approve acceptance.

### 9.5 Completion report format

Developer reports:

1. Approved scope and exact files created/changed.
2. Confirmation that no legacy code/database/tests/assets were reused.
3. Module-by-module implementation status and known limitations.
4. Database/schema effects and explicit confirmation of whether a DB file was created (expected: none unless separately approved).
5. Dependencies/packages and any external access (expected: none unless separately approved).
6. Errors, safety decisions, unresolved Human Decisions and deviations from this specification.
7. Tests not run by Developer; identify Tester Agent handoff and approved scope.
8. Evidence/artifact references and remaining acceptance criteria.
9. Explicit statement: `STATUS: IMPLEMENTED / NOT IMPLEMENTED / PARTIALLY IMPLEMENTED` per module; do not use `READY` without evidence.

Tester reports independently: approved test scope, new test files/cases, environment, exact command, pass/fail/blocked results, logs/artifacts, defects and residual risks. Human Owner alone accepts the phase.

## 10. Human Decisions and Phase 1 start gate

The following items remain `OPEN — HUMAN DECISION REQUIRED`; none is silently selected here:

1. **Persistent-write policy:** whether Phase 1 may write routine experiences/observations to a persistent local DB, and the precise allowed path/scope. This blocks storage-enabled implementation.
2. **Schema approval:** approve the fresh table/relationship set, content/privacy/retention rules, source/body provenance representation and audit requirements. No legacy migration is proposed.
3. **Telemetry persistence:** in-memory only versus durable event log, sequence/replay retention and checkpoint guarantees; SQLite journal mode/WAL choice.
4. **Backup/recovery:** backup destination, retention, integrity criteria and isolated restore process.
5. **Attention policy:** which deterministic signals/routing rules are acceptable; N/E/U/D remains unused until definitions, ranges and calibration are approved.
6. **Approval mechanism:** authenticated human identity/roles, approval receipt and verification service are not implemented. Safety cannot treat a UI checkbox as authorization.
7. **UI stack/dependencies:** the recommended native HTML/CSS + TypeScript + Three.js + Vite stack, exact versions, package manager/licenses, offline assets and permitted build/test tools require approval; no package is installed by this specification.
8. **3D model:** select/approve source, license and provenance for a new model. No existing root or old-project GLB is reused.
9. **Input/privacy limits:** text-size limit, raw-input retention/redaction and future sensor modalities/consent. Phase 1 remains text-only.
10. **UI live transport:** Phase 1 scope is settled as parallel Core and independently runnable UI Foundation workstreams. The UI stack/runner still needs approval; live Core transport/bridge, advanced visualization and the new anatomical 3D model are Phase 6 scope and require their applicable approvals.
11. **Project subtree:** approve `phase1_greenfield/` as the isolated implementation root and the proposed `baby_brain` package path.

### Can the Developer Agent start Phase 1 now?

**No.** This document is `DRAFT / NOT APPROVED`, and the Human Owner has not approved the Phase 1 implementation scope. At minimum, the Human Owner must approve this specification and greenfield root; settle the write/schema policy if persistence is in scope; approve UI framework/dependencies if UI code is in scope; and separately approve any database initialization, test execution, package, server, network, sensor or device activity. A Developer implementation approval does not grant Tester execution approval.

## 11. Architect completion status

The Phase 1 technical specification is complete as a review-ready draft: it defines separate parallel Brain Core and 3D UI workstreams, all eight module specifications and visual mappings, proposed new paths, nervous-system-like contract edges, read-only telemetry/status modes, independent browser UI operation, database/schema relationships and transactions, backup/recovery boundaries, separate Core/UI acceptance and test requirements, clean-room implementation order, links to the file-by-file Core/UI Developer handoffs, independent Tester roles and open Human Decisions.

It is **not approved for implementation**. No Python code, database, package, server, UI or test was created or run. The Human Owner retains all approval authority.
