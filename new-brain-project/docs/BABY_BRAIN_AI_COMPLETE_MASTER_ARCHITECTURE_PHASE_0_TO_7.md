# Baby Brain AI — Complete Master Architecture, Phases 0–7

**STATUS: CONSOLIDATED ARCHITECTURE DRAFT — OWNER REVIEW REQUIRED**  
**Implementation authorization:** None  
**Test execution in this review:** None  
**Controlling authority:** [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md)

This document consolidates the current project vision, reviewed architecture, greenfield Phase 1 implementation, Phase 2 design draft, memory/schema proposal, UI boundary, test evidence, open decisions, and Phase 0–7 roadmap. It is not a Project Lock amendment, an implementation specification approved for execution, an acceptance certificate, or permission to run tests, install packages, access a database, start services, use a browser, access networks, or begin a phase.

The Project Lock is supreme. Where project documents disagree, this draft records the disagreement and does not silently select a new policy. The Owner retains decision and acceptance authority.

## Evidence and status language

- **Source inspection:** behavior or absence observed in checked-in source; not a runtime guarantee.
- **Reported test result:** recorded in project status/history; not rerun or independently reproduced by this architecture review.
- **Runtime evidence:** an actual test or operation with retained command/output. No runtime tests were executed in this review.
- **Proposal:** a target design, not an implemented or approved capability.
- **NOT ACCEPTED / INSUFFICIENT EVIDENCE:** no claim of complete Phase 1 acceptance is made.

## A. Executive summary

Baby Brain AI is intended to be an independent, developmental and adaptable artificial-brain research system. It must preserve evidence, provenance, uncertainty, safety, historical knowledge and human approval. Its architecture is local-first and modular: Core computation is separated from memory, telemetry, user interface and any future body adapter. Unknown, stale, unsupported or conflicting information must remain explicit; a proposal is not an action, an observation is not truth, and a passing test is not general intelligence.

The currently inspected greenfield Phase 1 Core contains seven official modules and shared contracts. Its bounded text-intake path, fail-closed safety decision logic, disabled Memory boundary, and in-process telemetry have corresponding source and targeted test files. The current status report records 29/29 targeted Python unit tests and 5/5 UI contract tests passing. Those results are reported rather than re-executed here. They do not prove browser behavior, Core–UI connectivity, end-to-end integration, offline operation at runtime, or Phase 1 acceptance.

The 3D UI has a static conceptual scene and a disconnected default reader. No serializer, adapter, transport or live Core-to-browser connection was found. Memory persistence is disabled in greenfield Phase 1; a separate legacy package contains explicit SQLite write functionality and must not be confused with the greenfield implementation. Numeric input/compute limits, trusted approval, telemetry handoff/recovery, evidence authenticity and final acceptance remain unresolved or unproven.

**Current verdict: INSUFFICIENT EVIDENCE. Phase 1 is not accepted.** Phase 2 remains design-only and is blocked on the Owner's explicit phase prerequisite, policy decisions, implementation scope and separate test authorization.

## B. Authority, scope and current status

### Authority

1. `PROJECT_LOCK_Gujarati_Master_v4.md` is the sole controlling lock as explicitly designated by the Owner.
2. The Lock's visible internal heading/version says `PROJECT_LOCK.md`, revised version 2.0, while its filename and project references designate the v4 file. This is a metadata inconsistency; this document does not rename, copy, alias or amend it.
3. Project blueprints, research, status reports, issue registers, previous approvals and this draft remain subordinate to the Lock.
4. The Owner selected Option C for the current scope: Memory Persistence is DISABLED, as recorded in the Project Lock and [persistent-write clarification](PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md). No persistent write or database operation is authorized. A future write policy remains a separate Owner decision; this current-scope resolution grants no write permission.

### Actual project roots

| Root | Role | Treatment |
|---|---|---|
| `new-brain-project/phase1_greenfield/` | Current clean-room Phase 1 package, UI and focused tests. | Primary source for current Phase 1 status. |
| `new-brain-project/src/baby_brain/` | Earlier/legacy prototype, including `memory_store.py`, `safety.py` and older contracts. | Separate implementation; its functions, tests and reported 51/51 result are not greenfield evidence. No legacy database was opened. |
| `new-brain-project/docs/`, `architecture/`, `roadmap/`, `testing/`, `database/` | Drafts, plans, historical reviews and architecture proposals. | Design evidence only, except current implementation status statements which remain reported claims. |

### Phase 1 evidence snapshot

- Greenfield targeted unit-test report: seven Python test files, **29/29 PASS**.
- Greenfield targeted UI contract-test report: one Node test file, **5/5 PASS**.
- This review executed **no tests**. The totals above are not an independent rerun.
- Core-to-UI integration: **NOT CONNECTED** by source trace.
- Browser integration/accessibility: not runtime-tested.
- Input and processing resource limits: unresolved.
- Memory persistence: disabled in the greenfield implementation.
- Phase 1 acceptance: pending independent evidence, resolved Owner decisions and explicit Owner sign-off.

Older sections of `docs/IMPLEMENTATION_STATUS.md`, `PHASE_1_MODULE_BY_MODULE_STATUS.md`, `PHASE_1_REQUIREMENT_AND_ACCEPTANCE_MATRIX.md`, `PHASE_1_OWNER_DECISIONS_REQUIRED.md`, and earlier audit reports contain pre-correction observations. They are historical, not a description of every current greenfield correction. Conversely, a correction and a passing targeted test do not establish end-to-end acceptance.

