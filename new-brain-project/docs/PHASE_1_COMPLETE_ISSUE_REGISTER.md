# Phase 1 Complete Issue Register

**STATUS: DRAFT — OWNER REVIEW REQUIRED**  
**Authority:** Project Lock v4 is supreme and unchanged. The original findings were based on inspected documents/source; subsequent focused test execution is recorded in the status update below.

Severity describes architectural/readiness impact, not an exploitability assessment. “Proposed correction” is not permission to change source. No source-level finding below is declared fixed by this register.

## Status update after latest Owner-approved Phase 1 correction edits

The findings below preserve the original audit snapshot; their pre-correction descriptions are not a statement of current source. Current source addresses the source-level correlation contract (H01), per-cycle outcome ambiguity (H04/M11), the 50-event/10-cycle lifecycle (M06), timeline truncation and disconnect truthfulness (M01/M02/M03), and the combined Coordinator failure path (M07). An Independent Tester ran the seven Python files (33/33 passed) and the pure Node UI-contract test (5/5 passed) on 2026-12-08. A separate approved browser check verified the static disconnected preview, selected keyboard behavior, responsive widths, forced-colors/reduced-motion behavior, and no browser errors/external requests. These are focused evidence only, not requirement-wide Tester acceptance, Core–UI integration, or Phase 1 acceptance.

Still open or intentionally deferred: complete snapshot/replay handoff and any Core–UI transport (H02), requirement-wide Tester review/acceptance of current runtime evidence (H03), authenticated terminal/source proof (H04/M09), authenticated approval semantics (H05), numeric resource caps beyond the approved Perception text bound (M04), persistence/database work (M08), screen-reader/zoom/contrast and broader accessibility verification (L01), and app mount/disposal lifecycle (L02). The UI remains disconnected by design. Draft cross-phase contract and duplicate-policy documents have not been edited; their duplicate wording conflict remains a documentation reconciliation item.

## HIGH

### P1-H01 — Core/UI terminal status contract is incompatible

