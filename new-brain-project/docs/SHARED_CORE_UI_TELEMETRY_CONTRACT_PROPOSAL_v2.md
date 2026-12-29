# Shared Core–UI Telemetry Contract — Proposal v2

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04  
**Authority:** Human Owner; [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md) is supreme.  
**Scope:** Architecture proposal only. No code, database, bridge, server, test execution or phase transition is authorized. All normative words below describe the **proposed** contract, not an implemented or approved capability.

## 1. Basis, status and non-goals

This proposal refines the Owner-supplied Shared Core–UI Contract v1 and its attached Four Critical Design Decisions v1; both are conversation/attachment sources, not approved repository contracts. It responds to [Architecture Correction Blueprint H06](ARCHITECTURE_CORRECTION_BLUEPRINT.md), [Final Contracts and Events, Snapshot-to-stream handoff](FINAL_CONTRACTS_AND_EVENTS.md), [Phase 1 Core specification](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md), and [Phase 1 UI specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md). Detailed alternatives and approval dependencies are in [ADRs D1–D7](ARCHITECTURE_DECISION_RECORDS_TELEMETRY_v1.md); authority conflicts and historical evidence are in [Consistency Review](PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md).

**EXISTING AND VERIFIED — bounded earlier evidence, not a new test:** the independent Tester reported 17 isolated UI cases, then 16 Core unit and 6 UI contract cases passing within their respective scopes, with a Core/UI warning. Those reports are in the project conversation; harnesses were removed. The prior independent static audit's C1/M1–M5 FAIL is not a full Phase 1 acceptance. **NOT VERIFIED:** browser, integration, and complete Phase 1 acceptance.

**DOCUMENTED BUT NOT IMPLEMENTED:** durable event history, replay storage, a live bridge, snapshot-to-stream handoff, complete cycle snapshots and terminal-proof validation. The current Core [ModuleStatus](../phase1_greenfield/src/baby_brain/contracts.py) does not contain `correlation_id`; Core `_event_status` in [event_telemetry.py](../phase1_greenfield/src/baby_brain/event_telemetry.py) uses the event ID as `evidence_source`. The UI [contracts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts) require terminal correlation, while [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts) refuses a nonzero snapshot sequence and any active/terminal snapshot during live handoff. These observations do not prove an interoperable bridge. `IMPLEMENTATION_STATUS.md` documents a historical prototype, not the greenfield implementation.

This contract is a future-compatible read projection, **not** a command bus, Body executor, durable audit log, biological simulation or guarantee of complete history. No legacy code, DB, data, assets or tests may be reused.

## 2. Preserved Phase 1 decisions

| Constraint | Proposed treatment |
|---|---|
| Core ACTIVE expiry | 60 seconds measured by Core's own monotonic clock; reading a snapshot does not renew evidence. |
| Event IDs | At most 50 tracked IDs per stream; no silently evicted IDs and no resetting that limit merely by an epoch change. Exhaustion produces an explicit fail-closed error. A new stream identity is required before a new stream's budget can start; stream recreation is not authorized by this document. |
| Incomplete cycles | At most 10 distinct incomplete `correlation_id`s across the stream; ACTIVE and expired-but-unfinished count. A correlation can contain records for multiple modules. Overflow fails closed with explicit error. The detailed Core overflow/terminal-close policy is a separately unresolved question, not changed here. |
| UI freshness | Separate UI clock/policy: after 60 seconds without valid evidence, or when a suspended tab resumes, previously ACTIVE presentation becomes STALE. Only new valid evidence can restore ACTIVE; never compare UI and Core monotonic timestamps. |
| Other boundaries | Memory persistence DISABLED; Attention routing UNKNOWN; seven implemented foundation IDs only; read-only UI; no invented activity; planned modules never implemented/ACTIVE. |

These are bounded Phase 1 technical/safety constraints, not permanent intelligence, learning or concurrency ceilings. The older master blueprint and final contracts state that UI freshness is open; later Owner direction above controls this scope, without silently updating those drafts.

## 3. Definitions, ownership and trust

