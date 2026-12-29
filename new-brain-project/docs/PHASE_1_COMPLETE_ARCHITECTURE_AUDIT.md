# Phase 1 Complete Architecture Audit

**STATUS: DRAFT — OWNER REVIEW REQUIRED**  
**Original audit scope:** Read-only architecture and source inspection. No code, database, test, build, server, browser, package, network, or Phase 2 operation was performed during that audit.

## 1. Authority and verdict

The complete `PROJECT_LOCK_Gujarati_Master_v4.md` was read before the audit. It remains unchanged and is the sole Project Lock authority. The Lock's prohibitions on fabricated activity, UI/Core coupling, unapproved SQLite writes, and unapproved operations remain controlling (Lock rules 7 and 10; source locations: [PROJECT_LOCK_Gujarati_Master_v4.md:86-90](../../PROJECT_LOCK_Gujarati_Master_v4.md#L86), [PROJECT_LOCK_Gujarati_Master_v4.md:239-246](../../PROJECT_LOCK_Gujarati_Master_v4.md#L239)).

**Architect verdict: B. READY FOR OWNER REVIEW.** This means these audit findings are ready for human review; it does **not** mean Phase 1 is ready for implementation, accepted, or complete. The follow-up established focused source-matched test evidence, but live Core/UI interoperability, requirement-wide independent verification, several contract decisions, and Owner acceptance remain outstanding.

The findings table records the original source-review evidence; it does not claim that later focused verification was performed during that audit. “Source-observed” means behavior follows from inspected source and is not, by itself, proof under concurrency, process restart, browser suspension, or deployment.

**Follow-up verification — 2026-12-08:** Under separate Owner approval, an Independent Tester ran the seven Phase 1 Python unit-test files (**33/33 passed**) and the pure Node UI contract test (**5/5 passed**). A separate approved browser check verified the static disconnected preview, selected keyboard interactions, responsive widths, forced-colors/reduced-motion behavior, and no browser errors or external requests. These checks cover only their focused cases; they are not requirement-wide Tester acceptance, Core–UI integration, or Phase 1 acceptance. See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for per-file test results and limitations.

## 2. Scope and evidence method

Inspected the full Project Lock; the greenfield Core Python package, UI TypeScript source, UI package/configuration, proposed SQL schema, current Python test files, and relevant Phase 1, telemetry, database, safety, testing, correction, decision, status, and roadmap documents. Read-only source review was used. No database file with a `.db`, `.sqlite`, or `.sqlite3` extension was found in the `new-brain-project` tree; the proposed schema was read as text only.

Evidence classes used throughout:

- **D — Documented:** appears in a draft/spec/report; may not describe source or approved behavior.
- **S — Source-observed:** directly visible in current source; not executed.
- **H — Historical report:** a previous report or conversation claims a result; not independently reproduced here.
- **R — Runtime-verified:** not established by this audit.

