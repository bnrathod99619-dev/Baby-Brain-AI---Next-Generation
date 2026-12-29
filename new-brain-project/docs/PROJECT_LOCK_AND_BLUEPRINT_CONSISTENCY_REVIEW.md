# Project Lock and Blueprint Consistency Review

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04. Documentation-only analysis; no implementation or runtime verification. [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md) is the sole supreme lock, despite its internal historical `PROJECT_LOCK.md` heading. The Owner expressly selected this file; no copy or rename is proposed.

## 1. Sources and traceability

| Source / section checked | Finding / scope |
|---|---|
| Lock §§1.2–1.3, rule 5, brain-inspired communication | One universal Core, multiple Bodies, modular responsibilities and bounded messaging; v2 §§3, 9. |
| Lock rules 4, 6–7; §§8–10, 13 | Safety and human approval, evidence/history, actual UI and separation, data protection and decision history; v2 §§3–10. |
| [Architect instructions](../../.claude/agents/brain-architect.agent.md) §§2–3, 7–9 | Proposed subordinate rules: actual telemetry, observable modules, no fake activity, Core/UI/Body separation and approval gates. |
| [Architecture Correction Blueprint](ARCHITECTURE_CORRECTION_BLUEPRINT.md) H06, M05, §§5–10 | Snapshot/stream checkpoint, loss, source evidence, read-only boundary, unresolved trust/durability and separate approvals. Blueprint itself is draft; its internal `Approval: YES` language is not blanket approval of this new v2. |
| [Final Contracts and Events](FINAL_CONTRACTS_AND_EVENTS.md) Event envelope, Delivery, R02 | Contiguous stream sequence, S/C/H handoff, version validation, no-event ≠ IDLE; its threshold and retention decisions are historical open draft statements. |
| [Historical Event and Interface Contract](../architecture/EVENT_AND_INTERFACE_CONTRACT.md) §§1–4 | Historical envelope expressly superseded/incomplete; do not mistake it for v2 implementation. |
| [Core](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md) §§2–5, 7–9 and [UI](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md) §§2, 5–6, 8–10 | Greenfield, isolated Core, read-only static UI, no Phase 1 bridge, independent acceptance and separate approvals. |
| [Master Phase 0–7 Blueprint](MASTER_ARCHITECTURE_BLUEPRINT_PHASE_0_TO_7.md) authority, B, B2, M–P | Handoff and limits, current-foundation/historical status distinction, future controlled communication, Phase 6 integration and independent phase gate. Several old decision/audit statements predate later Owner approvals. |
| [Safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md), [Testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md), [Roadmap](FINAL_DEVELOPMENT_ROADMAP.md) | Unknown approval/risk fails closed; H06 race/restart/duplicate cases are future requirements; code, test, database and phase gates separate. |
| [Research Reconciliation](RESEARCH_RECONCILIATION.md), [STEP 3.5 Report](STEP_3_5_AND_PHASE_1_MINIMAL_CORRECTION_REPORT.md) | Volatile events are not durable audit; raw-history/pruning, DB design and write policy need Owner reconciliation; no replay/durability inferred. |
| [Implementation Status](IMPLEMENTATION_STATUS.md) | Historical prototype and reported tests; not evidence that greenfield persistence, attention or UI have those behaviors. Master Blueprint authority item 5 explicitly makes this distinction. |
| Owner-provided Shared Core–UI Contract v1 and attached Four Critical Design Decisions v1 | Conversation/attachment source fully read; D1–D7 were explicitly pending. Neither is an approved on-disk contract; attachment is a read-only snapshot. |
| Earlier conversation: independent Tester reports and later Owner decisions | 17 UI isolated cases and 16 Core + 6 UI contract cases reported passing in scoped runs, with terminal correlation warning; no full Phase 1 verdict. Later Owner explicitly approved UI 60 seconds/tab policy, the seven IDs and 50/10/60 bounds. These reports are conversational, not independently rerun in this review. |

## 2. Preserved decisions and duplicates

| Decision / overlapping sources | Treatment in v2 |
|---|---|
| Core monotonic 60 seconds, 50 IDs per stream, 10 incomplete correlations, explicit bounded fail-closed overflow | Preserved exactly; ACTIVE snapshot reads do not refresh Core. Exact terminal-close-at-cap semantics remain human decision, not a changed limit. |
| UI 60 seconds and suspended-tab resume; separate clocks; new valid evidence restores ACTIVE | Later Owner decision preserved; v2 conservatively requires a new actual event after invalidation, which is an **unapproved recommendation** on evidence semantics. |
| Seven implemented IDs; Memory DISABLED; Attention routing UNKNOWN | Preserved; seven known planned entries are proposed optional `NOT_IMPLEMENTED`, not new implemented modules. |
| Lock rule 7, Architect instructions §3, Blueprint H06 and v1 all require truthful telemetry and no invented activity | Duplicate requirements reinforce each other; one evidence-backed rule in v2 §§3–8, not a new implementation claim. |
| Blueprint H06, Final Contracts R02 and v1 repeat stream/epoch/sequence and recovery | v2 proposes S/C/H coverage and explicit fail-closed conditions, subject to Owner approval; no promise that current reader supplies them. |
| Lock §1.2, Architect §2 and Master Blueprint B/I require a Core independent of Body/UI | v2 preserves separation; future Body provenance is optional, separately approved and non-authorizing. |