## C. Vision and non-negotiable architecture invariants

The long-term goal is a modular artificial brain that develops knowledge from experience, identifies uncertainty and contradictions, proposes questions and hypotheses, evaluates evidence, corrects errors, preserves history, and adapts to new contexts. This is a research goal, not a claim of consciousness, sentience, biological equivalence or human-level intelligence.

The Lock-aligned invariants for every phase are:

1. **Truth and evidence:** preserve provenance, context, uncertainty, opposing evidence and version history. Do not equate source labels, repetition, confidence scores or a UI display with truth.
2. **Safety:** deny or defer unknown, prohibited, untrusted or inadequately bounded operations. Learning cannot weaken innate policy or bypass Safety.
3. **Human authority:** architectural, policy, privacy, persistent-write, approval, device and production decisions remain under the Owner's explicit approval rules. `DEFER` is not approval.
4. **History protection:** no silent overwrite, deletion, forgetting, migration, backup restore or production mutation. Preserve old records and audit lineage.
5. **Offline/local-first:** no external AI API or key is a Core requirement. Any network, dependency, model, service or device is a separately reviewed/approved boundary.
6. **Separation:** Core has no UI or body-rendering dependency. UI is a read-only projection. Memory does not determine truth. Safety decides but does not execute.
7. **Truthful status:** only actual, validated evidence may indicate activity or completion. Silence is not `IDLE`; a plan is not execution; missing evidence is `UNKNOWN`, `STALE` or `UNAVAILABLE`.
8. **Bounded operation:** every input, loop, query, queue, retry and workload needs explicit approved bounds before it can be claimed bounded. Do not substitute telemetry limits for reasoning or memory limits.
9. **No self-authorization:** a question, hypothesis, model output, goal, `ALLOW` decision, UI action or database flag cannot grant its own permission.

## D. Current Phase 1 module-by-module audit

The table describes source inspection of `phase1_greenfield/src/baby_brain/`. "Implemented" means source functionality exists, not that the module is complete, independently accepted, or fully integrated.

| Official module | Current source behavior | Input / output | Limits and acceptance gaps |
|---|---|---|---|
| **Perception** (`perception.py`) | Validates text envelope and nonempty text, normalizes to Unicode NFC, creates a source-linked observation or explicit error, and returns actual events. | `InputEnvelope` -> observation/error and events. | Text only; no truth or source-authenticity judgment; no approved maximum text size; full input-to-memory flow is not established. |
| **Attention** (`attention.py`) | Validates supplied inputs and records available factors; routing remains `UNKNOWN`, with an explicit unavailable-policy event. | Observation plus optional priority/snapshot/correlation -> assessment and event. | No ranking, scoring or queueing policy. Do not implement the Lock's N/E/U/D formula until terms, scales and calibration are approved. |
| **Innate Core** (`innate_core.py`) | Exposes a fixed policy snapshot and classifications; known low-risk local operations are distinguished from prohibited/deferred/unknown actions. | Action kind -> policy/classification. | No authenticated approval, action executor, policy history or mutation interface. Runtime/type-edge coverage is limited. |
| **Safety Governor** (`safety_governor.py`) | Returns decision-only `ALLOW`, `DENY` or `DEFER` outcomes against the innate policy; unknown/prohibited cases fail closed. | `SafetyRequest` -> decision and event. | No authenticated human-approval service, expiry/revocation/replay controls or executor. `approval_verified` is not proof of identity and is not consulted as an authorization receipt. |
| **Memory Foundation** (`memory_foundation.py`) | Reports persistence disabled/unavailable; reads and writes fail explicitly. It does not initialize, open or write SQLite. | Status/read/store interface -> status or explicit exception. | No persistence, retrieval, backup, recovery or transaction behavior is implemented here. Keep disabled; future write policy and any write/schema scope require separate Owner decisions and approvals. |
| **Brain Coordinator** (`coordinator.py`) | Runs a limited text intake cycle, invokes Perception and Attention, records explicit outcomes/errors and publishes in-process events. | Input envelope and injected Core dependencies -> `CycleResult`. | No learning loop, durable memory write, live UI path or body action. Failure reporting has targeted tests but full dependency/failure matrix is incomplete. |
| **Event and Telemetry Foundation** (`event_telemetry.py`) | Provides bounded in-process events, stream/epoch/sequence, duplicate detection, snapshots/batches, and a Python read-only view. | Actual Core events/cursors -> bounded snapshot, batch or explicit error. | No persistence, cross-process delivery, trusted producer authentication, restart continuity, full replay or live UI transport. |

### Shared contracts

`contracts.py` supplies immutable/versioned Python DTOs, enums, validation and the reader protocol. Current corrections include correlation and UTC timestamp validation for `ModuleStatus`, restrictions on `ACTIVE`, and explicit stream exhaustion in schema-v2 telemetry snapshot/batch types. These are structural checks, not producer authentication or proof that a declared status is true.

## E. Target system architecture and module catalogue

### Logical architecture

```text
Human / approved future input
          |
          v
Input and consent boundary
          |
          v
Perception -> Observation + provenance
          |
          +------> Attention (priority proposal / UNKNOWN when policy absent)
          |
          v
Coordinator and bounded cycle contracts
    |           |                 |
    |           v                 v
    |      Innate Core ------> Safety Governor
    |                              | decision only
    v                              v
Read-only Memory interface    Future approved executor boundary
    |
    +-- provenance, evidence, immutable versions, audit
          |
          v
Actual Core events -> bounded telemetry projection -> future read-only UI adapter
```

