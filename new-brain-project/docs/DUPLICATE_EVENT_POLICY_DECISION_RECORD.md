# Duplicate Event Policy — Decision Record

**STATUS: DRAFT — NOT APPROVED**  
**Date:** 2026-12-04  
**Authority:** Project Lock v4 is supreme. Documentation-only proposal; no implementation or test execution authorized.

## Problem and existing requirements

Duplicate and conflicting identities can create false activity, mis-link terminal evidence or hide event loss. Phase 1 has at most 50 tracked event IDs per Stream and already fails closed on a duplicate publish in current Core source. `FINAL_CONTRACTS_AND_EVENTS.md` R02 says identical event IDs are deduplicated; the prior UI correction/audit required rejecting duplicates. Contract v2's strict duplicate proposal did not distinguish legitimate snapshot-buffer overlap from retransmission. These policies conflict and must not be silently overwritten.

## Identity rules

For one Stream, the proposed primary identity is `(stream_id, epoch_id, sequence)` plus the separately unique `event_id`. `event_id` may not be reused across epochs within one Stream. Sequence is contiguous within an epoch. Timestamps are traceability only and never substitute for sequence. Cross-Stream identity requires an explicit `stream_id`; there is no global registry and no claim of cross-Stream duplicate detection.

## Proposed case-by-case behavior

| Case | Classification | Proposed action |
|---|---|---|
| **A. Legitimate snapshot-buffer overlap** | A registered subscription began at S; an event `S < sequence <= C` is present once in buffer and appears byte/field-equivalently in the snapshot's complete identity ledger through C. | Treat as one committed event covered by two authorized paths. Compare full identity/content; discard buffer copy; do not reapply or count it as second delivery. If ledger incomplete/untrusted or content differs, protocol error and resync. |
| **B. Actual identical retransmission** | Same event identity and same content delivered more than once by the event channel, or repeated in the buffer beyond the single authorized snapshot overlap. | Apply zero additional times; emit explicit duplicate protocol error, mark live view STALE, discard uncertain buffer and require resynchronization. Do not simply ignore and continue silently. |
| **C. Same event ID, changed payload/identity** | Same event ID reused with changed event type, module, correlation, timestamp, status, stream/epoch/sequence or payload. | Identity conflict: reject, no activity application, mark stream STALE and claim UNKNOWN, explicit error and resync. |
| **D. Same `(stream, epoch, sequence)`, different event ID/content** | Two events claim one position. | Sequence conflict: reject both from current application, mark stream STALE, explicit error and resync. Never select by timestamp. |
| **E. Same event ID across epochs within one Stream** | Stream-wide ID uniqueness violation even if epoch-local sequence differs. | Reject as conflict, STALE, resync; epoch change does not reset the 50-ID ledger. |
| **F. Same event ID across different Streams** | Possible unrelated identity collision or replay; without a complete global registry/linkage, relation cannot be established. | Do not merge. Treat each tuple as belonging to its stated Stream; mark cross-Stream relationship NOT VERIFIABLE. If the source presents itself as continuation or reuses a known retained Stream ID inconsistently, reject as identity conflict. No global duplicate-protection claim. |
| **G. Missing/unverifiable identity** | Missing ID, Stream, epoch, sequence, correlation, unsupported version or untrusted source. | Reject affected event/evidence. Prior live state STALE; identity/terminal claim UNKNOWN; source unavailable/untrusted may be UNAVAILABLE. No inferred ID or timestamp-based repair. |

## Policy alternatives

| Policy | Benefits | Risks/trade-offs |
|---|---|---|
| **1. Strictly reject every actual duplicate** | Simple conservative rule, aligns prior UI correction, no accidental second application. | Reduces availability on harmless at-least-once transport; snapshot overlap must be explicitly exempted first. |
| **2. Ignore independently verified identical retransmission** | More available if complete identity ledger proves exact same immutable event. | Requires trusted source, full ledger, exact content comparison and careful distinction from overlaps. A silent ignore can mask faulty producer behavior. |
| **3. Explicit protocol error and resynchronization** | Preserves no-double-apply and surfaces delivery fault; recovery re-establishes state. | More expensive, may remain stale/unavailable when no approved coverage exists. |

## Recommendation and compatibility conflict

**PROPOSED policy 3:** a legitimate snapshot-buffer overlap (case A) is not an actual retransmission; it is an expected duplicate representation under the handoff contract. For an actual retransmission (case B), do not apply twice; issue an explicit protocol error and resynchronize. Cases C–G fail closed as above. This is stricter and more explicit than `FINAL_CONTRACTS_AND_EVENTS.md` R02's identical-ID deduplication/ignore wording, while preserving the previous UI rule that duplicate IDs are rejected. The prior text remains untouched.

`HUMAN DECISION REQUIRED`: choose whether an independently verified identical actual retransmission may be silently ignored or must cause an explicit error/resync. The contract, Core, UI and tests must use one Owner-approved rule before implementation. This recommendation does not close an audit finding.

## Component impacts and safety

- **Core / Event & Telemetry:** preserve 50 unique tracked IDs per Stream, no silent eviction, explicit error; same event ID cannot be reused in an epoch. Snapshot needs a complete trusted bounded identity ledger for pre-snapshot deduplication; current snapshot does not provide it.
- **UI:** compare overlap by identity/content only after validating registration/checkpoint. Never create activity twice; stale on actual duplicate/conflict.
- **Memory:** persistence DISABLED; no registry/database is added.
- **Body:** no command or side effect; future adapter events require separate source/authorization decisions.
- **Safety:** missing/corrupt identity blocks trust; telemetry is not authorization.

## Future validation (not executed)

Independent tests must cover all A–G, including two buffer copies, a missing ledger, same ID changed payload, same sequence changed ID, duplicate ID across epoch, cross-Stream apparent duplicate without registry, pre-snapshot history loss, 50/51 limits, and proof that no duplicate creates second activity. Separate approvals are required for test categories. No test is authorized or claimed here.

**Decision status: Policy 3 recommended; HUMAN DECISION REQUIRED — NOT APPROVED.**