* **Stream:** a uniquely identified ordered telemetry lifetime. **Epoch:** a generation within a stream. **Sequence:** contiguous positive integer per `(stream_id, epoch_id)` for published events; snapshot checkpoint may be zero. Timestamps are traceability data, not ordering or cross-clock duration proofs.
* **Cycle:** one operation/workflow identified by `correlation_id`; a **cycle-module record** is keyed by `(correlation_id, module_id)`. A cycle may involve multiple modules, and one module may have multiple cycles.
* **Evidence:** an actual Core-origin event validated under an approved source boundary. An event ID or `evidence_source` string alone is not proof of origin, linkage, or actual execution.
* **Checkpoint N:** producer-owned atomic state and evidence view after applying all committed events through N in one stream/epoch. Snapshot completeness is scoped to the records specified here, **not** all historical events.
* **Freshness:** Core evaluates the lifetime of ACTIVE observations with its own monotonic clock; the UI separately evaluates its received evidence and tab lifecycle. Connectivity/heartbeat is not activity.

**PROPOSED TRUST PREREQUISITE:** the projection must bind its records and events to an authorized Core producer; a self-declared source field does not establish authenticity. How source identity, integrity, local transport, origin and authorization are established is **HUMAN DECISION REQUIRED**. Until an approved trust boundary exists, source-origin verification and live acceptance are NOT VERIFIED. No schema alone proves a producer actually emitted an event or that an omitted record does not exist.

## 4. Versioned typed contract

`schema_version` below denotes the wire contract version. Recommendation: integer `2` for this breaking proposed contract, distinct from this document's v2 and the current implementation's schema version `1`. All four components use the same schema version and exact matching manifest version; unknown versions, coercions and partially upgraded peers are rejected. As a proposed stream invariant, manifest version is fixed for a stream across its epochs; an approved manifest change requires a new stream identity and a separately validated handshake. No migration or translation is assumed. A dual reader or migration is a separate Owner-approved design with independent compatibility evidence.

Common types: nonempty strings for IDs and manifest version; UTC RFC 3339 timestamp with explicit `Z` or `+00:00`; sequence a nonnegative safe integer on snapshots/checkpoints and a positive safe integer on events. Null/optional fields may only be absent where explicitly stated. Reason codes must be bounded, sanitized metadata; raw private text is excluded by default. This is a typed logical schema, not a claim that serialization already exists.

### 4.1 Capability manifest

| Field | Type and proposed rule |
|---|---|
| `schema_version`, `manifest_version`, `generated_at_utc` | Required version and UTC time. |
| `modules` | Unique entries of `module_id`, `implementation_status`, sanitized `evidence_source` and optional reason. No operational state inferred from capability. |

The recommended authoritative set is Core-owned, versioned and confirmed through the approved trust boundary. Exactly these seven IDs are **required IMPLEMENTED**: `perception`, `attention`, `innate_core`, `safety_governor`, `memory_foundation`, `coordinator`, `event_telemetry`. The seven known planned IDs `curiosity`, `reasoning`, `experiment`, `verification`, `learning`, `consolidation`, `body_interface` may appear only as `NOT_IMPLEMENTED`; their absence does not make the seven implemented set incomplete. Unknown extras, duplicates, changed versions, missing required IDs or contradictory implementation declarations reject the manifest. `ui_foundation` is outside the Core manifest. Choosing the authoritative manifest/version and whether planned entries must be present remains **D3 — HUMAN DECISION REQUIRED**; this proposal does not reopen the seven implemented IDs.

### 4.2 Module status and cycle records

Each snapshot contains **one module record per manifest entry**, keyed by `module_id`, with `schema_version`, `manifest_version`, `implementation_status`, `module_operational_status` (`IDLE`, `ACTIVE`, `COMPLETED`, `FAILED`, `NOT_IMPLEMENTED`, `UNKNOWN`, `STALE`, `UNAVAILABLE`), optional actual `reason`, and optional evidence reference. Versions match the containing snapshot. A static capability/unknown record need not invent a correlation or timestamp. For an explicit `IDLE` or terminal/ACTIVE claim, the corresponding actual evidence is required; silence alone never means IDLE.