Core must operate without a browser, UI package, Body or network. A future adapter may expose only approved, minimized read data. A telemetry heartbeat is not evidence that a brain module is doing work.

### Proposed future cognitive and system modules

These are architectural responsibilities, not present Phase 1 modules. Exact file boundaries are subject to an inventory and approval before implementation.

| Capability | Input | Output | Boundary |
|---|---|---|---|
| Context assembler | Observation/evidence references and one consistent read-only Memory snapshot. | Immutable context with source and snapshot revision. | No hidden retrieval, truth judgment or raw-data expansion. |
| Gap detector | Context, claim and known missing/ambiguous evidence. | Traceable gap candidates. | A gap does not prove a claim false. |
| Curiosity/question proposer | Supported gap and approved question schema. | Deduplicated question proposals. | Does not query external services, execute experiments or repeat indefinitely. |
| Reasoning engine | Typed premises, provenance and named rule version. | Inference proposal and trace including assumptions, alternatives and missing evidence. | No opaque external API, verified status or direct Memory mutation. |
| Hypothesis/contradiction analyzer | Inference, claim/context revisions and supporting/opposing evidence references. | Falsifiable hypothesis or conflict candidate. | No truth verdict, overwrite or experiment execution. |
| Goal proposer/planner | Evidence-backed gap, capability/resource declarations and success criteria. | Goal proposal and risk/resource needs. | A goal does not grant resources or permission. |
| Experiment planner/executor | Hypothesis, approved plan, Safety result, isolation evidence and required approval. | Plan; later, actual result only if authorized. | Planning is distinct from execution. No Phase 2 executor. Unknown isolation or approval blocks execution. |
| Evidence/verification service | Actual outcomes, source lineage, claim/context/revision and opposing evidence. | Review state or promotion proposal. | Independence labels alone are insufficient; all-path, current-revision guard required. |
| Learning/self-correction | Accepted review, baseline and failure evidence. | Append-only learning/correction proposal and retention report. | No Safety-policy learning, silent replacement or unapproved production change. |
| Consolidation | Protected, consistent Memory snapshot and approved resource bounds. | Non-destructive organization/relation proposals. | No automatic forgetting, deletion or bulk rewrite. |
| Body adapter | Approved capability manifest, consent, Safety result and action-scoped human approval. | Actual result/feedback, if execution is approved. | Optional and replaceable; Core must remain Body-independent. |
| 3D UI | Validated read-only snapshot, manifest and ordered event feed. | Accessible visual/text projection and explicit uncertainty. | No SQL, Core mutation, approval or command authority. |

## F. Phase 0–7 architecture and gates

The phase sequence below follows the draft integrated master plan, not an approval to implement. All phase blueprints are drafts. The Phase 2 blueprint filename currently contains a Phase 1 integration trace; the separate Phase 2 architecture draft is the substantive Phase 2 design input.

| Phase | Goal, scope and outputs | Required exit evidence / blockers |
|---|---|---|
| **0 — Architecture and control preparation** | Establish the Lock-aligned document set, module/data/event maps, risk and decision register, and separate Architect/Developer/Tester/Owner responsibilities. | Owner reviews the architecture; document conflicts and prerequisites are recorded; no implementation or test permission is inferred. Current status: draft, not formally closed. |
| **1 — Brain foundation** | Seven Core modules, shared contracts, actual in-process events, plus a separate conceptual UI foundation/static preview. UI foundation is parallel; full live integration is later. | Independent source-targeted tests; Core and UI contract compatibility; approved numeric bounds; telemetry boundary/recovery semantics; browser evidence where authorized; explicit Owner acceptance. Current status: partially implemented, targeted tests reported passing, not accepted. |
| **2 — Intelligence foundation** | Read-only context assembly; gap detection; curiosity/questions; bounded deterministic reasoning; hypotheses/conflict candidates; learning-goal proposals. | Approved claim/annotation, evidence/provenance semantics, Phase 1 prerequisite decision, numeric resource limits, independent tests. No experiment execution, verification/promotion, persistence or UI bridge. Separate draft says proposal-only. |
| **3 — Experiment, evidence and verification** | Falsifiable experiment plans; Safety/approval/isolation gates; actual outcomes only from authorized execution; evidence lineage and current-claim review. | Tested no-execution-on-unknown, isolated execution proof, source-independence and claim/context/revision matching, contradiction and recovery guards. No status is truth by itself. |
| **4 — Learning, self-correction and continual learning** | Versioned proposals, prediction/error comparison, correction candidates, rollback plans and old-capability retention evaluation. | Append-only history, regression and rollback tests; approved benchmark/data/scoring method. Lock target is strictly `>95%` retention under a valid approved metric; methodology remains open. |
| **5 — Consolidation, goals and Body independence** | Bounded non-destructive replay/consolidation proposals, goal hierarchy, Body capability boundary and feedback contracts. | No mutation on failed/partial runs; goal does not authorize action; Body absence does not impair Core; all resource and persistence policies approved. |
| **6 — Full UI and system integration** | Approved read-only bridge, schema mapping, snapshot/subscription handoff, replay/resynchronization, trusted status manifest, accessibility and approved model/advanced visualization. | End-to-end event evidence, source/auth and privacy model, sequence/gap/restart tests, stale handling, browser/security/read-only evidence. No bridge or server exists currently. |
| **7 — System validation and release readiness** | Approved unit/contract/integration/safety/recovery/retention/UI/offline/resource evaluations and Owner release review. | Complete retained artifacts, passed mandatory gates, residual-risk acceptance and explicit Owner release decision. A blueprint or unit-test pass is not release acceptance. |