- **Location:** [Core contracts.py:283-307](../phase1_greenfield/src/baby_brain/contracts.py#L283); [UI contracts.ts:197-216](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L197); [event_telemetry.py:156-165](../phase1_greenfield/src/baby_brain/event_telemetry.py#L156).
- **Finding:** Core `ModuleStatus` does not expose `correlation_id`; UI requires a non-empty correlation for `COMPLETED`/`FAILED`. Internal event correlation is not linked in the status record.
- **Impact/requirement:** Terminal status cannot be reliably represented/validated across the boundary; undermines evidence traceability.
- **Correction:** Owner-approved versioned contract and explicit event-to-status evidence linkage; do not merely add a UI optional field or infer linkage.
- **Dependencies:** Owner decision on terminal proof and status schema; Core/UI compatibility change approval.
- **Verification:** Contract tests for missing/matching/mismatched IDs and evidence; integration tests against actual producer.
- **Owner approval:** Yes, for contract and implementation scope.

### P1-H02 — Snapshot-to-subscription handoff rejects established streams

- **Location:** [UI app.ts:126-140](../phase1_greenfield/ui/brain-ui/src/app.ts#L126); [Core event_telemetry.py:252-330](../phase1_greenfield/src/baby_brain/event_telemetry.py#L252).
- **Finding:** UI accepts only sequence-zero snapshots and disallows ACTIVE/COMPLETED/FAILED snapshots. Core can create a nonzero snapshot but exposes no complete event-ID ledger or S/C/H replay mechanism. This is fail-closed, not a complete live handoff.
- **Impact/requirement:** Any already-used stream cannot become live through current UI path; missed history cannot be resynchronized. No current live bridge exists.
- **Correction:** Keep Phase 1 disconnected. Before any future live integration, approve authoritative snapshot completeness, stream identity, source trust, event replay/recovery, and phase allocation.
- **Dependencies:** Contract v3 decisions; transport/security; no Phase 2 feature expansion.
- **Verification:** Contract and integration tests for atomic snapshot, interleaving events, gaps, resync, restart and stale behavior.
- **Owner approval:** Yes.

### P1-H03 — No matching independent verification suite/evidence

- **Location:** `new-brain-project/tests/` versus `phase1_greenfield/src/baby_brain/`; no files found under `phase1_greenfield/tests/` or UI source tests.
- **Finding:** Six existing Python tests import the other implementation (e.g. `SQLiteMemoryStore`, legacy contracts). They do not verify greenfield APIs or UI. No tests were run in this audit and no current reproducible independent result was found.
- **Impact/requirement:** Core boundary, UI truthfulness, safety, contracts, limits, and error behavior cannot be accepted based on file presence or historical counts.
- **Correction:** Tester creates/owns source-matched tests after explicit test-scope approval; do not copy old tests. Retain revision, environment, commands, results and failures.
- **Dependencies:** Stable Owner-approved contracts and implementation revision; separate test approval.
- **Verification:** Independent unit, failure, resource-boundary, contract, UI accessibility, integration (only if approved) and safety report.
- **Owner approval:** Yes, for test execution and any test-file creation.

### P1-H04 — Current UI terminal evidence is insufficiently defined

- **Location:** [UI contracts.ts:53-79, 159-216](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L53); [UI app.ts:263-281](../phase1_greenfield/ui/brain-ui/src/app.ts#L263); [Core contracts.py:310-357](../phase1_greenfield/src/baby_brain/contracts.py#L310).
- **Finding:** UI event validation checks structural identifiers, timestamp, status and optional reason but has no explicit result/evidence reference or authenticated producer proof. Terminal aggregate selection prioritizes any FAILED terminal over later COMPLETED terminals.
- **Impact/requirement:** A status may be structurally valid but not prove the actual operation/result; status across concurrent cycles can misrepresent which outcome is current.
- **Correction:** Owner defines evidence/provenance semantics and per-module terminal aggregation; display unknown/incomplete until evidence is linked and validated.
- **Dependencies:** P1-H01 and source authenticity/telemetry contract decisions.
- **Verification:** Missing, forged/mismatched, stale, competing-cycle, failed-then-completed and completed-then-failed cases.
- **Owner approval:** Yes.

### P1-H05 — Safety approval field has no decision effect

- **Location:** [Core contracts.py:236-261](../phase1_greenfield/src/baby_brain/contracts.py#L236); [safety_governor.py:37-91](../phase1_greenfield/src/baby_brain/safety_governor.py#L37).
- **Finding:** `approval_verified` is validated but the decision logic does not consult it. The current module has no executor and approval-required operations defer, so this is not evidence of an active action bypass; it is a contract ambiguity and future safety-readiness gap.
- **Impact/requirement:** Callers may infer that a supplied boolean is trusted/verified when it has no effect; cannot be used as authenticated approval.
- **Correction:** Owner approves a trusted approval receipt/identity contract and semantics; otherwise remove/rename only under an approved contract change and maintain defer behavior for approval-required actions.
- **Dependencies:** Approver identity, scope/policy binding, expiry, revocation and replay decisions.
- **Verification:** Missing, false, forged, expired, wrong-scope, revoked, replayed approval; all unknown conditions fail closed.
- **Owner approval:** Yes.

## MEDIUM

### P1-M01 — UI silently drops timeline history after 100 events

- **Location:** [UI app.ts:364-369](../phase1_greenfield/ui/brain-ui/src/app.ts#L364).
- **Finding:** Oldest events are shifted from the UI timeline with no visible history-truncated or gap marker.
- **Impact/requirement:** Owner can mistake a partial timeline for complete event history; contradicts explicit loss visibility.
- **Correction:** Show truncation/gap state and retained range or avoid claiming complete history.
- **Dependencies:** Approved retention/visible-history wording; does not change Core 50-ID limit.
- **Verification:** Feed >100 events; prove oldest removal is visibly disclosed and ordering/references remain valid.
- **Owner approval:** For any change to retention/UX policy.

### P1-M02 — Disconnect conversion changes unknown/unavailable modules to STALE

- **Location:** [UI app.ts:534-543](../phase1_greenfield/ui/brain-ui/src/app.ts#L534).
- **Finding:** Disconnect maps every implemented module to STALE, including statuses that may have been UNKNOWN/UNAVAILABLE and therefore had no last valid proof.
- **Impact/requirement:** Statuses assert a prior valid state where none may exist.
- **Correction:** Preserve per-module evidence history; only previously valid evidence can become STALE. Otherwise retain UNKNOWN/UNAVAILABLE/INCOMPLETE.
- **Dependencies:** Status precedence and evidence rules.
- **Verification:** Disconnect after each initial status and with mixed module proofs.
- **Owner approval:** Yes, for status semantics.

### P1-M03 — Initial disconnected reason is not surfaced

- **Location:** [UI app.ts:112-125](../phase1_greenfield/ui/brain-ui/src/app.ts#L112); [telemetryReader.ts:12-40](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L12).
- **Finding:** When both startup reads return unavailable, UI keeps its initial STATIC_PREVIEW banner and does not display the reader's reason. Per-module statuses are UNAVAILABLE, so no fake activity occurs.
- **Impact/requirement:** Static preview versus no Core telemetry is not explained clearly to the Owner.
- **Correction:** Surface an explicit Gujarati disconnected/no-telemetry status without describing static preview as live.
- **Dependencies:** UI mode/status wording approval.
- **Verification:** Reader unavailable, invalid, stale, manifest-only and snapshot-only cases.
- **Owner approval:** Not for wording consistent with approved states; yes if changing state semantics.

### P1-M04 — Input and general resource bounds are incomplete

- **Location:** [perception.py:38-104](../phase1_greenfield/src/baby_brain/perception.py#L38); [contracts.py:158-182](../phase1_greenfield/src/baby_brain/contracts.py#L158); [coordinator.py:32-64](../phase1_greenfield/src/baby_brain/coordinator.py#L32).
- **Finding:** No maximum text size, per-cycle work bound, or explicit request-rate/resource policy was found in the inspected intake path.
- **Impact/requirement:** Large inputs can consume unbounded memory/work despite telemetry's event/correlation caps.
- **Correction:** Owner approves bounded input/resource policy; implement explicit validation and errors only after approval.
- **Dependencies:** Privacy/retention and interface requirements.
- **Verification:** Below/at/above bound, malformed and repeated input; prove explicit reject without false success.
- **Owner approval:** Yes.

### P1-M05 — Innate Core and Memory do not emit runtime operation events

- **Location:** [innate_core.py:13-80](../phase1_greenfield/src/baby_brain/innate_core.py#L13); [memory_foundation.py:24-54](../phase1_greenfield/src/baby_brain/memory_foundation.py#L24); static connection caveats in [connections.ts](../phase1_greenfield/ui/brain-ui/src/brain/connections.ts).
- **Finding:** Innate Core is a policy snapshot/classifier and Memory is disabled; neither currently emits a runtime event for its own operation.
- **Impact/requirement:** UI must not imply these have actual runtime activity from static manifest or conceptual connections.
- **Correction:** Keep these as capability/status declarations with explicit evidence limits; decide whether meaningful actual calls need events in approved scope.
- **Dependencies:** Module observability contract and event taxonomy.
- **Verification:** Prove every displayed operational claim has an originating actual event; static/unavailable remains distinct.
- **Owner approval:** Yes if new events/contracts are required.

### P1-M06 — 50-ID and 10-cycle exhaustion semantics need reconciliation

- **Location:** [event_telemetry.py:27-29, 131-140, 178-199, 252-316](../phase1_greenfield/src/baby_brain/event_telemetry.py#L27); [Contract v3:47-59, 82](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md#L47).
- **Finding:** Source accepts the 50th event, then snapshot/subscription report UNAVAILABLE; the 51st publish fails. At 10 correlations, terminal events are still accepted for existing correlations, while expired ones continue counting. Contract v3 identifies lifecycle/terminal semantics as pending Owner decisions.
- **Impact/requirement:** Edge behavior is important for preserving final evidence and recovery; code contains a choice not yet reconciled with proposal.
- **Correction:** Owner approves exact behavior; do not silently change configured limits, evict IDs, or auto-rollover.
- **Dependencies:** Stream lifecycle and terminal-close decision.
- **Verification:** 49/50/51, 9/10/11, expired correlation, terminal at cap, and read/subscribe after exhaustion.
- **Owner approval:** Yes.

### P1-M07 — Coordinator error-reporting failure can mask original failure

- **Location:** [coordinator.py:75-96](../phase1_greenfield/src/baby_brain/coordinator.py#L75).
- **Finding:** When normal failure reporting also fails to publish telemetry, a new RuntimeError is raised from the telemetry exception. This is explicit, not success-shaped, but the original failure may become harder to identify.
- **Impact/requirement:** Diagnostic cause/traceability and recovery may be lost at precisely the failure boundary.
- **Correction:** Define a structured combined failure preserving both primary operation and telemetry failure; no broad catch or silent fallback.
- **Dependencies:** Error contract and coordinator test design.
- **Verification:** Force both primary stage and error telemetry to fail; assert both causes remain explicit and no success event appears.
- **Owner approval:** Required for contract/source changes.

### P1-M08 — Database recovery and operational safeguards are design-only

- **Location:** [schema.sql:1-5, 7-117, 129-165](../phase1_greenfield/database/schema.sql#L1); [DATABASE_DESIGN.md](../database/DATABASE_DESIGN.md); Phase 1 Core spec § database decisions.
- **Finding:** SQL proposes tables and append-only triggers for selected tables; it is not executed. It explicitly requires future connections to enable foreign keys. No backup/restore implementation or recovery evidence exists.
- **Impact/requirement:** Schema presence cannot prove integrity, transaction boundaries, backup or recoverability.
- **Correction:** Keep persistence disabled. Before any approved DB work, reconcile schema, foreign-key setup, mutable-table audit policy, journal mode, backup/restore and privacy.
- **Dependencies:** Lock write decision, schema/data policy and dedicated DB approval.
- **Verification:** Isolated approved migration, integrity checks, transaction failure and restore tests.
- **Owner approval:** Yes for every DB operation.

### P1-M09 — Source authenticity, event durability and trust are absent

- **Location:** Core event contracts [contracts.py:310-357](../phase1_greenfield/src/baby_brain/contracts.py#L310); Core in-memory telemetry [event_telemetry.py:1, 100-129](../phase1_greenfield/src/baby_brain/event_telemetry.py#L1); UI reader [telemetryReader.ts](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts).
- **Finding:** Current design is local in-process and nonpersistent. IDs/fields are not cryptographically authenticated. This matches the no-bridge Phase 1 boundary, but is insufficient for future live remote/cross-process claims.
- **Impact/requirement:** A structurally valid event alone does not establish trusted provenance, durable history or origin.
- **Correction:** No transport until Owner-approved threat model, local origin/authentication, integrity and retention design.
- **Dependencies:** Phase 6 integration approval and contract v3 decisions.
- **Verification:** Independent security/safety review and tampering/replay/origin tests under explicit scope.
- **Owner approval:** Yes.

### P1-M10 — Historical test/implementation status is easy to misattribute

- **Location:** [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md); earlier `src/baby_brain/` and `tests/`; greenfield `phase1_greenfield/`.
- **Finding:** Two different code roots and APIs coexist. Existing tests target the earlier persistence-enabled design while greenfield Memory is disabled. Historical status mentions implementation/test counts that do not prove the current root.
- **Impact/requirement:** Could falsely claim persistence, capability, passing tests or acceptance for the greenfield build.
- **Correction:** Reconcile status docs by exact root/revision; tag historical results and current greenfield evidence separately.
- **Dependencies:** Document consistency review and independent Tester report.
- **Verification:** Every status assertion links to source path/revision and retained test evidence.
- **Owner approval:** Documentation reconciliation approval.

### P1-M11 — UI event terminal aggregate policy can select an older failure

- **Location:** [UI app.ts:263-270](../phase1_greenfield/ui/brain-ui/src/app.ts#L263).
- **Finding:** If any cycle failed, the current status chooses the newest failure even if a later completed cycle exists.
- **Impact/requirement:** Module-level status may not represent the most recent cycle or a multi-cycle aggregate.
- **Correction:** Owner decides per-cycle badges versus module aggregate and failure/completion precedence; do not collapse distinct cycles without approved semantics.
- **Dependencies:** Terminal evidence and cycle-completeness decisions.
- **Verification:** Concurrent, out-of-order, failed-then-completed and completed-then-failed fixtures.
- **Owner approval:** Yes.

## LOW / INFORMATIONAL

### P1-L01 — Browser/visual/accessibility verification is partial

- **Location:** `phase1_greenfield/ui/brain-ui/src/`; [UI spec](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md).
- **Finding:** Static browser rendering, semantic status/table structure, keyboard selection, responsive widths, forced-colors focus/borders, and reduced-motion behavior were checked. No screen-reader, zoom, measured contrast, or formal accessibility audit was performed.
- **Correction/verification:** Broader accessibility checks remain subject to explicit approval; do not treat this focused browser pass as certification.
- **Owner approval:** Yes for browser/test execution.

### P1-L02 — UI component cleanup lifecycle is not exposed to caller

- **Location:** [brainScene.ts:12-22, 185-214](../phase1_greenfield/ui/brain-ui/src/brain/brainScene.ts#L12); [app.ts:25-30](../phase1_greenfield/ui/brain-ui/src/app.ts#L25).
- **Finding:** Scene returns a `dispose` function, but `mountApp` does not retain or expose it. Repeated mounting could leave resources/listeners active.
- **Correction/verification:** Define app lifecycle only if remounting is in approved use; test mount/unmount/remount and renderer disposal.
- **Owner approval:** Required for source change.

### P1-I01 — Earlier C1/M1–M5 status is not a blanket PASS

- C1's seven implemented ID requirement appears in current UI source; planned module entries remain optional consistent with Contract v3's proposal, but no test ran.
- M1 has per-module/per-correlation records in source, but terminal aggregate policy remains unsettled.
- M2 rejects repeated IDs and noncontiguous sequence after a sequence-zero start; it does not implement full snapshot-ledger/replay handoff.
- M3 forced-colors and reduced-motion behavior were separately emulated in the browser; measured contrast and assistive-technology behavior remain unverified.
- M4 remains unresolved because Core `ModuleStatus` lacks correlation and terminal evidence semantics are incomplete.
- M5 source includes separate UI clocks, a 60-second threshold and page lifecycle invalidation; freshness expiry/recovery behavior was not exercised in the browser.

The prior correction report's own warnings about empty/partial manifests, incomplete history and `ModuleStatus.correlation_id` remain useful historical context; current source only statically narrows some gaps. No prior report is treated as proof of this revision.

## No confirmed Critical vulnerability

This architecture audit did not execute attacks or conduct a penetration test. No `CRITICAL` exploit finding is asserted. The absence of a live bridge and executor is a current safety boundary, not proof that future integrations are safe. The HIGH findings above block implementation readiness and any Phase 1 acceptance.
