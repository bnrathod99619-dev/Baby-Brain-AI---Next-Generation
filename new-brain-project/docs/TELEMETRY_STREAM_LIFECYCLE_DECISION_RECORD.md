# Telemetry Stream Lifecycle — Decision Record

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04  
**Authority:** Project Lock v4 is supreme. This record is a proposal only; no stream, code, persistence, test or operational action is authorized.

## Decision question

How should a bounded telemetry Stream behave when its 50 tracked event-ID budget is exhausted or its producer restarts, while preserving identity, order, fail-closed behavior and no silent eviction?

## Definitions

- **Stream:** one finite telemetry identity/order lifetime. This record proposes at most 50 distinct tracked event IDs in its entire lifetime.
- **Epoch:** an ordered generation within one Stream, with a sequence starting from 1. Epoch changes do not reset Stream ID budget or event-ID uniqueness.
- **Process restart:** orderly process termination/start, where the previous producer may or may not retain trustworthy stream state.
- **Crash recovery:** restart with possible loss/ambiguity of the last committed event, sequence or cycle set.
- **Cross-Stream duplicate:** same apparent event represented in two different Stream IDs; detection is not guaranteed without retained global identity evidence.

## Existing constraint and source evidence

Owner-approved Phase 1 constraint: maximum 50 tracked event IDs **per Stream**, no silent eviction, overflow bounded fail-closed with explicit error. Current Core [event_telemetry.py](../phase1_greenfield/src/baby_brain/event_telemetry.py) tracks an in-memory set, errors at the cap (`EVENT_ID_LIMIT_REACHED: telemetry restart required`), and generates stream/epoch IDs at construction. This code observation does **not** establish safe restart, authorized rollover, or cross-Stream uniqueness. Durable storage is not approved.

## Alternatives

| Alternative | Safety | Availability | Privacy | Resource use | Complexity | Phase 1 compatibility / approval |
|---|---|---|---|---|---|---|
| **A. One finite Stream, then explicit fail-closed termination** | Strongest bounded semantics; no identity reset or false continuity. Cannot detect a replay once a new unrelated stream exists. | Stops telemetry at 50 IDs until a separately approved recovery/lifecycle action. | No added durable history. | Bounded ≤50 IDs. | Lowest. | Fully compatible interim Phase 1 behavior; no new authority needed beyond preserving existing error. |
| **B. Explicitly authorized successor Stream with distinct identity/lifecycle** | Can preserve separate histories; does not itself detect a duplicate across streams or prove continuity. If authorization or prior state unknown, fail. | Can resume future telemetry after Owner-authorized creation, not automatic. | No durable global registry required; history may remain unavailable. | Each Stream ≤50; aggregate resource needs a separate bound. | Medium: lifecycle authority, identity collision, UI separation, state/ledger handoff. | Possible future design. Requires explicit Human Owner approval of when/who can create, ID generation/verification, retention and aggregate resource bounds. |
| **C. Durable global event identity registry** | Better cross-Stream deduplication if complete, protected, and consistent; still not proof of authenticity or actual execution. | Can support restart/lookup; registry outage blocks claims. | Persistent cross-session event linkage adds privacy/retention risk. | Unbounded or separately bounded persistent storage. | Highest: schema, transaction, backup/restore, privacy/deletion, corruption and migration. | Not compatible with current Phase 1 Memory DISABLED without separate approval; explicitly not authorized by this task. |

## Recommendation

**PROPOSED: Alternative B as a future architecture, with Alternative A as the mandatory interim and Phase 1 behavior.** A finite stream stops at 50 and returns explicit error. No automatic stream creation, identity reset, rolling eviction, global registry, replay, DB, outbox or background worker.

Before any successor Stream exists, Human Owner must separately authorize a lifecycle policy and scope. Within that policy, a trusted, owner-approved producer may allocate a fresh Stream ID and record that it is a distinct lifecycle. The authorization does not imply a cryptographic method or global uniqueness. If the producer cannot establish the previous Stream ID, complete ID ledger, epoch and checkpoint, the old stream is not resumed. A new stream may only be opened under a valid separate authorization; the UI presents discontinuity, not continuity. Cross-Stream duplicate detection remains unavailable unless separately approved evidence exists.

## Restart and recovery semantics

| Case | Required future behavior |
|---|---|
| Same process reaches 50 IDs | Fail closed and terminate that Stream. |
| Orderly restart with all in-memory state explicitly preserved and validated | Epoch continuation may be proposed; stream-wide budget and ID ledger remain intact. Needs lifecycle approval. |
| Restart loses state/ledger or 50-ID history | Do not resume prior stream or reset its budget. STALE/UNAVAILABLE; new Stream requires Owner authorization. |
| Crash with uncertain commit point | Reject continuity. No presumed rollback/replay or exactly-once claim. |
| New Stream ID collides with known retained Stream | Reject as conflict; no silent replacement. |
| Prior Stream identities no longer available | Cannot prove global uniqueness or cross-Stream duplicate absence. Mark cross-stream relationship UNKNOWN; do not claim duplicate protection. |

## Impacts and failure behavior

- **Core:** explicit stream lifecycle and limit errors; no automatic rollover or changed 50 cap.
- **Event & Telemetry:** a stream ledger is volatile/bounded unless separately approved; epoch does not reset ID budget.
- **UI:** displays stream changes as discontinuities, resets no history silently, and never merges epochs/streams.
- **Memory:** remains DISABLED; no global registry/database.
- **Body:** no impact or authority; future Body identity requires separate scoped provenance.
- **Safety:** uncertainty and identity loss fail closed; telemetry creates no action permission.

## Future validation (not executed)

Test exact 50/51 behavior, no eviction, epoch transition, orderly restart with preserved versus missing ledger, crash uncertainty, authorized/unauthorized successor Stream, ID collision, unavailable old identity, UI stream separation, and no global duplicate claim without a registry. Each test category requires separate authorization.

## Unresolved Human Owner decisions

1. Approve A-only indefinitely or B as a future lifecycle.
2. If B: who/what may authorize creation, what exactly is authorized, and whether operator confirmation is required for every Stream.
3. Stream ID generation/collision policy and aggregate resource/retention bounds.
4. Whether cross-Stream duplicate detection is a requirement; if yes, approve a privacy-preserving mechanism and its persistence scope.
5. What operator-facing state appears when prior lifecycle identity is lost.
6. How stream lifecycle aligns with phase boundaries and any separately approved transport.

**Decision status: RECOMMENDED B for future, A interim; HUMAN DECISION REQUIRED — NOT APPROVED.**