The previous `PHASE_1_STATIC_REVIEW_AND_TEST_CASE_PLAN.md` explicitly records an earlier static FAIL and says its cases are not executed. It is planning and historical context, not a current test report. The later v3 contract remains a proposal and states that current source lacks a full event identity ledger and a compatible snapshot handoff ([SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md:18-28](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md#L18)).

## 3. Current architecture inventory

| Component | Actual status from inspected evidence | Dependencies / boundary | Unresolved issues |
|---|---|---|---|
| Greenfield Core package: `phase1_greenfield/src/baby_brain/` | Eight Python source files are present: seven official modules plus shared `contracts.py`. A focused seven-file suite later passed 33/33. | Typed contracts; injected module dependencies. No UI, Body, network, executor, or active persistence path observed. | Runtime evidence is limited to focused tests; broader failure, restart, and integration behavior remains unverified. |
| `perception.py` | Text intake/normalization and observation/error/event output exist; inputs over 10,000 Python characters are rejected before normalization. | Shared contracts and event creation. | Focused normalization and length-boundary tests passed; other resource limits remain unresolved. See [perception.py:38-104](../phase1_greenfield/src/baby_brain/perception.py#L38). |
| `attention.py` | Emits an assessment but deliberately returns routing `UNKNOWN`; no routing score is implemented. | Shared contracts; optional snapshot input is not used as a live memory query. | Focused input-validation and successful-cycle UNKNOWN-route tests passed; no approved routing policy. See [attention.py:26-59](../phase1_greenfield/src/baby_brain/attention.py#L26). |
| `innate_core.py` | Fixed baseline policy and action classification are present. | Policy contracts; injected into Safety Governor. | Focused immutable-policy and unknown-action tests passed; no runtime event emission was observed. |
| `safety_governor.py` | Decision-only ALLOW/DENY/DEFER path; no executor. | Innate Core and shared Safety contracts. | Focused safety input/decision tests passed. `approval_verified` is contract-validated but not consulted by the decision implementation; authenticated approval remains unverified. See [safety_governor.py:37-91](../phase1_greenfield/src/baby_brain/safety_governor.py#L37), [contracts.py:236-261](../phase1_greenfield/src/baby_brain/contracts.py#L236). |
| `memory_foundation.py` | Persistence is explicitly disabled; read/store calls fail explicitly. | Shared contracts only; no database open/create path observed. | Focused disabled-state and explicit read/store failure tests passed; future storage policy, schema, privacy, recovery and write authority remain open. See [memory_foundation.py:24-54](../phase1_greenfield/src/baby_brain/memory_foundation.py#L24). |
| `coordinator.py` | Injects Core services, sequences intake/attention/safety and emits cycle events; no persistent write is performed. | Perception, Attention, policy, Safety, Memory, telemetry. | Focused successful-cycle and dual-failure-preservation tests passed; broader injected-dependency/error paths remain. See [coordinator.py:32-96](../phase1_greenfield/src/baby_brain/coordinator.py#L32), [coordinator.py:168-188](../phase1_greenfield/src/baby_brain/coordinator.py#L168). |
| `event_telemetry.py` | Thread-safe, bounded, in-process telemetry with generated stream/epoch IDs, sequence, duplicate tracking, snapshot and subscription. | Shared Core contracts; monotonic clock. No persistence or network listener. | Focused 50/51-event, duplicate, 10-cycle and 60-second expiry tests passed; restart, replay, trust and contract handoff remain unverified. See [event_telemetry.py:100-129](../phase1_greenfield/src/baby_brain/event_telemetry.py#L100). |
| UI source: `phase1_greenfield/ui/brain-ui/src/` | Static conceptual Three.js visualization, module/status views, timeline, accessible 2D table, status mapping and a reader interface exist. | `three` dependency; reader abstraction defaults to a disconnected reader. No live Core bridge is configured. | Follow-up ran the pure Node UI contract test (5/5); a focused browser check verified the disconnected static view and selected accessibility behaviors. No live integration or formal accessibility audit. See [app.ts:25-28](../phase1_greenfield/ui/brain-ui/src/app.ts#L25), [telemetryReader.ts:12-40](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L12). |
| UI package/tooling | `package.json`, lockfile, TypeScript/Vite config and a `node_modules` directory are present. No install or build was run. | Package manifest names Three.js, TypeScript and Vite. | Documents state dependency/tool approval remains separate; actual approval provenance was not independently established. |
| Proposed database schema | `phase1_greenfield/database/schema.sql` exists as SQL text; no database file was found. Persistence is disabled. | Proposed SQLite schema, foreign keys, evidence and audit tables. | No migration, backup/restore procedure, operational foreign-key setup, or DB tests are implemented/verified. See [schema.sql:1-5](../phase1_greenfield/database/schema.sql#L1), [schema.sql:7-117](../phase1_greenfield/database/schema.sql#L7). |
| Test suite at `new-brain-project/tests/` | Six Python test files exist for the other `src/baby_brain` implementation. | Imports legacy/different APIs such as `SQLiteMemoryStore`, `process_text`, and the earlier contracts. | These are not evidence for the greenfield package; do not reuse them as greenfield tests. |
| `phase1_greenfield/tests/` and UI tests | Seven focused Python test files and a pure Node UI contract test exist and were run in follow-up verification. | Phase 2 tests were excluded; no live integration test was run. | The focused tests do not cover every matrix requirement or full integration behavior. |
| `IMPLEMENTATION_STATUS.md` | Current greenfield status and earlier increment notes are both present. | Current results are in the opening status section; earlier checkpoints are labeled historical. | Do not treat focused test/browser evidence as Owner acceptance. |
| Contract v1 | Not found as a standalone project document in the discovered docs. An earlier user-provided v1 attachment is referenced in later review documents. | Historical proposal only. | Do not assume a v1 file or its contents are current/approved. |
| Contract v2, v3 and ADRs | Present as proposals/review records; v3 explicitly documents unresolved implementation mismatches. | Contracts and stream/duplicate decision drafts. | Not approved or implemented; duplicate, identity, manifest, recovery and trust decisions remain open. |
| Architect/Developer/Tester instructions | `.claude/agents/brain-architect.agent.md`, `brain-developer.agent.md`, and `brain-tester.agent.md` exist. No separate UI agent instruction was found. | Role separation. | Focused Independent Tester execution is complete; requirement-wide Tester review and Owner acceptance remain required. |

## 4. Seven official Core modules

The seven official IDs remain `perception`, `attention`, `innate_core`, `safety_governor`, `memory_foundation`, `coordinator`, and `event_telemetry`. `contracts.py` is shared infrastructure, not an eighth official module.

| Module | What source actually supports | Gaps / readiness |
|---|---|---|
| Perception | Accepts typed text input, validates the envelope/content, normalizes text, and produces observation/event or explicit error. Inputs over 10,000 Python characters are rejected. | Focused normalization/size-bound tests passed; resource limits beyond text length remain open. |
| Attention | Produces a bounded assessment and `UNKNOWN` routing; does not decide truth or implement an attention score. | Approved policy and route behavior intentionally absent; focused validation and UNKNOWN-route tests passed. |
| Innate Core | Supplies immutable baseline policy/classification; unknown action kinds fail closed. | Focused immutability/classification tests passed; no runtime telemetry emission observed. |
| Safety Governor | Makes decisions only; persistence/approval-requiring operations defer and prohibited/unknown actions deny. | No authenticated approval verifier or executor. The `approval_verified` field is validated but ignored by the decision logic. Do not equate field presence or a Safety decision with authorization to perform an external action. |
| Memory Foundation | Reports `DISABLED`; read/store explicitly fail; no database access. | This is the correct Phase 1 boundary, not a persistence capability. Focused disabled-state/failure tests passed. |
| Coordinator | Orchestrates perception/attention and gated persistence requests; it does not persist. Explicit exception path exists. | Focused successful-cycle and dual-failure-preservation tests passed; broader injected-dependency and error paths remain. |
| Event and Telemetry | Assigns identity/sequence, deduplicates IDs, correlates active cycles, expires activity using monotonic time and provides read-only subscription/snapshot methods. | Focused 50/51-ID, duplicate, 10-cycle, and 60-second expiry tests passed; trust, restart/recovery, and full stream-lifecycle semantics remain open. |

## 5. Core–UI contract audit

### 5.1 What aligns in source

- Both sides represent stream, epoch, sequence, seven implemented module IDs, event IDs, correlation IDs and status values.
- UI validation rejects a missing/duplicate implemented ID, unsupported status/version and malformed event structure. The seven official Core IDs are required by `hasCompleteModuleStatuses` ([contracts.ts:175-194](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L175)).
- Manifest/snapshot matching compares their module-ID sets and `implementation_status`; it does not establish operational-status, evidence, correlation, or snapshot atomicity equivalence ([app.ts:545-567](../phase1_greenfield/ui/brain-ui/src/app.ts#L545)).
- Core rejects duplicate event IDs; UI checks stream/epoch, exact next sequence and duplicates received after it initializes ([event_telemetry.py:167-181](../phase1_greenfield/src/baby_brain/event_telemetry.py#L167), [app.ts:433-463](../phase1_greenfield/ui/brain-ui/src/app.ts#L433)).
- UI tracks concurrent cycles by module and correlation; an event for one correlation does not directly delete another correlation's record ([app.ts:241-281](../phase1_greenfield/ui/brain-ui/src/app.ts#L241)).
- Core ACTIVE expiry uses `monotonic()` and `>= 60.0`; snapshot reads do not refresh the original observation time. At expiry the internal status changes to STALE ([event_telemetry.py:131-151](../phase1_greenfield/src/baby_brain/event_telemetry.py#L131)).
- UI uses `performance.now()` and its own wall clock for evidence age; it stops live display on 60-second expiry and invalidates active evidence on page lifecycle/visibility transitions ([app.ts:228-237](../phase1_greenfield/ui/brain-ui/src/app.ts#L228), [app.ts:291-333](../phase1_greenfield/ui/brain-ui/src/app.ts#L291)).
- Static 3D lines/nodes are identified as conceptual rather than activity in the UI text; timeline empty state does not fabricate events. The status table provides a 2D alternative.
- CSS reduced-motion, forced-colors, and increased-contrast rules are separate media blocks, not nested inside one another ([brain.css:252-287](../phase1_greenfield/ui/brain-ui/src/styles/brain.css#L252)).

### 5.2 Blocking incompatibilities and limitations

1. **`ModuleStatus` correlation mismatch remains.** Python `ModuleStatus` has no `correlation_id` field ([contracts.py:283-307](../phase1_greenfield/src/baby_brain/contracts.py#L283)); UI accepts it optionally for most statuses but requires it for `COMPLETED` and `FAILED` ([contracts.ts:197-216](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L197)). A terminal snapshot from Core therefore cannot satisfy the UI validator. Terminal events include correlation, but the Core snapshot status is not tied to that event in the exposed status object.
2. **No usable snapshot-to-stream handoff for nonzero state.** `mountApp` rejects snapshots unless sequence is exactly zero and also rejects snapshots containing ACTIVE/COMPLETED/FAILED ([app.ts:126-140](../phase1_greenfield/ui/brain-ui/src/app.ts#L126)). This is fail-closed, but it prevents connecting to an already-used stream and leaves no replay/resynchronization path. Contract v3's complete identity ledger and atomic S/C/H recovery are not implemented.
3. **No live transport exists.** The default reader returns unavailable, and the Core exposes an in-process interface only; there is no Phase 1 bridge. This honors the Phase 1 boundary but means integration and live telemetry are not demonstrated.
4. **No trusted producer identity/authenticity.** Nonempty IDs and correlation fields are structural validation, not authentication or proof that a producer is the real Core. A future bridge needs an approved trust and origin model.
5. **Terminal evidence is underspecified.** UI can render terminal status from an event with event ID/correlation/timestamp/reason; the event contract has no explicit result/evidence reference or source-authentication proof. The ModuleStatus mismatch further blocks snapshot terminal state. `FAILED` versus a later `COMPLETED` among multiple cycles is not an approved aggregate policy: current selection prioritizes any failed terminal before recency ([app.ts:263-270](../phase1_greenfield/ui/brain-ui/src/app.ts#L263)).
6. **Bounded but silent UI history truncation.** The UI removes the oldest timeline record at 101 events without rendering an explicit truncation/gap warning ([app.ts:364-369](../phase1_greenfield/ui/brain-ui/src/app.ts#L364)). Core's own event deque is capacity-bounded and reports cursor gaps, but replay cannot recover lost history.
7. **Initial missing-telemetry messaging is weak.** When both initial reads return unavailable, the UI exits before changing its initial `STATIC_PREVIEW` banner; status rows say unavailable, but the reader's explicit reason is not surfaced in the banner ([app.ts:112-125](../phase1_greenfield/ui/brain-ui/src/app.ts#L112), [telemetryReader.ts:12-40](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L12)).
8. **Global stale conversion is broader than per-module proof.** On disconnect after live, `staleStatuses` changes every implemented module to STALE regardless of its prior operational status ([app.ts:534-543](../phase1_greenfield/ui/brain-ui/src/app.ts#L534)). This can turn previously UNKNOWN/UNAVAILABLE into STALE and needs a status-preserving, per-evidence rule.

### 5.3 Core resource and lifecycle behavior observed

- 60-second boundary is inclusive: `now - observed >= 60.0`; Core time is monotonic. `read_snapshot()` calls expiry evaluation, but does not refresh the stored activity timestamp.
- The 50th distinct ID is accepted into the stream. Once the set has 50 IDs, `read_snapshot()` and `subscribe()` report UNAVAILABLE; a 51st publish raises `EVENT_ID_LIMIT_REACHED`. IDs are held separately from the capacity-limited event deque, so deque eviction does not free an ID. This is bounded/fail-closed but the usable-final-event versus exhausted-stream semantics need an explicit contract.
- At 10 distinct incomplete correlations, a new 11th ACTIVE correlation raises `INCOMPLETE_CYCLE_LIMIT_REACHED`. Expired correlations continue counting. A matching terminal event is not blocked by the 10-cycle check, but the 50-ID event ceiling still applies. Current source therefore chooses a terminal-close behavior that v3 lists as an Owner decision.
- Each new telemetry object creates new stream/epoch IDs and sequence starts at zero. No persistent restart ledger exists. Foreign cursors return STALE, future cursors UNKNOWN, and a cursor before retained history returns STALE with an explicit gap reason; no replay/resynchronization is implemented.
- `CoreEvent` has a correlation ID; Core `ModuleStatus` does not. Correlation is used internally to remove matching module-cycle records but is not exposed on the status object.

These are source observations only; exact runtime behavior at 49/50/51 events, 9/10/11 cycles, clock boundaries, threading races and restart remains unverified.

## 6. Memory and learning readiness

Phase 1 supports text experience intake, observation normalization, a bounded Attention assessment with routing `UNKNOWN`, safety decision requests, and explicit in-memory telemetry. It does **not** implement persistent Memory, curiosity, hypothesis generation, reasoning, experiments, evidence verification, learning, self-correction, or consolidation. `MemoryFoundation` denies reads/writes. The proposed SQL file does not create/open a database, and no DB file was found by filename search. The schema proposes provenance, experiences, observations, versioned knowledge, evidence, event and audit rows, but it is not an approved or verified storage system.

No claim of “learning”, “verified knowledge”, durable history, backup/recovery, or persistent audit trail is supported by this Phase 1 source. The Owner selected Option C for the current scope: Memory Persistence remains DISABLED, and no persistent write or database operation is authorized. Any future write policy requires a separate, scope-specific Lock-consistent decision, as recorded in the [persistent-write clarification](PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md).

## 7. Safety, Body independence and scope

- Core source imports/injection remain separated from UI and Body; the current UI is a reader abstraction and has no Core mutation or database API.
- No executor or Body adapter is present in the inspected greenfield Core. Safety decisions are not execution approvals.
- The 3D visualization is a conceptual module layout, not biological localization or proof of consciousness. Its connection lines are static explanatory structure.
- No real-world action, sensor, database, or external network use was implemented or performed during this audit.
- Authenticated approver identity, receipt integrity/replay protection, source authenticity, local bridge origin/authentication, retention and backup are not established. These matter before any future effectful or cross-process integration.

## 8. Test and acceptance evidence

The six files under `new-brain-project/tests/` import the earlier `src/baby_brain` API. For example, the coordinator test imports `SQLiteMemoryStore` ([test_coordinator.py:9-19](../tests/test_coordinator.py#L9)), whereas greenfield Memory is disabled. They do not prove behavior of the official greenfield modules. The greenfield project has focused Python tests and a pure Node UI contract test under `phase1_greenfield/tests/`; these were run only in the follow-up verification above, not during the original audit.

No tests were run during the original audit. The follow-up execution results are limited to the exact focused suites listed above; they do not prove full Core/UI interoperability or every matrix requirement.

| Verification level | Audit status |
|---|---|
| A. Source inspection | Performed for the listed current files; observations are static only. |
| B. Unit testing | Not run during the original audit; follow-up focused independent run passed 33/33 Python tests. |
| C. Integration testing | Not run; no live bridge exists. |
| D. Contract testing | Follow-up pure Node UI contract test passed 5/5; Python/TypeScript terminal-status mismatch and handoff gaps remain. |
| E. Failure/boundary testing | Focused boundaries ran in follow-up; race, restart, and broader handoff requirements remain unverified at runtime. |
| F. Security/safety testing | Not run; no authenticated bridge or executor exists; no security certification is implied. |
| G. Independent testing | Follow-up Independent Tester run is focused only; requirement-wide Tester acceptance remains outstanding. |
| H. Final Owner acceptance | Not performed; required. |

## 9. Overall acceptance conditions

Phase 1 cannot be accepted until: Owner resolves relevant contract/write decisions; required Core/UI changes are specifically approved and implemented; tests target only the new greenfield source and are independently executed under separate test approval; all boundary/failure and contract cases pass with retained evidence; documentation and implementation status are reconciled; and the Human Owner accepts the independent report. No Phase 2 work is authorized by this audit.

See the companion [requirement and acceptance matrix](PHASE_1_REQUIREMENT_AND_ACCEPTANCE_MATRIX.md), [issue register](PHASE_1_COMPLETE_ISSUE_REGISTER.md), [remediation and closure plan](PHASE_1_REMEDIATION_AND_CLOSURE_PLAN.md), [Owner decisions](PHASE_1_OWNER_DECISIONS_REQUIRED.md), and [document consistency report](PHASE_1_DOCUMENT_CONSISTENCY_REPORT.md).