Each cycle-module record has `module_id`, `correlation_id`, `cycle_status` (`ACTIVE`, `EXPIRED`, `COMPLETED`, `FAILED`), and `last_evidence` as a full event under §4.4. `EXPIRED` means an unfinished cycle whose ACTIVE observation expired, **not** completion; it maps to STALE in the UI. Each record is unique per pair; the same correlation may occur in multiple module records. Every unfinished correlation represented anywhere in the Core snapshot is counted once toward 10, including expired records.

For an **ACTIVE** record the embedded event must be an actual ACTIVE event with matching pair and identity; an EXPIRED record retains its actual last ACTIVE event and Core's explicit expiry indication, without pretending an expiry is a new terminal event. For **COMPLETED/FAILED**, embed the full actual matching terminal event (§5). A module summary is a derived view, not an additional invented event: while a fresh valid ACTIVE record exists show ACTIVE and separately show any FAILED/terminal badges; never hide a failure. With no valid ACTIVE but an EXPIRED unfinished record show STALE. Otherwise show an explicitly evidenced IDLE or a selected verified terminal result **labelled per cycle**; if multiple terminal results exist, list them rather than claim they are a single module-wide outcome. If no such evidence exists show UNKNOWN. UI readiness overlays in §8 take precedence.

### 4.3 Telemetry snapshot

| Field | Required type / invariant |
|---|---|
| `schema_version`, `manifest_version`, `stream_id`, `epoch_id` | Required; exact match to validated manifest and stream. |
| `sequence`, `captured_at_utc` | Atomic checkpoint N and UTC capture time. |
| `module_records`, `cycle_records` | Required arrays; module records exactly match the supplied approved manifest; cycle records meet §4.2 and §6. Empty cycle array is valid only when the authoritative producer certifies no incomplete cycles and there are no included terminal records. |
| `event_identity_ledger` | Required array of all full sanitized published events tracked since the stream began, across its epochs through this checkpoint, at most 50 unique event IDs. Its producer-guaranteed complete coverage is essential for detecting a previously published ID reused after a nonzero snapshot. |
| `module_completeness`, `cycle_completeness` | Each `COMPLETE` / `INCOMPLETE`; Core certifies its capture scope, while UI independently checks structural and source prerequisites. |
| `consistency` | `CONSISTENT` / `INCONSISTENT` / `UNKNOWN`; producer attests atomic checkpoint, UI validates observable consistency and trusted producer guarantee. |
| `freshness` | `FRESH` / `STALE` / `UNKNOWN`; separate from completeness and consistency and from UI-local evidence age. |
| `terminal_coverage` | `RETAINED_ONLY`; terminal records are bounded retained evidence, not an assertion of all completed history. An empty set does not establish no past terminal events. |

Actual completeness needs a trustworthy producer-side atomic enumeration guarantee. Counts or a `COMPLETE` flag are assertions, not proof by themselves. Current cycle records must reflect the snapshot stream/epoch/checkpoint and each reference a matching ledger event at sequence `1..N`. The ledger may also contain earlier epochs of the same stream; their sequences are scoped to their own epochs, not compared to N. Within the current epoch, the ledger must contain each event sequence `1..N` without a gap; a trusted producer must attest all earlier epochs and all stream IDs are represented. No conflicting event identity or conflicting record pair is allowed. At `N=0` there can be no current-epoch event-derived cycle records. Any missing mandatory field, record, verifiable ledger coverage or source guarantee means incomplete/unknown, not success.

### 4.4 Live telemetry event

Required: `schema_version`, `manifest_version`, `event_id`, `event_type`, `module_id`, `correlation_id`, `occurred_at_utc`, `stream_id`, `epoch_id`, `sequence`, `status`; optional sanitized `reason_code` and optional approved provenance references. Versions match the validated manifest. `status` is `ACTIVE`, `COMPLETED`, `FAILED`, or another explicitly approved actual event type; no inferred `IDLE`. `module_id` must be a manifest IMPLEMENTED ID. No module emits an event for an unimplemented capability. Matching identity/payload is immutable within its stream; a changed payload with the same event ID, or changed event ID/content at the same epoch-scoped sequence, is a conflict.

