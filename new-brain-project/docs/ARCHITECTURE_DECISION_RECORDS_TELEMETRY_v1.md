# Architecture Decision Records — Telemetry v1

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04. Owner approval is required for each recommendation; no implementation or test is authorized. Each recommendation is an inference from [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md) rules 5–7, parts 8–10 and 13, [Blueprint H06](ARCHITECTURE_CORRECTION_BLUEPRINT.md), Owner-supplied v1 proposal and applicable later Phase 1 decisions, not a newly approved rule. Details and common Core/Memory/Telemetry/Body/UI effects are in [Contract v2 §§2–10](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v2.md).

**Evidence categories:** EXISTING AND VERIFIED = previously scoped Tester observations, not a new run; DOCUMENTED BUT NOT IMPLEMENTED = design without proof of implementation; PROPOSED DESIGN = recommendations here; NOT VERIFIED = integration/production/phase acceptance without evidence; HUMAN DECISION REQUIRED = Owner must decide. [Consistency Review](PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md) identifies source conflicts and historical prototype status.

## D1 — Cycle representation and retention

**Problem:** a module-level latest status can overwrite a different active correlation; expiration must not imply completion. Existing 10 incomplete correlations is a stream-wide technical limit, not a brain intelligence limit.

**Options / trade-offs:** (A) latest status per module is compact but loses concurrency; (B) only active cycles is smaller but hides expired/incomplete work and terminal proof; (C) separate module records plus all active and expired incomplete cycle-module records and bounded retained terminal records costs space but preserves identity.

**Recommendation — C, PROPOSED:** key cycle records by `(correlation_id, module_id)`; a correlation can cover multiple modules. Count distinct unfinished correlation IDs globally, including expired, at most 10. Expiry is STALE/EXPIRED, not terminal. Include terminal records only with retained full evidence, disclose `RETAINED_ONLY`; no complete-history claim. Do not evict needed evidence silently; fail closed at the existing stream budget. Active plus failed shows ACTIVE with a separate failure badge. See contract §§4.2, 5, 8.

**Dependencies/impact:** Core and Telemetry need an atomic bounded ledger; Memory stays DISABLED; Body identity is future only; UI displays separate cycles. Validation: A/B concurrent, shared correlation across modules, expiry, 10/11 and retained terminal proof. Missing records/overflow → INCOMPLETE/explicit error, not completion. **HUMAN DECISION REQUIRED:** approve lifecycle/retention, including terminal-close behavior at the Core limit.

## D2 — Terminal evidence

**Problem:** status text and a nonempty ID cannot prove a particular actual operation completed or failed; current Core `ModuleStatus` omits correlation and current UI expects it.

**Options / trade-offs:** (A) status only is simple but unverifiable; (B) ID reference alone is compact but fails if event is unavailable or untrusted; (C) embed a full actual event and validate linkage, increasing bounded payload and requiring source trust.

**Recommendation — C, PROPOSED:** embed actual terminal event with schema, event/stream/epoch/sequence, correlation, module, UTC timestamp and terminal status; check identity, source binding and `sequence <= checkpoint` for snapshot, or expected sequence live. Verify source-to-operation semantics; no claim that the fields alone establish authenticity or result truth. Missing/mismatched proof → UNKNOWN terminal claim, live identity inconsistency → STALE; explicit error. Duplicate/conflict policy D6. See contract §5.

**Dependencies/impact:** Core/Telemetry produce actual trusted event evidence; Memory no writes; Body can supply only separately authorized future context; UI validates and displays per cycle. Validation: missing evidence, wrong event/correlation/module/stream/epoch/sequence/time, untrusted origin, unavailable evidence and actual result linkage. **HUMAN DECISION REQUIRED:** evidence shape, trust/authentication and whether alternatives are permitted; current Core edit remains prohibited absent separate approval.

## D3 — Authoritative manifest

**Problem:** two mutually incomplete sets can match; planned capabilities must not appear implemented.

**Options / trade-offs:** (A) UI-local guessed catalog risks drift; (B) unversioned Core list lacks stable agreement; (C) Core-owned versioned manifest with a fixed implemented set and explicit known planned entries provides validation but needs controlled evolution.

**Recommendation — C, PROPOSED:** require all seven Owner-approved implemented IDs, unique and correctly marked. Permit the seven known planned IDs only as `NOT_IMPLEMENTED`; reject unknown extra IDs, duplicates and incorrect statuses. Exactly one module record per provided manifest entry. The UI shell is not a Core module. See contract §4.1.

**Dependencies/impact:** Core and Telemetry provide a source-bound manifest; UI validates; Memory and Body remain disabled/not implemented rather than inferred from a missing entry. Validation: empty/missing/extra/duplicate/set mismatch and forbidden ACTIVE. **HUMAN DECISION REQUIRED:** actual authoritative version, provenance and whether planned entries must always be present. The seven implemented IDs are already decided and are not reopened.

## D4 — Snapshot completeness

**Problem:** fresh records can omit modules/cycles; a producer assertion alone cannot prove absence of omissions.

**Options / trade-offs:** (A) one boolean conflates distinct failure modes; (B) validate individual dimensions and require trusted atomic enumeration; (C) accept partial data as complete creates false activity.

**Recommendation — B, PROPOSED:** independently expose/check module completeness, unfinished-cycle completeness, checkpoint consistency and freshness. A COMPLETE cycle set contains all active and expired unfinished pairs at N and all advertised retained terminal evidence; terminal history is explicitly `RETAINED_ONLY`, not complete history. Reject duplicates, unknown IDs, missing identities, untrusted source and inconsistent checkpoints. Structural checks plus a trusted producer guarantee are prerequisites; a flag/count alone does not prove completeness.