## G. Contracts, identity, status and communication

### Shared contract principles

- Version every cross-module and wire contract; reject unsupported versions explicitly.
- Carry unique event/record IDs, correlation/cycle identity, source/provenance reference, UTC observation time and explicit status/reason where applicable.
- Preserve `UNKNOWN`, `NEEDS_REVIEW`, `STALE`, `UNAVAILABLE`, `BLOCKED`, `FAILED` and `NOT_IMPLEMENTED` distinctly.
- Keep raw/private input out of general telemetry; pass references and minimum necessary fields.
- Treat ID validity and schema validation as data integrity checks, not authentication.
- No empty “success-shaped” fallback when a dependency fails.

### Telemetry lifecycle and current bounds

The current greenfield source implements these Phase 1 operational limits:

- At most **50 unique event IDs per Stream**; event 50 remains readable, event 51 is rejected and no automatic rollover occurs.
- At most **10 incomplete concurrent correlations/cycles**; do not silently evict an active cycle.
- Core `ACTIVE` evidence expires after **60 seconds using monotonic time**.
- Event buffer capacity must support the configured 50-ID budget so a smaller deque cannot silently evict earlier events.
- Duplicate event identity marks the current stream stale; it does not create new activity.
- The UI timeline retains at most **100 events** and now warns when older displayed history has been truncated.

These are Phase 1 telemetry operating limits, not permanent memory, reasoning, learning or intelligence limits. They do not establish durable history or process-restart continuity. No unapproved numeric limit should be inferred for input size, inference depth, concurrency, memory, CPU, retries or output fan-out.

### Terminal and snapshot evidence

Current `ModuleStatus` requires correlation identity and UTC observation time for `ACTIVE`, `COMPLETED` and `FAILED`, and only an implemented module may be `ACTIVE`. This reduces malformed claims but does not authenticate the producer. The UI's conditional live path requires a valid manifest and a fresh, non-exhausted sequence-zero snapshot with matching subscription handshake; it rejects active/terminal snapshot claims that lack the required evidence. There is no complete snapshot event ledger, atomic resynchronization or proof of historical completeness. A valid-looking terminal status is not cryptographic proof that a module actually executed.

## H. Data flow and failure behavior

### Current greenfield Core cycle

```text
InputEnvelope
  -> Coordinator starts correlated cycle
  -> Perception validates and normalizes text
  -> on failure: explicit cycle failure/error (if telemetry permits)
  -> on success: Attention returns UNKNOWN routing/assessment
  -> Coordinator publishes actual events to in-memory telemetry
  -> CycleResult returned
```

The observed intake cycle does not store observations in Memory. A separate persistence-request path consults Safety; it is not evidence of an enabled store. There is no live UI consumer.

### Future controlled learning loop

```text
Experience -> Perception -> Attention -> Read-only context
   -> Curiosity / Reasoning -> Hypothesis proposal
   -> (Phase 3: approved plan and isolated experiment, if authorized)
   -> actual outcome -> Evidence and review
   -> (Phase 4: versioned learning/correction proposal)
   -> (Phase 5: non-destructive consolidation/goal proposal)
   -> future approved Memory transaction
```

At every stage, missing provenance, invalid schema, unavailable safety, stale snapshot, resource exhaustion or secondary telemetry-reporting failure must remain explicit. A failed operation cannot become accepted data, verified knowledge, or `COMPLETED` through a fallback.

## I. Memory and database architecture

### Current facts

- Greenfield `MemoryFoundation` is intentionally persistence-disabled and raises explicit errors for read/store operations.
- `phase1_greenfield/database/schema.sql` is proposed SQL text. It is not executed and does not create a database.
- The legacy `new-brain-project/src/baby_brain/memory_store.py` contains a separate explicit-path SQLite implementation with initialization/write APIs. Its presence does not enable greenfield persistence or authorize any database operation.
- No database was opened, created, modified or migrated for this review.

### Proposed data groups

The proposed greenfield schema includes:

| Table group | Purpose | Key rule |
|---|---|---|
| `schema_meta` | Schema identity/version. | No implicit initialization or migration. |
| `sources`, `experiences`, `observations` | Provenance, received/occurred time, text modality, consent/privacy, normalized observation. | Preserve source/context; source label is not trust proof. |
| `knowledge_items`, `knowledge_versions` | Stable claim/context identity and versioned state history. | Unique version per knowledge item; update/delete triggers protect history. Phase 1 cannot promote to `VERIFIED`. |
| `evidence_records`, `knowledge_evidence` | Source-linked evidence and claim-version relationships. | Linkage alone does not establish truth or independence. |
| `event_log`, `audit_log` | Proposed durable event/audit history. | Durable telemetry, transaction semantics and retention require approval; append-only triggers are not host tamper-proofing. |

Before any future write, the Owner must resolve write scope, data classes, path, consent, retention/deletion, schema versioning, transaction atomicity, foreign-key enforcement, journal/WAL, privacy/redaction, backup/restore and audit continuity. Any accepted/persisted event must follow the approved transaction boundary; telemetry is not a substitute for durable audit.

## J. Safety, privacy, offline and security boundaries