Future optional `body_id`/adapter provenance must identify the actual separately approved Body context or remain explicitly unknown; it never grants Body authority. Its precise privacy, authorization and schema semantics remain a human decision.

## 5. Terminal evidence and bounded retention

A terminal record embeds the full Core-origin event, not merely a reference or a self-asserted summary. Validate schema, trusted origin, `event_id`, `stream_id`, `epoch_id`, `sequence`, `correlation_id`, `module_id`, `occurred_at_utc`, status and reason where present. All match the cycle record, manifest and checkpoint; snapshot evidence has `sequence <= N`; live evidence must be the next accepted contiguous event. The producer's semantics must tie the actual operation result to the terminal event. Identical event fields alone cannot independently prove operation execution or source authenticity.

Maintain a single bounded stream-scoped ledger of at most 50 distinct IDs and their complete sanitized event identities/content; no rolling eviction creates a false uniqueness guarantee. A snapshot provides this entire ledger through N and a trusted source guarantee of its completeness; an incomplete ledger blocks live handoff, even if all displayed cycles have evidence. Current Core snapshots do not provide this ledger; it is a proposal, not an available guarantee. On a new epoch in the same stream retain the stream ID ledger; do not merge epoch-local sequences or states. A different stream begins a distinct ledger only after the new stream and source are validated. Within this budget, retained terminal records include their complete evidence; the snapshot declares `RETAINED_ONLY` and does not promise complete historical coverage beyond the current stream. If a necessary event/evidence cannot be retained or identified, return an explicit error and show the affected claim UNKNOWN; never fabricate the terminal status or silently discard data needed for an asserted record.

For a repeated ID or sequence, **proposed conservative policy:** no second application/activity; mark affected live view STALE and resynchronize, including an identical retransmission. An ID/sequence/content or terminal conflict is never silently resolved; affected terminal claim is UNKNOWN and live view STALE. An event reference with unavailable event, mismatched module/correlation/stream/epoch, unsupported version, future/inconsistent timestamp or checkpoint, or unverifiable source is rejected. This strict policy is a proposed deviation from the older `FINAL_CONTRACTS_AND_EVENTS.md` identical-duplicate-ignore wording; Owner reconciliation is required (D6), and it does not weaken the existing Phase 1 duplicate rejection.

Retention here is volatile and bounded. Complete Signal Journey/history across stream restarts, eviction or crashes cannot be guaranteed with this policy. Durable event logs, replay storage, backup, database/outbox and their privacy/deletion rules need separate approval.

## 6. Completeness, consistency and freshness validation

The three dimensions are independent:

1. **Completeness:** valid authoritative manifest and exact module records; all active **and expired unfinished** cycle-module records at N, all their actual evidence, all advertised retained terminal records with full evidence, and the complete bounded stream identity ledger in §4.3. `cycle_completeness=COMPLETE` means all currently unfinished cycle records are present, **not** that all historical terminal cycles are retained. The producer's atomic enumeration and source trust must be established, not inferred from array size. Missing required records or producer coverage → INCOMPLETE. An unknown/duplicate module, duplicate pair, unimplemented module emitting a cycle, missing mandatory identity or inconsistent evidence → reject; never accept a partially valid snapshot as complete.
2. **Consistency:** exact version, manifest version, stream/epoch, checkpoint, event IDs, sequence bounds and atomic capture guarantee. A checkpoint earlier than an included event, conflicting identities, non-atomic capture or unsupported filtered sequence → INCONSISTENT/UNKNOWN and reject. A gap in a live stream is not repaired by UTC ordering.
3. **Freshness:** producer-reported Core freshness is separate from UI observation age. For each ACTIVE event the UI records its own local elapsed-time baseline when valid new evidence is accepted; at elapsed time **greater than or equal to 60 seconds** the presentation is STALE. A heartbeat or reread of the same snapshot/event never resets that baseline. UI also validates UTC evidence age and rejects future-dated/expired evidence under an approved clock-skew policy; when a trustworthy age cannot be established, it fails closed. It never compares Core's monotonic clock to the UI clock. A COMPLETE but stale snapshot is not fresh; a FRESH but incomplete snapshot is not complete. A new snapshot containing only the same previously invalidated event cannot alone reactivate it. ACTIVE after expiration, tab suspension/resume, loss or disconnect requires a **new actual valid event not already applied**, accepted after the invalidation and safe handoff. A snapshot read never renews Core's ACTIVE expiry. Clock-skew tolerance and its reliable source remain **HUMAN DECISION REQUIRED**; no unsupported tolerance is assumed.