**Dependencies/impact:** Core/Telemetry must guarantee atomic source enumeration; UI derives labels without mutating Core; Memory and Body have no new authority. Validation: fresh/incomplete, complete/stale, omitted cycle, duplicate pair, event beyond N and missing trusted guarantee. **HUMAN DECISION REQUIRED:** formal producer guarantee and whether this scope is adopted.

## D5 — Buffered events and resynchronization

**Problem:** a gap or snapshot–subscription race can hide actual events and make a state appear current.

**Options / trade-offs:** (A) snapshot then subscribe without coverage can lose events; (B) keep uncertain old buffer risks replaying invalid events; (C) discard uncertain buffer, register first and use a newly bounded buffer with atomic S/C/H proof is safer but may remain unavailable without coverage.

**Recommendation — C, PROPOSED:** invalidate and discard uncertain buffer; on separately authorized read, register subscription at S, acquire same-epoch atomic snapshot C >= S, validate Core-confirmed H >= C, then apply contiguous `C+1..H` exactly once, continuing H+1. H=C is valid empty coverage but is not new activity. Failure/gap/overflow/mismatch → STALE then UNKNOWN/UNAVAILABLE as appropriate. No assumed replay storage; no unbounded retry or background worker. See contract §7.

**Dependencies/impact:** source-bound atomic registration, checkpoint and high-water guarantee owned by Core/Telemetry; UI is read-only; Memory and Body untouched. Validate race, H=C, event during capture, gap, out-of-order, changed epoch, overflow and unavailable coverage. **HUMAN DECISION REQUIRED:** coverage protocol, resource bound, producer trust and phase/transport; no current bridge is implied.

## D6 — Deduplication and evidence retention

**Problem:** duplicates, conflicts, lost history and bounded ID capacity can invalidate a claimed unique event or terminal proof.

**Options / trade-offs:** (A) evict old IDs silently is cheap but loses duplicate detection; (B) ignore proven identical retry avoids disconnect but differs from the current correction; (C) reject every duplicate, mark STALE, recover, and retain IDs within a bounded stream lifetime is conservative but reduces availability.

**Recommendation — C, PROPOSED:** one per-stream ledger of at most 50 IDs and full sanitized events including retained terminal evidence; a snapshot carries a source-attested complete ledger through its checkpoint so pre-snapshot duplicates can be detected. No silent eviction and no reset solely on epoch change. A buffered delivery represented once in the snapshot ledger is not itself a second delivery; compare and discard the covered buffer copy. Never apply an actual duplicate twice; any duplicate or conflict → stale/recovery; conflict → affected terminal UNKNOWN. At limit fail closed with explicit error. Evidence is bounded in-memory; no full-history guarantee across streams/restarts. New stream identity gets its own ledger only after validation. See contract §§4.3, 5, 7.

**Dependencies/impact:** Core/Telemetry and UI align identity and event content; current Core does not provide the proposed complete snapshot ledger. Memory does not persist telemetry; Body has no new control. Test incomplete ledger, pre-snapshot ID reuse, legitimate ledger/buffer overlap, identical/conflicting IDs and sequences, duplicate across epochs in a stream, 50/51, missing evidence and restart. **HUMAN DECISION REQUIRED:** strict identical-duplicate stale behavior versus [Final Contracts and Events](FINAL_CONTRACTS_AND_EVENTS.md) R02's identical-duplicate-ignore recommendation; do not treat this proposal as approved or weaken existing correction.

## D7 — State precedence

**Problem:** availability, completeness, freshness, static capability and operational outcome are distinct, yet a single display label can conceal uncertainty or failure.

**Options / trade-offs:** (A) operational-only label can fabricate certainty; (B) availability always erases even a static manifest without showing history; (C) separate dimensions with deterministic label priority and preserved failure badges is explicit but richer.

**Recommendation — C, PROPOSED:** reader unavailable → UNAVAILABLE; untrusted manifest/version/identity → UNKNOWN; trusted planned capability → NOT_IMPLEMENTED; implemented module with missing required coverage → INCOMPLETE; expired/gap/resuming data → STALE; otherwise evidence-backed ACTIVE/IDLE/COMPLETED/FAILED, or UNKNOWN. INCOMPLETE is UI completeness, not a Core operational state. Retain historical data visibly labelled. A valid ACTIVE plus a separate FAILED cycle shows ACTIVE and the failure badge; no event is not IDLE. Only new valid evidence after invalidation restores ACTIVE. See contract §8.

**Dependencies/impact:** Core/Telemetry supply evidence and source identity; UI applies freshness separately and accessible Gujarati labels; Memory/Body untouched. Test stale vs incomplete, unavailable vs stale, untrusted planned module, concurrent failure and 60-second/tab boundaries. **HUMAN DECISION REQUIRED:** approve this presentation precedence and freshness evidence semantics; existing 60-second and tab rules are not reopened.

## Approval and execution

All D1–D7 are **RECOMMENDED, HUMAN DECISION REQUIRED, NOT APPROVED**. The decisions do not authorize Python/TypeScript edits, database/schema operations, server/bridge, browser, builds, dependencies, tests, Phase 2, or declare Phase 1 complete. Further privacy, manifest provenance, source authentication and version migration decisions remain open.
