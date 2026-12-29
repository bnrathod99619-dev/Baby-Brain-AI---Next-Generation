# Shared Core–UI Telemetry Contract — Proposal v3

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04  
**Authority:** `PROJECT_LOCK_Gujarati_Master_v4.md` is the sole Project Lock and highest authority.  
**Scope:** Architecture documentation only. This proposal authorizes no implementation, test, database operation, transport, bridge, build, server, browser, dependency, or phase transition.

All normative statements below are proposals unless identified as an existing Owner decision. Nothing here changes Project Lock v4 or claims runtime verification.

## 1. Purpose, scope and evidence status

This version resolves design questions raised in the Owner-supplied v1, Contract v2, telemetry ADRs D1–D7 and [Architecture Correction Blueprint H06](ARCHITECTURE_CORRECTION_BLUEPRINT.md). It is aligned as a proposal with [Final Contracts and Events](FINAL_CONTRACTS_AND_EVENTS.md), [Event and Interface Contract](../architecture/EVENT_AND_INTERFACE_CONTRACT.md), the [Phase 1 Core specification](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md), the [Phase 1 UI specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md), [Safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md), [Testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md), [Roadmap](FINAL_DEVELOPMENT_ROADMAP.md), [Research Reconciliation](RESEARCH_RECONCILIATION.md), [STEP 3.5 report](STEP_3_5_AND_PHASE_1_MINIMAL_CORRECTION_REPORT.md), and [Implementation Status](IMPLEMENTATION_STATUS.md). Traceability and conflicts are detailed in the [v3 internal review](CONTRACT_V3_INTERNAL_CONSISTENCY_REVIEW.md).

**EXISTING AND VERIFIED — narrow, historical test evidence only:** the independent Tester reported 17 isolated UI cases, then 16 Core unit and 6 UI contract cases passing; the latter report noted the Core/UI terminal-correlation gap. These results are in the project conversation, not rerun for this proposal. Earlier six-item UI audit findings received only a narrow PASS WITH WARNINGS, not full Phase 1 acceptance.

**DOCUMENTED BUT NOT IMPLEMENTED:** v3 stream lifecycle, complete snapshot event-identity ledger, source-authenticated evidence, terminal linkage, and S/C/H resynchronization. **NOT VERIFIED:** their interoperability, browser behavior and complete Phase 1 acceptance.

Current source observations: Core [ModuleStatus/CoreEvent](../phase1_greenfield/src/baby_brain/contracts.py) has no `ModuleStatus.correlation_id`; the in-process [EventTelemetry](../phase1_greenfield/src/baby_brain/event_telemetry.py) creates a stream/epoch, tracks IDs up to 50, and errors at the limit, but does not expose the v3 full identity ledger in snapshots; UI [contracts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts) require terminal correlation, while [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts) fails closed for nonzero-sequence/active/terminal snapshots. These facts show a gap, not an available v3 implementation.

## 2. Unchanged constraints

The following are existing Owner-approved Phase 1 boundaries and remain unchanged:

- Core ACTIVE expiry is **60 seconds** on the Core's monotonic clock. Reading a snapshot does not renew it.
- UI freshness uses its **separate** clock/policy: after **60 seconds** without valid evidence, or when a suspended tab resumes, previously ACTIVE presentation becomes STALE. Only new valid evidence can restore ACTIVE. Do not compare Core and UI monotonic clocks.
- Maximum **50 tracked event IDs per Stream**; no silent eviction/reset. Exhaustion is bounded fail-closed with an explicit error.
- Maximum **10 incomplete distinct correlations per Stream**; overflow is bounded fail-closed with an explicit error. This is a technical Phase 1 resource limit, not a permanent intelligence or learning limit.
- Memory persistence stays **DISABLED**; Attention routing stays **UNKNOWN**.
- The seven implemented Core IDs remain: `perception`, `attention`, `innate_core`, `safety_governor`, `memory_foundation`, `coordinator`, `event_telemetry`. Planned modules never appear implemented or ACTIVE.
- UI remains read-only. No invented activity, database access, Core command, Safety bypass, unapproved network, Body action, replay store or background worker.

## 3. Identity and lifecycle

### 3.1 Identity definitions