### Enforced or observed in the greenfield source

- Safety returns decisions; no action executor or Body adapter is present.
- Unknown/prohibited action types do not receive an autonomous allow.
- Memory is disabled.
- UI reader is read-only by interface; disconnected reader reports unavailable.
- UI source inspection found a same-origin CSP (`connect-src 'self'`) and no fetch/WebSocket/EventSource/XHR/beacon calls in current application source.
- Phase 1 UI contains no established Core command, approval, SQL or database route.

### Not proven or not implemented

- Human identity/role authentication, signed approval receipt, expiry, revocation and replay prevention.
- End-to-end trust/authenticity/integrity of telemetry producers or a future localhost transport.
- Runtime proof of 100% offline behavior; CSP/source inspection is not a network-isolation test.
- Browser lifecycle, privacy exposure, accessibility, browser compatibility, concurrency behavior or live-reader failure recovery.
- A production-grade adversarial security review. No such review is claimed.

Unknown approval, source trust, isolation or capability must block/defer effectful action. No agent or module may weaken the Lock, safety rules, user approval boundary or historical record.

## K. 3D UI and Core–UI integration audit

### Actual status: NOT CONNECTED

| Layer | Source-inspected state |
|---|---|
| Core events | Python modules create events; Coordinator publishes to in-memory telemetry. |
| Core read interface | Python-only synchronous read-only view for snapshots, capabilities and batches. |
| Serialization/adapter/transport | No Python-to-TypeScript mapper, wire serializer, bridge or transport found. |
| UI contracts | TypeScript DTOs and validators exist, including module IDs, correlation/timestamp rules, stream/epoch/sequence and schema-v2 exhaustion state. |
| UI reader | Default `DisconnectedTelemetryReader` returns `UNAVAILABLE`; no write operation. |
| App entry | `main.ts` mounts the app without an injected live reader; the live path is conditional only. |
| Visualization | Static conceptual 3D scene and contract edges; not Core activity. |
| Browser | Not opened or runtime-tested in this review. |

### Compatibility still needed

1. Define one approved wire schema and deterministic Python-to-TypeScript serialization/adapter.
2. Bind manifest version, seven required implemented module IDs, optional planned IDs, producer identity and trust evidence.
3. Define atomic snapshot/subscription handoff, checkpoint coverage, event ledger, stream/epoch restart, replay, gap handling and resynchronization.
4. Ensure terminal evidence links to the correct module, correlation, event, sequence and timestamp; define authenticity and outcome semantics.
5. Define UI freshness across its own clock, Core monotonic time, suspend/resume and disconnect. Preserve `UNKNOWN`/`UNAVAILABLE`; stale only when prior evidence exists.
6. Preserve event order, duplicates, gaps, stream exhaustion and timeline truncation visibly; bounded UI history is not complete history.
7. Independently validate the read-only boundary, static disconnected mode, accessible text fallback and actual browser behavior under separate approval.

Current fields have partial structural compatibility, but no wire-level interoperability is demonstrated. Do not describe the 3D view as live, connected, a biological model or a Core activity sensor.

## L. Test coverage and test evidence

### Current greenfield tests reported by `docs/IMPLEMENTATION_STATUS.md`

| Test file | Reported cases | Reported status |
|---|---:|---|
| `test_attention_input_validation.py` | 3 | PASS |
| `test_safety_input_validation.py` | 2 | PASS |
| `test_safety_governor_decisions.py` | 7 | PASS |
| `test_module_status_correlation.py` | 6 | PASS |
| `test_event_telemetry_limits.py` | 6 | PASS |
| `test_coordinator_failure_reporting.py` | 2 | PASS |
| `test_phase1_foundation_boundaries.py` | 3 | PASS |
| `phase1_telemetry_contracts.test.mjs` | 5 | PASS |
| **Total** | **29 Python + 5 UI** | **Reported 34/34; not rerun here** |

The reported Python invocation, run separately for each file, was:

```powershell
Set-Location 'C:\Users\bnrat\OneDrive\Baby Brain AI — Next Generation\new-brain-project\phase1_greenfield'
$env:PYTHONPATH = 'src'
$env:PYTHONDONTWRITEBYTECODE = '1'
& 'C:\Users\bnrat\OneDrive\Baby Brain AI — Next Generation\.venv\Scripts\python.exe' -m unittest discover -s tests\unit -p '<test-file>' -v
```

The reported UI invocation was:

```powershell
node --test tests\ui\phase1_telemetry_contracts.test.mjs
```

The status report notes an initial harness attempt failed because the installed TypeScript 7 package no longer exposed the legacy CommonJS API; the no-install harness was changed to Node's native TypeScript type stripping and the authorized rerun passed. This review did not rerun either attempt.

### Legacy tests and current-suite mismatch

Six older Python test files exist under `new-brain-project/tests/`: contracts, perception, attention, safety, coordinator and memory-store tests. Their imports target `new-brain-project/src/baby_brain/` APIs such as `Provenance`, `process_text`, `assess_attention`, `SQLiteMemoryStore` and `safety.py`; they do not target the current greenfield module/API layout. Do not count their results as Phase 1 greenfield evidence. They were not executed here.

### Missing evidence and coverage