## 3. Conflicts and ambiguities

1. **HUMAN DECISION REQUIRED — PROJECT LOCK CONFLICT (persistent-write scope):** Lock Part 10 requires approval for SQLite writes, while its later brain-inspired development section describes bounded routine learning writes. These clauses need human reconciliation. This contract does not decide the conflict: Phase 1 persistence stays DISABLED and no database operations are authorized. Sources: Lock Part 10 and later “વિકાસ, શીખવાની પ્રક્રિયા અને માનવીની મંજૂરી”; [Safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) Approval categories.
2. **Historical policy drift:** Master Blueprint authority says UI freshness unapproved; Final Contracts Delivery says threshold open. Later Owner explicitly decided 60 seconds and suspended-tab resume. Preserve the later scoped decision without treating either entire draft as approved; cross-document status reconciliation remains **HUMAN DECISION REQUIRED**.
3. **Duplicate behavior:** Final Contracts R02 proposes ignoring a verified identical duplicate; the earlier approved UI correction and Tester report require duplicate rejection. v2 recommends strict rejection and STALE even for identical retries. This is an explicit **HUMAN DECISION REQUIRED** on compatibility, not a claim the older document was changed.
4. **Prototype versus greenfield:** Implementation Status reports prototype SQLite persistence, standalone attention and absent UI, while current greenfield scope records disabled persistence/UNKNOWN attention and a UI foundation. Different roots/evidence, not a reason to reuse the prototype or import its claims. See Master Blueprint authority item 5.
5. **Current Core/UI schema incompatibility:** Core ModuleStatus lacks correlation while the UI terminal validator demands it; the current live gate also rejects nonzero snapshots. Fail-closed limits a false claim but does not establish interoperable terminal snapshot or history. This is an unresolved implementation gap, not fixed by a document.
6. **Phase boundary:** Phase 1 specs reserve full live bridge/integration and anatomical visualization for Phase 6; v2 handoff is future design. A research Decision Log mentions a future local read-only bridge; neither source authorizes implementation or changes phase allocation. Any actual conflict on phase requires Owner reconciliation.

## 4. Missing requirements addressed as proposals, not closed audit findings

| Gap / source | v2 proposal | Remaining limitation |
|---|---|---|
| D1 concurrent module/cycle status; Owner v1 §1 and H06 | Separate `(correlation_id,module_id)` records; retain unfinished ACTIVE/EXPIRED and bounded evidence-backed terminal entries. | Core enumeration and terminal-close semantics not approved or verified. |
| D2 terminal proof; v1 §2, independent warning | Full actual event, exact linkage and checkpoint/source validation. | Schema does not authenticate source or prove execution; trust boundary and Core change not approved. |
| D3/D4 missing manifest and completeness rules; v1 §3, audit C1 | Seven required implemented IDs, known planned optional; separate completeness/consistency/freshness. | Manifest version, trusted producer and coverage guarantees require Owner decision. |
| D5/D6 race, event loss, duplicates; H06/R02, audit M2/M5 | Discard uncertain buffer and bounded register-first S/C/H coverage; require a complete source-attested stream ID ledger in each snapshot, then strict duplicate fail-closed. | Current Core snapshot has no complete ledger; trusted source and subscription coverage are needed; no bridge/replay implemented; D6 duplicate policy conflict remains. |
| D7 precedence; v1 §6, audit M1/M4/M5 | Separate dimensions and deterministic UI label; actual failure badge alongside ACTIVE. | Owner must approve presentation and fresh-evidence semantics. |
| Long-term Signal Journey/history; Lock rule 7 and Owner direction | Correlation/source evidence supports future design, UI stays read-only. | Full journey/complete durable history not provable with volatile bounded records; separate policy and approval needed. |

“Resolved” here means **resolved at recommendation/draft-design level only**. C1/M1–M5 were previously given a narrow independent PASS WITH WARNINGS, not full interoperability or Phase 1 acceptance. No audit finding is declared closed by these documents.

## 5. Internal consistency quality gate

Read [Contract v2](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v2.md), [ADRs](ARCHITECTURE_DECISION_RECORDS_TELEMETRY_v1.md) and [Gujarati summary](ARCHITECTURE_DECISION_SUMMARY_GUJARATI.md) as one draft: all preserve 10 distinct unfinished correlations including expired, 50 tracked IDs per stream, strict duplicate stale recommendation, independent Core/UI clocks, mandatory terminal event evidence, separate completeness/consistency/freshness, buffered checkpoint recovery and Owner approval. The detailed contract and ADRs additionally require the complete bounded identity ledger and S/C/H handoff. Full history and live bridge are not asserted. Cross-document wording is a documentation review, not runtime proof. The project Lock and all pre-existing project files were not edited for this task.

## 6. Outstanding decisions and gates

D1–D7 each have a recommendation but remain **HUMAN DECISION REQUIRED / NOT APPROVED**. Additionally: trusted producer identity/origin/authentication and privacy; exact event/schema migration and wire encoding; resource/buffer capacity and retry policy; Phase 1 versus future phase allocation and bridge transport; full history/durability and retention; Core overflow terminal-close semantics; persistent-write Lock conflict above; Phase 1 independent integration/browser acceptance and owner gate. Owner approval of documentation does not approve any code, DB/schema, server, browser, dependency, test or Phase 2. No existing implementation status is changed.