| Identifier | Scope and meaning |
|---|---|
| `stream_id` | Distinguishes one finite telemetry stream lifecycle from every other known lifecycle. It is not a proof of global uniqueness or authenticity by itself. |
| `epoch_id` | Distinguishes an ordered generation within one stream. Sequence restarts at 1 per epoch; event IDs do not reset within a stream. |
| `sequence` | Positive contiguous order of committed events within `(stream_id, epoch_id)`. Snapshot checkpoint may be 0. Timestamps never replace sequence. |
| `event_id` | Identifies one event within a Stream and must not be reused across that Stream's epochs. Global cross-Stream uniqueness is not guaranteed. |
| `correlation_id` | Identifies one operation/cycle across events. It is distinct from all stream/event identities. |
| `module_id` | Identifies a registered software responsibility, independent of a correlation/cycle. |

### 3.2 Finite Stream policy

**PROPOSED:** a Stream is a finite sequence of at most 50 unique tracked events. It may remain open for an arbitrarily long wall-clock interval while under budget; it cannot publish a 51st distinct tracked event. At exhaustion the producer emits/returns the explicit limit error and terminates publication for that Stream. It does not silently evict, reset IDs, reuse sequence identity, or create a successor Stream.

**Recommended lifecycle alternative:** use explicitly authorized successor Streams (Alternative B in [Stream Lifecycle Decision Record](TELEMETRY_STREAM_LIFECYCLE_DECISION_RECORD.md)) as a future lifecycle design, but Phase 1 interim behavior is Alternative A: finite stream and explicit fail-closed termination. A successor is not automatic and does not prove cross-Stream continuity or duplicate detection. Creation requires a separately approved lifecycle policy and explicit Human Owner authorization of the lifecycle/scope; the producer may generate a fresh identifier only within that authorization. No current component or UI is authorized to create it.

Old and new Streams are distinct by their `stream_id` and are never merged as if continuous. Without a retained global registry, historical cross-Stream uniqueness and duplicate detection cannot be proven. A producer that cannot establish its prior Stream identity, complete within-Stream ID ledger, epoch or checkpoint after process restart/crash must not resume the old Stream. It becomes unavailable; a new Stream requires the explicit authorization above. A new epoch is only permissible if the same Stream's identity ledger and lifecycle can be preserved and validated. No persistence mechanism is assumed to accomplish this.

### 3.3 Lifecycle events

| Situation | Proposed behavior |
|---|---|
| Stream hits event-ID limit | Explicit `STREAM_EVENT_ID_LIMIT_REACHED`; terminate that Stream, preserve volatile evidence, no eviction or automatic rollover. |
| New Stream requested | Reject/defer unless a future Owner-approved lifecycle policy explicitly authorizes scope and origin. A new ID is not a global de-duplication registry. |
| Orderly process restart, state/ledger preserved and verified | A new epoch may be considered only under approved policy; do not reset stream ID ledger or 50-ID budget. |
| Restart with lost/incomplete in-memory state | Do not claim continuity. Mark previous view STALE/UNAVAILABLE; no auto-resume, auto-epoch, or new Stream. |
| Crash/recovery with unknown commit boundary | Treat final checkpoint and event set as unknown; reject replay/continuation unless independently verifiable. No implied exactly-once behavior. |
| Producer cannot identify previous Stream/history | Fail closed. New Stream only after separate authorization; no claim that it detects cross-Stream duplicates. |

No producer may change event budget by changing epochs. A prior Stream's identity remains a distinct historical label; its completeness after volatile state loss is NOT VERIFIED.

## 4. Versioned schemas (logical proposal)

Breaking wire-contract recommendation: `schema_version = 3`, distinct from document version v3. Contract consumers must match the exact schema and `manifest_version`; unknown versions, coercions and partial-version compatibility fail closed. No migration, translator, dual-reader, or backward compatibility is implied. These are conceptual types, not implemented serializers.

All IDs and version labels are nonempty strings. UTC timestamps use RFC 3339 with `Z` or `+00:00` for traceability. Timestamps do not establish order or cross-clock elapsed duration. Sequence is a safe integer; snapshot checkpoint may be 0, event sequence is positive. Payload/reason is bounded sanitized metadata; private raw experience is excluded by default.

### 4.1 Capability manifest

Fields: `schema_version`, `manifest_version`, `generated_at_utc`, unique `modules[]`; each module has `module_id`, `implementation_status`, sanitized `evidence_source`, optional `reason`.

The proposed required IMPLEMENTED set is exactly the seven Owner-approved IDs in §2. Known planned IDs (`curiosity`, `reasoning`, `experiment`, `verification`, `learning`, `consolidation`, `body_interface`) may be omitted or appear only as `NOT_IMPLEMENTED`. Unknown IDs, duplicates, missing required IDs, extra implemented status, unsupported version, or mismatch reject the manifest. `ui_foundation` is not a Core module. **HUMAN DECISION REQUIRED:** approve the manifest authority, version and whether planned entries must be included.