## 7. Deterministic recovery — proposed only

Preconditions: separately approved authorized read-only producer, source binding, atomic snapshot/checkpoint and ordered delivery. No live bridge or replay mechanism is authorized or assumed. If the prerequisites cannot be established, do not claim live readiness.

1. Upon gap, out-of-order delivery, any duplicate/conflict, overflow, stream/epoch mismatch, invalid checkpoint, disconnect or suspended-tab resume: stop applying events, invalidate live activity, mark affected previously current evidence STALE, record an explicit reason, and discard the uncertain UI buffer. Do not retry side effects, invent missing events, infer IDLE or treat a heartbeat as brain activity.
2. When separately authorized to read, register a new bounded read-only subscription first. The producer atomically binds registration to stream/epoch and checkpoint `S`; it must cover **all** events after S, without filtering-induced holes. Acquire a consistent snapshot at `C >= S` for the same stream/epoch while buffering post-S events. Any overflow, absence of atomic registration/coverage, epoch change or inconsistency aborts the attempt.
3. Validate manifest and snapshot under §§4–6, including the complete stream identity ledger through C. Producer supplies a trustworthy high-water `H >= C` on the same stream/epoch. From the bounded buffer obtain the entire contiguous interval `C+1 ... H`, with no ID already in the snapshot ledger and no duplicate/conflicting ID within the interval; records at or before C are covered by the snapshot and are not reapplied. A buffered delivery at or before C and its identical snapshot ledger reference are two representations of the same delivery, not a second delivery: compare identity/content and discard that buffered copy. An actual repeated delivery, or disagreement with the ledger, triggers §5. Keep buffering events arriving during validation. No durable replay is assumed. If H equals C the interval is empty; transport readiness does **not** itself create a new ACTIVE event or restore a previously stale ACTIVE status.
4. Only after the snapshot, source binding and full interval are validated, apply the snapshot and then `C+1 ... H` exactly once in order, then continue at `H+1`. An event received during the handoff may restore ACTIVE only if it is new, actual, validated and post-invalidation under §6. Snapshot may display a verified terminal record only as evidence-backed at its checkpoint, not a new live event. Any gap, duplicate or mismatch restarts from step 1 with a newly authorized attempt.
5. If the required interval is unavailable, the bounded buffer/50-ID limit is exhausted, a checkpoint is invalid or provenance is untrustworthy, fail closed: affected prior observations remain STALE, unprovable claims UNKNOWN, and the reader/transport is UNAVAILABLE when it cannot supply an authorized usable read. Show precise reasons and do not claim recovery. An explicit error is required for capacity exhaustion. No unbounded automatic retries or new background worker are proposed.

The union of ledger and buffered event IDs must fit the existing stream-scoped 50-ID budget; buffer copies also need a separately approved bounded resource policy. Neither increases Core's limit or implies durable replay. Transport delivery coverage and trustworthy H are prerequisites; a consumer cannot prove an undelivered event never existed merely from a received watermark.

## 8. Display semantics and precedence — D7 proposal

Keep **capability**, **observation validity/freshness**, **completeness**, **reader availability** and **cycle operation** as separate fields; do not force all into one misleading Core status. For a single display label use this ordered decision:

