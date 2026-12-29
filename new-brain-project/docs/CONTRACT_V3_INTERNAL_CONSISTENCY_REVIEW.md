# Contract v3 — Internal Consistency Review

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04  
**Authority:** Project Lock v4 is supreme and unchanged. Documentation-only review; no runtime validation or implementation.

## 1. Documents reviewed

This review covers:

- [Contract v3](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md)
- [Stream Lifecycle Decision Record](TELEMETRY_STREAM_LIFECYCLE_DECISION_RECORD.md)
- [Duplicate Event Policy Decision Record](DUPLICATE_EVENT_POLICY_DECISION_RECORD.md)
- [Persistent-Write Clarification](PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md)
- Existing [ADR D1–D7](ARCHITECTURE_DECISION_RECORDS_TELEMETRY_v1.md), [Contract v2](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v2.md), [Project Lock and Blueprint Consistency Review](PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md) and [Gujarati summary](ARCHITECTURE_DECISION_SUMMARY_GUJARATI.md).

Relevant authority/source documents were read: [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md), [Architect instructions](../../.claude/agents/brain-architect.agent.md), [Architecture Correction Blueprint](ARCHITECTURE_CORRECTION_BLUEPRINT.md), [Final Contracts and Events](FINAL_CONTRACTS_AND_EVENTS.md), [Event and Interface Contract](../architecture/EVENT_AND_INTERFACE_CONTRACT.md), [Phase 1 Core specification](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md), [Phase 1 UI specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md), [Safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md), [Testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md), [Roadmap](FINAL_DEVELOPMENT_ROADMAP.md), [Research Reconciliation](RESEARCH_RECONCILIATION.md), [STEP 3.5 report](STEP_3_5_AND_PHASE_1_MINIMAL_CORRECTION_REPORT.md), [Implementation Status](IMPLEMENTATION_STATUS.md), and current [Core contracts](../phase1_greenfield/src/baby_brain/contracts.py), [Core telemetry](../phase1_greenfield/src/baby_brain/event_telemetry.py), [UI contracts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts), [UI handoff gate](../phase1_greenfield/ui/brain-ui/src/app.ts).

**Availability:** all named project sources were found/read. Owner v1 and the Four Critical Design Decisions v1 were provided as read-only conversation attachments and read. No standalone project Tester audit report was found in the named project docs; the prior audit and independent Tester outcomes are recorded in conversation only. No external source or network used.

## 2. Twelve-point consistency gate

| Check | Result |
|---|---|
| 1. Stream lifecycle vs 50 IDs | **Consistent as proposal:** one stream stops at 50; no silent eviction, epoch reset or auto-rollover. Future B successor requires Owner authorization; it does not reset or enlarge an existing stream. |
| 2. Duplicate policy vs overlap | **Consistent as proposal:** only one subscribed representation of an event already in snapshot ledger through C is legitimate overlap. An actual repeated delivery causes no second application and explicit error/resync. |
| 3. Stream vs epoch identity | **Consistent as proposal:** Stream is lifecycle; Epoch is generation within it; event ID budget is stream-wide, sequence epoch-scoped. |
| 4. Cross-Stream duplicate claim | **No unsupported claim:** no global registry is authorized; relation is NOT VERIFIABLE after identity/history loss. New Stream does not prove uniqueness. |
| 5. Source authentication | **No unsupported claim:** nonempty IDs/source fields do not authenticate; no cryptographic infrastructure chosen. Trust remains NOT IMPLEMENTED / HUMAN DECISION REQUIRED. |
| 6. S/C/H recovery | **Consistent with stated conditions:** S registration cut, C atomic snapshot `>=S`, H trusted high-water `>=C`; overlap `S+1..C` compared to complete ledger, then apply contiguous `C+1..H`; H=C is no new event and cannot restore ACTIVE. If producer cannot supply guarantees, fail closed. |
| 7. Memory Persistence | **Preserved:** DISABLED; no DB, global identity registry, replay storage or persistent event outbox. |
| 8. Phase 1 scope | **Preserved:** no bridge, database, new runtime, background worker, Body, or Phase 2 authorization. The future handoff remains a design proposal. |
| 9. Implementation claims | **No claims:** current source limitations expressly described; contract v3 behavior is documented/proposed, not implemented. |
| 10. Test claims | **No new testing claims:** existing Tester results are scoped historical reports; v3 acceptance items are future tests, not run. |
| 11. D1–D7 traceability | **Preserved, not decided:** D1 cycle retention → v3 §4.2; D2 terminal proof → §6; D3 manifest → §4.1; D4 completeness → §4.3; D5 recovery → §7; D6 duplicate/retention → §5 and duplicate ADR; D7 state precedence → §8. All remain owner decisions. |
| 12. Owner decisions | **Explicitly open:** listed in §4 below. No internal ADR recommendation is represented as Owner approval. |

## 3. Cross-document alignment and conflicts

1. **Project Lock persistent-write scope:** Part 10 requires approval for SQLite writes, while a later brain-inspired section describes routine bounded learning writes. The Owner selected Option C for the current scope; the Lock records Memory Persistence as DISABLED, and [the clarification record](PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md) documents that decision. No persistent write or database operation is authorized in the current scope. A future write policy remains **OPEN — HUMAN DECISION REQUIRED** and requires a separate, scope-specific Lock-consistent decision.
2. **Duplicate compatibility:** `FINAL_CONTRACTS_AND_EVENTS.md` R02 allows ignoring/deduplicating identical IDs; prior UI correction requires duplicate rejection. v3 recommends protocol error/resync for an actual duplicate while exempting genuine snapshot-buffer overlap. Owner decision required; older document not changed.
3. **Current code mismatch:** Core snapshot lacks the proposed identity ledger and ModuleStatus correlation; UI refuses nonzero snapshot sequence and terminal/active snapshot handoff. v3 is not compatible with current runtime as-is, and no source change is authorized.
4. **Phase boundary:** Phase 1 Core/UI specs reserve full live integration/recovery to Phase 6. v3 does not change phase allocation; implementation remains separately gated.
5. **Historical status:** `IMPLEMENTATION_STATUS.md` documents prior prototype/storage; it is not evidence that the greenfield v3 contract exists. Research reports, blueprints and “Approval: YES” entries do not approve implementation.

## 4. Unresolved decisions

**HUMAN DECISION REQUIRED** (future policy and other open architecture choices; current-scope persistence is already decided as disabled):

- Stream lifecycle: A-only, or B future with exact authority, ID creation, scope and resource policy.
- Whether cross-Stream duplicate detection is a requirement; if so, approve separate mechanism and privacy/retention boundary.
- Duplicate policy for actual identical retransmissions (explicit error/resync vs independently verified ignore); preserve the buffer-overlap exception.
- Trusted producer identity, authenticity, integrity, authorization and transport; no cryptographic choice is made.
- Snapshot ledger semantics, atomic completeness guarantee, manifest authority/version and schema migration.
- Clock-skew tolerance, evidence privacy, retention and deletion.
- Buffer copy/byte bound and recovery phase/bridge allocation.
- Core behavior when the 10 incomplete-cycle cap is reached, including terminal close behavior.
- Any future persistent-write policy (current-scope persistence is already decided as disabled).

## 5. Final quality status

All five new documents must remain **DRAFT — NOT APPROVED**. The design is internally consistent subject to the explicit choices above; it is not an approved final contract and does not close audit findings or establish Phase 1 acceptance.

Project Lock v4 and all pre-existing project documents/source files remain untouched by the v3 documentation task. No database, tests, builds, servers, browsers, dependencies, external API or runtime were used. This is a static document consistency review, not a security certification or interoperability test.