### 4.2 Module and cycle status

One module-status record per manifest module: `schema_version`, `manifest_version`, `module_id`, `implementation_status`, `operational_status`, optional `reason`, and optional full `evidence_event`. Static NOT_IMPLEMENTED or UNKNOWN capability may have no correlation. Operational claims require matching evidence; silence is not IDLE.

A cycle-module record has `module_id`, `correlation_id`, `cycle_status`, `last_evidence` and optional explicit Core expiry evidence. Unique key is `(correlation_id, module_id)`. One cycle may include multiple modules; a module may participate in multiple cycles. `cycle_status` is `ACTIVE`, `EXPIRED`, `COMPLETED`, or `FAILED`. EXPIRED is an unfinished cycle whose active evidence expired; it is never terminal completion. Every unique incomplete correlation, including expired, counts toward 10 per Stream.

For ACTIVE, the evidence is a real matching ACTIVE event. For EXPIRED, retain the last real ACTIVE event and Core expiry indication; do not fabricate an expiry event. For COMPLETED/FAILED, retain a matching full terminal event. A module summary is derived only: any fresh ACTIVE cycle can make the summary ACTIVE, while independent terminal failures remain visible as per-cycle badges. No valid active cycle plus expired work means STALE; otherwise display evidenced per-cycle outcomes or UNKNOWN. Do not infer a single module-wide result from several cycles.

### 4.3 Telemetry snapshot

Required fields:

```text
schema_version, manifest_version, stream_id, epoch_id,
sequence, captured_at_utc,
module_records[], cycle_records[], event_identity_ledger[],
module_completeness, cycle_completeness,
consistency, freshness, terminal_coverage
```

- `sequence=N` is an atomic checkpoint after all committed events through N in this epoch.
- Module records exactly correspond to manifest entries.
- `event_identity_ledger` contains the complete sanitized identities/content of all unique published events in this Stream through N and across its epochs. It contains at most 50 distinct IDs; same-epoch sequences `1..N` must be contiguous. The producer's completeness attestation is necessary but only trusted if a separately approved source boundary supports it.
- Current-epoch cycle evidence must match the ledger and have `sequence <= N`. An empty cycle list is valid only when there are no incomplete cycles and no retained terminal cycle records in scope.
- `module_completeness` and `cycle_completeness` are independently `COMPLETE` / `INCOMPLETE`; cycle completeness means all current incomplete cycle-module records are represented, not all historical terminal cycles.
- `consistency` is `CONSISTENT` / `INCONSISTENT` / `UNKNOWN`; `freshness` is `FRESH` / `STALE` / `UNKNOWN`; `terminal_coverage` is `RETAINED_ONLY`.

An atomic producer snapshot/manifest claim alone does not establish trust. Missing records/ledger coverage, untrusted origin, unknown IDs, duplicate records, inconsistent checkpoint, unsupported version or partial capture cannot be accepted as complete. Complete does not mean full history. Fresh does not mean complete. Freshness does not change Core's monotonic expiry.

### 4.4 Live event

Required fields: `schema_version`, `manifest_version`, `event_id`, `event_type`, `module_id`, `correlation_id`, `occurred_at_utc`, `stream_id`, `epoch_id`, `sequence`, `status`; optional sanitized `reason_code` and separately approved provenance references.

Only registered implemented modules may emit events. Status must represent an actual Core transition; `IDLE` is not inferred from absence. Within a Stream, event ID cannot be reused in any epoch; `(epoch_id, sequence)` cannot name different events. Event content is immutable. Optional Body provenance never grants Body authority. No field by itself proves producer authenticity or execution.

## 5. Duplicate-event protocol — proposed, pending Owner decision

The detailed classification is in [Duplicate Event Policy Decision Record](DUPLICATE_EVENT_POLICY_DECISION_RECORD.md). Proposed policy: snapshot-buffer overlap is one event represented through two authorized paths, not a duplicate delivery. An actual repeated delivery is a protocol error: apply it zero additional times, mark affected stream view STALE, and require recovery. A conflict is never silently accepted. This explicit-error policy is intentionally marked **HUMAN DECISION REQUIRED** because older documents and corrections differ.

Do not use timestamps to identify duplicates. Cross-Stream duplicates cannot be reliably detected without a separately approved global registry, which is not proposed for Phase 1.

## 6. Terminal evidence and trust

Terminal proof must include the complete matching event: schema/manifest, event ID, stream, epoch, sequence, correlation, module, timestamp, terminal status, sanitized reason where present, and trusted-producer binding. Snapshot terminal sequence must be at or before N and match its ledger; live terminal event must be the next contiguous event. Producer semantics must link that event to the actual operation result. A status string, evidence reference, event ID, matching payload, timestamp, or self-declared `source_module` alone is insufficient.