1. An unavailable reader/no authorized source → `UNAVAILABLE`; retain any old evidence only as visibly historical.
2. Invalid/untrusted schema, manifest or identity, including unknown implementation status → `UNKNOWN`; no capability claims.
3. With a trusted manifest, `NOT_IMPLEMENTED` for a planned module is a static capability label even if runtime snapshot is incomplete or stale; never ACTIVE.
4. For an implemented module, missing required snapshot/cycle coverage → `INCOMPLETE` (a UI completeness label, **not** a Core operational enum); its detailed cause may also be UNKNOWN.
5. Lost sequence, expired freshness, disconnect with an otherwise accessible historical record, resumed suspension or incomplete recovery → `STALE`; `UNAVAILABLE` takes precedence when the reader itself is unavailable.
6. With valid complete current evidence: explicit `IDLE`, `ACTIVE`, `COMPLETED`, or `FAILED` follow §4.2 and §5; no event alone means IDLE. No sufficient evidence → `UNKNOWN`.

These are display priorities over separate conditions: a gap sets the live freshness dimension to STALE, but an invalid/untrusted identity can make the displayed label UNKNOWN, and unavailable reader takes precedence as UNAVAILABLE. A conflicting terminal claim itself remains UNKNOWN even if the stream freshness dimension is STALE. Independent per-cycle FAILED badges are displayed alongside a valid ACTIVE summary; a later completion of A never ends B. UTC timestamp is not used as a tie-breaker for actual order. `ERROR` may be a diagnostic reason, not an unapproved substitute for `FAILED`. Visual labels, Gujarati explanations, icons/shape and textual evidence must be accessible without relying on color; static anatomy/connections are labelled as static and never presented as signal movement.

## 9. Boundaries, impacts and future compatibility

| Area | Proposed impact / invariant |
|---|---|
| Core | Emit actual cycle-specific evidence and consistent read projection only after separately approved design/implementation; no UI dependency. |
| Memory | Persistence remains DISABLED; telemetry is not knowledge verification or durable audit; no raw DB handle or writes. |
| Event & Telemetry | Own source-verified identity, checkpoint, limits and explicit loss; no claim of currently available v2 handoff. |
| Body | Future optional scoped provenance only; no action channel or human approval inferred from event. Universal Core remains independent of any Body. |
| UI | Read-only validated visualization, separate freshness, truthful evidence/history labels; no Core mutation, Safety override, database access or fabricated signal. |

Future 3D Signal Journey can associate actual source/receiver/correlation metadata only when independently available under a separately approved communication contract. The proposed telemetry fields alone do not prove a complete journey. Full history after restart requires separately approved durable evidence/retention and access rules. Anatomical visualization, Gujarati-friendly labels and interaction remain Phase 6 design goals, not present capabilities.

## 10. Acceptance criteria — future independent validation only

After separate Owner approval for the relevant categories, independent Tester cases must cover: valid/missing/duplicate/unknown seven-plus-planned manifest; unsupported versions; A and B on one module, A completes or fails while B remains active; multiple modules on one correlation; expiry without completion; 10/11 incomplete and 50/51 IDs with explicit errors; matching and mismatched terminal event identity, timestamp, sequence, checkpoint and trusted source; unavailable terminal evidence; COMPLETE/FRESH independently varied; partial capture and duplicate records; incomplete pre-snapshot ledger and reuse of a pre-snapshot ID; snapshot/register race with S/C/H including H=C and legitimate buffer/ledger overlap; missing/reordered/duplicate/conflicting events; epoch/stream restart; buffer overflow and unavailable coverage; 59.999/60-second boundaries, tab resume and only new-event ACTIVE restoration; UI no fake activity, read-only/no DB/write/Body control and accessible status. Test inputs, expected/actual, independent evidence, limitations and failures must be recorded. No case is claimed executed for v2.

**Approval gate:** D1–D7, trust/origin, exact manifest version, evidence semantics, resource bounds, policy compatibility, and phase allocation require Owner decisions. Core/UI code changes, tests, build, server, browser, bridge, persistence and Phase 2 each require separate applicable approval. Phase 1 is not complete.