- No full Core–UI integration or browser test.
- No current independent end-to-end test of the exact greenfield revision in this review.
- No tests proving runtime offline behavior, UI read-only behavior against an actual transport, producer authenticity, or process-restart continuity.
- Numeric text/input/compute bounds remain unapproved, so those acceptance tests cannot yet assert an approved threshold.
- Cross-module integrated Memory path is intentionally unavailable while persistence is disabled.
- Full source failure matrices, concurrency/race behavior, recovery, serialization, snapshot completeness, stale restoration and actual UI presentation remain unverified.
- Test file presence and reported pass totals are not phase acceptance.

## M. Confirmed gaps and issues register

Severity describes architectural/acceptance impact, not exploitability. Findings are based on inspected source/documents; no speculative runtime failure is asserted.

| ID | Severity | Finding and evidence | Required action / acceptance evidence |
|---|---|---|---|
| A-01 | **CRITICAL — acceptance blocker** | No connected Core-to-UI transport; the app uses a disconnected reader. | Only implement after phase/scope approval; validate schema mapping, read-only transport, stream handoff, failures and browser behavior. Until then label `NOT CONNECTED`. |
| A-02 | **CRITICAL — acceptance blocker** | Phase 1 is not independently accepted; current test totals are project-reported, and this review ran none. | Independent Tester records exact revision, commands and output; Owner reviews all required criteria and signs acceptance. |
| A-03 | **HIGH** | No numeric input/resource bounds; current text input has no approved maximum. | Owner decides privacy/data size, cycles, time, memory, queue, retry and output bounds before implementation; test exact boundaries. |
| A-04 | **HIGH** | No authenticated human approval or trusted producer verification. Boolean fields/nonempty IDs are not credentials. | Design and approve identity, scope, expiry, revocation, replay protection, source authenticity and tests before any effectful path. |
| A-05 | **HIGH** | Snapshot-to-subscription handoff is not complete; UI requires sequence-zero snapshot; no atomic checkpoint/replay/resync path. | Approve stream lifecycle, completeness, checkpoint/ledger and loss recovery; test restart, gap, duplicate, overflow and resynchronization. |
| A-06 | **HIGH** | Greenfield Memory remains disabled; no persistent writes or database operations are authorized in the current scope. | Current-scope Option C is recorded in the Project Lock. Any future write policy, schema, privacy, retention, audit and recovery scope requires separate Owner decisions and approvals. |
| A-07 | **HIGH** | Terminal fields are validated, but producer authenticity, exact event proof and outcome semantics are not established. | Define trusted evidence and correlation/event/sequence binding; test incorrect, stale, missing and forged-source cases. |
| A-08 | **MEDIUM** | Event telemetry is volatile and bounded; 50 IDs, 10 incomplete cycles and 60-second ACTIVE expiry do not guarantee durable history/restart continuity. | Decide retention, rollover/exhaustion, stream identity, restart and audit semantics; keep exhaustion/staleness explicit. |
| A-09 | **MEDIUM** | UI timeline is capped at 100 events; warning now exists, but history is not complete or durable. | Owner approves display/retention semantics; test ordering, loss, gaps, truncation warning and refresh behavior. |
| A-10 | **MEDIUM** | Legacy tests target a different package; they cannot validate the greenfield implementation. | Keep test discovery and reports scoped to exact greenfield source; do not combine totals across roots. |
| A-11 | **MEDIUM** | No runtime browser/offline evidence; same-origin CSP and absence of network calls in source are static evidence only. | Under separate approval, test supported browsers, disconnected behavior and offline/network isolation without a live bridge unless separately approved. |
| A-12 | **MEDIUM** | Several audit/status documents contain historical pre-correction assertions and conflict with current status. | Maintain dated status/evidence labels; Owner should decide a documentation reconciliation pass. This master draft does not rewrite existing documents. |
| A-13 | **LOW** | Lock filename and internal heading/version metadata differ. | Record and preserve; Owner decides whether any Lock clarification is needed. No alias/copy/edit is made here. |
| A-14 | **LOW** | `COMPLETE_PHASE_2_BLUEPRINT.md` contains a Phase 1 integration trace rather than a Phase 2 blueprint. | Owner resolves document inventory/history; use the separate Phase 2 architecture draft as design input without renaming the existing file. |

## N. Cross-document conflicts and unresolved architecture decisions

1. **Lock persistent writes:** the Owner selected current-scope Option C on 2026-12-07; Memory Persistence stays disabled and Phase 2 proposals remain transient/read-only. A future persistent-write policy still requires a separate, scope-specific Lock-consistent Owner decision.
2. **Phase 2 prerequisite:** master plan says Phase 1 integration and approved claim/evidence contracts; full UI integration is assigned to Phase 6. The separate Phase 2 draft recommends Core contract readiness, not a live UI bridge, but explicitly leaves this for Owner confirmation.
3. **Phase 2 blueprint artifact:** filename/content mismatch described in A-14.
4. **Prototype vs greenfield:** older status describes explicit SQLite persistence, standalone attention and earlier test totals; current greenfield Memory is disabled and the API differs. This is separate code, not a silent migration or implementation reuse permission.
5. **Phase 1 scope:** UI foundation is a parallel Phase 1 workstream; live Core/UI integration and advanced visualization are Phase 6. These are distinct deliverables.
6. **Telemetry duplicate policy and history:** prior drafts differ on ignoring vs rejecting identical duplicate IDs and do not establish complete replay or long-term history. Current greenfield marks duplicates stale; longer-term semantics need Owner decision.
7. **Lock thresholds:** `>95%` retention is strict in the Lock; benchmark dataset, scoring, task aggregation, leakage controls and pass methodology remain open. No benchmark was run.
8. **Project Lock metadata:** internal heading/version differs from the authoritative file path, as described in B.