Keep these concepts distinct:

1. **Identity:** which event/cycle/stream/position the fields name.
2. **Integrity:** whether content/checkpoint has remained unchanged within an approved verification boundary.
3. **Authenticity:** whether an approved source boundary establishes the actual producer.
4. **Authorization:** whether that producer/consumer is permitted to publish/read this projection.
5. **Execution:** whether an operation actually ran; this requires trusted causal evidence, not merely a message.
6. **Terminal validity:** whether a valid authenticated event refers to that exact operation, module, correlation and result under an approved producer contract.

No cryptographic technology is selected or implied. Minimum future design needs owner-approved producer identity and authorization, transport/source binding, integrity/checkpoint semantics, privacy/redaction, clock-skew policy and bounded evidence-retention policy. All remain **HUMAN DECISION REQUIRED**; not implemented. Missing or invalid terminal evidence → terminal claim UNKNOWN; identity/order uncertainty → STALE; unavailable source/transport → UNAVAILABLE. Never fabricate a terminal state.

## 7. S/C/H recovery protocol — proposed only

Preconditions: an independently approved read-only consumer, source trust, atomic registration/snapshot, contiguous producer sequence, bounded buffer, source coverage and high-water guarantee. No bridge, replay store, event outbox, database or background worker is assumed. If these conditions are unavailable, live mode remains disabled/unavailable.

* **S:** producer-confirmed sequence checkpoint at the atomic instant subscription registration becomes active; subscription guarantees delivery/coverage for all events `S+1` onward for that stream/epoch.
* **C:** checkpoint of an atomic snapshot from the same stream/epoch, with `C >= S`; snapshot includes state and complete event identity ledger through C.
* **H:** producer-confirmed high-water sequence for the same stream/epoch; producer guarantees every event `C+1 ... H` is committed and available in the active subscription/bounded buffer. H is not a mere consumer guess.

Protocol:

1. Register read-only subscription atomically; establish `(stream, epoch, S)`. If registration cannot supply S/coverage, fail.
2. Buffer events `>S` within existing 50 distinct-ID budget and a separately approved bound on duplicate copies/bytes. Read atomic snapshot at C. Events `S+1..C` can legitimately appear in both snapshot ledger and subscription buffer.
3. Compare overlap by event identity/content. A matching buffered copy with sequence `<=C` that appears once in the snapshot ledger is covered overlap; discard the buffered representation and do not apply twice. If same buffered event occurs twice, same ID has changed content, same epoch/sequence names a different ID, or sequence is missing, raise protocol error and resynchronize.
4. Obtain trusted H `>=C`. Verify entire contiguous `C+1..H` from buffer; events after H remain buffered for the next contiguous continuation. Do not compare event timestamps for order.
5. Validate manifest, source, versions, snapshot completeness, checkpoint, event ledger, limits and recovery epoch/stream. Only then apply snapshot followed by `C+1..H` once in sequence. Continue from `H+1`.
6. `H=C` is a valid empty interval. It proves no new event to apply in that bounded handoff; it is not an activity event and cannot restore a stale ACTIVE display.
7. Any gap, conflict, unavailable high-water, buffer overflow, stream change, epoch change, producer trust failure or invalid snapshot aborts: discard uncertain buffer, mark prior live evidence STALE; invalid identity/terminal claim UNKNOWN; unavailable read/transport UNAVAILABLE. Do not retry indefinitely or reconstruct missing history. A new attempt starts with a newly authorized subscription/checkpoint procedure.

Events before S are covered only by a trusted consistent snapshot/ledger. Events after C must be covered by the registered subscription through H. Events after H are not part of the completed handoff. If producer cannot prove these cuts, recovery fails. ACTIVE is displayed only with an actual, source-validated, matching ACTIVE cycle event and a fresh UI receipt baseline; after UI invalidation/suspend, a snapshot or H=C alone cannot restore ACTIVE. A new valid actual event after recovery is required.

### Required failure classifications

| Condition | Stream/data result | UI presentation |
|---|---|---|
| Missing sequence/gap, actual duplicate, out-of-order, inconsistent overlap | Abort apply; protocol error; discard uncertain buffer | STALE; conflicting claim UNKNOWN |
| Buffer capacity exhausted | Explicit bounded error; abort recovery | STALE, or UNAVAILABLE if no usable read remains |
| Epoch changes during attempt | Abort; do not merge generations | STALE; new epoch only after validated new attempt |
| Stream changes during attempt | Abort; never infer continuity | UNAVAILABLE until new Stream separately authorized and validated |
| Producer identity/integrity/authorization untrusted | Reject all affected evidence | UNKNOWN; no live claim |
| Invalid/incomplete checkpoint or missing H coverage | Do not claim handoff | STALE/UNKNOWN; UNAVAILABLE if transport cannot recover |
| Reader disconnected/unavailable | No fabricated fallback | UNAVAILABLE; prior values only labelled historical |

## 8. State dimensions and UI precedence

Keep capability, operational state, completeness, consistency, freshness and availability separate. Proposed single-label precedence:

1. Read-only source/reader unavailable → `UNAVAILABLE`.
2. Invalid or untrusted schema, manifest or identity → `UNKNOWN`.
3. Trusted planned module → `NOT_IMPLEMENTED`; never ACTIVE.
4. Implemented module lacks required records/coverage → `INCOMPLETE` (UI completeness label, not a Core operational enum).
5. Previously valid evidence is expired, disconnected, post-suspension, gapped or unrecovered → `STALE`.
6. Only valid current evidence may display `ACTIVE`, `IDLE`, `COMPLETED` or `FAILED`. No event is not IDLE. No sufficient evidence is UNKNOWN.

Within valid current cycles, show independent failure/completion badges alongside other active cycles. UI ACTIVE becomes STALE at 60 seconds or resumed suspension; a new actual valid event after invalidation is required to restore it. Unavailable reader takes precedence over stale live data while historical records may remain visibly historical. Error is diagnostic metadata, not an unapproved substitute status.

## 9. Impact and boundaries

| Component | Proposal impact / invariant |
|---|---|
| Core | Future lifecycle must stop at 50 and 10 with explicit errors; no auto-rollover, epoch reset or UI dependency. Implementation changes require separate approval. |
| Memory | Persistence DISABLED. No event ledger or replay storage in DB. No write permission follows from this contract. |
| Event & Telemetry | Owns event order, finite stream identity, snapshot consistency, bounded ledger, explicit loss and errors. v3 functions are proposed, not available. |
| Body | No Body command. Future Body/source provenance is scoped, authenticated under separately approved design and never confers authority. |
| UI | Read-only consumer; validates evidence, shows cycle history/limitations truthfully, maintains separate freshness and never invents activity or recovers by command. |

The design is compatible in principle with future Signal Journey, accessible Gujarati UI, 3D visualization and multiple Bodies because it preserves event, correlation, module and provenance identities. It does not provide complete history across Streams or crashes; that would require separate authorization and design. Anatomy-to-module equivalence is not implied.

## 10. Future independent acceptance requirements

Only after separate approvals, an independent Tester should cover:

- Stream 50/51 exhaustion, explicit termination, no silent eviction/reset, authorized and unauthorized successor requests, restart/crash with preserved/lost identity and unknown prior history.
- Duplicate cases A–G in the [Duplicate Event Policy Decision Record](DUPLICATE_EVENT_POLICY_DECISION_RECORD.md), including snapshot overlap versus actual repeated buffer delivery.
- S/C/H races and exact boundaries; C=S, C>S, H=C, H>C; event before/during/after snapshot; missing H, gaps, reordering, overflow, stream/epoch changes and trust failure.
- Terminal proof linkage, event status, module/correlation/sequence/checkpoint consistency and invalid/missing source evidence.
- Fresh-but-incomplete and complete-but-stale snapshots; cycle concurrency, 10/11, event limit, UI 60 seconds/tab resume and new-event recovery.
- No writes, commands, database, external access, fake activity or Body/Safety bypass.

These are proposed cases, not executed tests. Unit, contract, integration, build, server and browser test authorizations remain separate. No Phase 1 acceptance is claimed.

## 11. Unresolved Owner decisions and authority gate

**HUMAN DECISION REQUIRED:** select lifecycle option/authority; cross-Stream duplicate assurance need; duplicate retransmission response; snapshot ledger and trust; source identity/authentication/integrity/transport; clock-skew tolerance; authorization/privacy; evidence retention; buffer resource bounds; exact manifest authority/version; completeness attestation; Core terminal-close behavior at the 10-cycle limit; phase allocation for full handoff; and any future persistent-write policy. Current-scope persistence is already resolved as DISABLED in the Project Lock; this proposal authorizes no database operation.

Until approved: Phase 1 limits and boundaries in §2 remain; Memory persistence is DISABLED; no database, stream auto-creation, live bridge, runtime recovery or testing is authorized. All five v3 deliverables remain DRAFT. Phase 1 is not complete.