### Owner decisions needed

- Resolve persistent-write policy and approve any future database path, schema, privacy, retention, audit, backup and recovery scope.
- Decide whether Phase 2 requires formal Phase 1 acceptance and whether “integration” means Core contract readiness or live Core/UI connectivity.
- Approve claim domains, Gujarati annotation vocabulary, provenance trust, source independence, evidence quality and contradiction rules.
- Approve input/data/processing bounds and testable numeric values; do not infer them from telemetry limits.
- Define authenticated approval receipt, actor/role, scope, expiry, revocation and replay protection.
- Decide stream/epoch restart, ID registry, exhaustion/rollover, duplicate, terminal-at-cap, snapshot completeness, handoff and resync semantics.
- Decide UI freshness evidence basis, history truncation/retention and browser/localhost origin policy.
- Approve UI dependencies/toolchain, runner, asset licenses and any browser/server/network testing separately.
- Approve benchmark and `>95%` retention interpretation.
- Reconcile stale and mislabeled documentation without losing history or changing the Lock.

## O. Remaining work roadmap (dependency ordered)

### CRITICAL BLOCKERS

1. **Close Phase 1 acceptance evidence** (depends on all Phase 1 test/contract decisions): independent verification against exact greenfield revision; identify all passed/failed/skipped/not-run tests; obtain Owner acceptance.
2. **Resolve cross-boundary contract and integration design** (needs Owner approval): decide snapshot consistency, Core/UI wire mapping, source trust, terminal evidence, replay, gap and restart behavior. Do not start a bridge before the approval and security boundary.
3. **Resolve write-policy conflict**: keep Memory disabled until Owner establishes a Lock-consistent policy. No schema execution or database operation in the meantime.

### HIGH PRIORITY

4. Approve input, compute, queue, concurrency, retry, retention and privacy bounds; add exact boundary tests.
5. Approve trusted human approval and producer authenticity model before any effectful operation or live external read path.
6. Independently verify Coordinator/telemetry failure propagation, 50/10/60-second exact edges, duplicate/exhaustion semantics and concurrent correlations.
7. Reconcile current vs historical status documents and correct the Phase 2 blueprint inventory under separate documentation approval.

### MEDIUM PRIORITY

8. After integration approval, implement and test the schema adapter, snapshot/subscription handoff and bounded resync.
9. Validate browser static/disconnected modes, accessibility, stale/read-failure behavior, timeline truncation and the read-only surface under approved browser scope.
10. Approve Memory schema, privacy/retention, transaction, audit, backup and restore plan before any persistence implementation.
11. Define evidence/claim matching, source independence and current-revision verification before Phase 3 verification.

### LOW PRIORITY

12. Resolve Lock metadata wording through Owner direction, preserving the original authoritative file.
13. Create a clean document index for canonical vs historical drafts, preserving existing artifacts and dates.

### OPTIONAL FUTURE WORK (not Phase 1 blockers unless Owner says otherwise)

- Phase 2 proposal-only intelligence modules.
- Phase 3 experiment/evidence/verification modules, gated by explicit Safety, human approval and isolation.
- Phase 4 learning/self-correction and retention evaluation.
- Phase 5 consolidation, goal architecture and Body-independent adapter contracts.
- Phase 6 approved telemetry bridge, advanced 3D integration and model assets.
- Phase 7 broad readiness evaluation and release review.

This ordering is a planning recommendation, not an implementation authorization. No Phase 2–7 implementation is authorized by this document.

## P. Acceptance criteria for remaining work

| Work item | Minimum independent acceptance evidence |
|---|---|
| Phase 1 Core | Exact greenfield revision; contracts and seven module tests; negative/boundary/failure cases; safety and persistence-disabled evidence; no false success; approved resource bounds. |
| Telemetry | Stream/epoch/sequence identity; 50/51, 10/11 and 59.999/60-second boundaries; terminal closure; duplicates; gap/exhaustion; restart and concurrency tests. |
| Core–UI contract | Single versioned serialization; required module manifest; correlation/timestamps; complete snapshot semantics; event identity/sequence; explicit stale/unavailable behavior; no untrusted terminal claim. |
| UI read-only/offline | Static/disconnected mode without Core; actual read-only adapter surface; no DB/write/command access; offline result tested in an approved isolated environment; accessibility and failure display. |
| Memory | Separate Owner approval; fresh disposable DB only within approved test scope; explicit path; atomic transaction/rollback; immutable history; no implicit init; backup/recovery evidence. |
| Safety/approval | Unknown/prohibited cases fail closed; authenticated, scoped, unexpired, non-replayed approval where needed; zero executor calls on denied/deferred cases; no policy mutation. |
| Phase 2 | Approved dependency decision; immutable consistent snapshot; all outputs traceable to inputs; questions/inferences/hypotheses/goals remain proposals; no persistence, execution or verified status; exact approved resource-bound tests. |
| Phase 3 | Plan/execution separation; isolation and approval proof; actual outcomes; evidence lineage; contradiction/current-revision tests; no promotion on missing or stale evidence. |
| Phase 4 | Versioned learning/correction proposals; rollback/history tests; approved benchmark protocol and strict `>95%` retention measurement; failures block promotion. |
| Phase 5 | Non-destructive consolidation; bounded goal proposals; body capability/consent boundary; Core remains usable without a Body; no goal-authorized execution. |
| Phase 6 | Approved bridge/origin/auth model; event handoff/replay/restart/gap tests; browser evidence; every visual activity linked to actual source/time; UI remains read-only. |
| Phase 7/release | Retained reproducible evidence for every mandatory gate, residual risks, accepted exceptions, rollback/recovery readiness and explicit Owner release decision. |

## Q. Independent Phase 1 acceptance checklist

- [ ] Project Lock remains the sole authority and has not been edited, copied or aliased.
- [ ] Seven official Core modules and their actual dependencies are independently tested.
- [ ] Core runs without UI, database, network, browser or Body.
- [ ] Memory persistence remains disabled unless separately approved.
- [ ] Unknown/prohibited actions fail closed; no executor or approval bypass exists.
- [ ] Telemetry bounds and edge behavior are independently verified against approved requirements.
- [ ] ModuleStatus/correlation/timestamp and terminal evidence are compatible across Core and UI.
- [ ] Snapshot, sequence, identity, freshness, stale recovery and truncation behavior are verified.
- [ ] UI static/disconnected and read-only behavior is independently validated; browser evidence is separately obtained if required.
- [ ] Existing tests are confirmed to target the current greenfield implementation; legacy totals are excluded.
- [ ] Failures, skips, blocked tests and unavailable evidence are explicitly reported.
- [ ] High-severity issues are resolved or explicitly accepted by the Owner.
- [ ] Owner signs the Phase 1 acceptance decision.

**Current checklist result:** not complete. In particular, live Core–UI integration is absent, browser behavior is untested, numeric limits remain unresolved, and independent acceptance is not evidenced.

## R. Final verdict

### **INSUFFICIENT EVIDENCE**

The source and current status report support a limited greenfield Phase 1 foundation and report 29/29 Python unit tests plus 5/5 UI contract tests passing. This review did not run tests, and those test totals do not establish full Core–UI compatibility, a working live bridge, browser behavior, durable history, authenticated approvals, complete safety assurance or Owner acceptance.

**Already present:** seven greenfield Core module files and shared contracts; bounded text intake; explicit unknown routing; decision-only Safety; disabled Memory; in-process bounded telemetry; static conceptual 3D UI; disconnected read-only UI reader; focused reported test set.

**Incomplete or not proven:** approved input/resource limits; trusted approval and producer identity; complete stream/snapshot handoff and recovery; live Core–UI transport; browser/offline runtime behavior; persistent-memory policy and approved database operation; complete independent acceptance.

**Defects/documentation concerns:** the Phase 2 blueprint filename/content mismatch, Lock internal heading/version metadata discrepancy, and historical status reports that predate current corrections. These are recorded, not silently rewritten.

No phase after Phase 1 should be treated as implementation-ready solely from this draft. Phase 2 design remains proposal-only; wait for explicit Owner decisions and separate implementation and test authorization.

## Reviewed source and document index

The review read the authoritative Lock and relevant project documents/source, including:

- Planning and phase material: `COMPLETE_MASTER_DEVELOPMENT_PLAN.md`, `COMPLETE_PHASE_0_BLUEPRINT.md` through `COMPLETE_PHASE_7_BLUEPRINT.md`, `PHASE_2_ARCHITECTURE_TECHNICAL_DESIGN_DRAFT.md`, `PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md`, `PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md`, `PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md`.
- Architecture and contracts: `FINAL_MASTER_ARCHITECTURE.md`, `FINAL_MODULE_DEPENDENCIES.md`, `FINAL_DATA_FLOW.md`, `FINAL_CONTRACTS_AND_EVENTS.md`, `FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md`, `FINAL_DATABASE_EVOLUTION_PLAN.md`, `database/DATABASE_DESIGN.md`.
- Safety, testing and status: `PROJECT_VISION_AND_SAFETY.md`, `FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md`, `FINAL_DEVELOPMENT_ROADMAP.md`, `FINAL_RISK_REGISTER.md`, `IMPLEMENTATION_STATUS.md`, `PHASE_1_MODULE_BY_MODULE_STATUS.md`, `PHASE_1_REQUIREMENT_AND_ACCEPTANCE_MATRIX.md`, `PHASE_1_OWNER_DECISIONS_REQUIRED.md`, `PHASE_1_CORE_UI_INTEGRATION_TRACE.md`, `PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md`, `PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md`, `RESEARCH_RECONCILIATION.md`, `ARCHITECTURE_DECISION_SUMMARY_GUJARATI.md`.
- Older architecture references: `architecture/MASTER_ARCHITECTURE.md`, `architecture/EVENT_AND_INTERFACE_CONTRACT.md`, `architecture/MODULE_DEPENDENCIES.md`, `roadmap/DEVELOPMENT_ROADMAP.md`, `testing/TESTING_PLAN.md`.
- Greenfield Core: `phase1_greenfield/src/baby_brain/contracts.py` and all seven official module files.
- Greenfield UI: telemetry contracts/reader, app entry and status/timeline/scene sources; `phase1_greenfield/database/schema.sql`.
- Greenfield tests: seven Python unit-test files and `tests/ui/phase1_telemetry_contracts.test.mjs`.
- Legacy boundary: `src/baby_brain/` and six older `tests/test_*.py` files, including the SQLite memory-store implementation/tests; no database was opened.

This document is the only file created for the consolidated master-architecture deliverable. No existing source, test, configuration, database or document was modified; no database, test runner, build, server, browser, dependency installation or network operation was used.
