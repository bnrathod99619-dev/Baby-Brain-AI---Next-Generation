# Phase 1 Owner Decisions Required

**OWNER DECISION UPDATE: 2026-12-30 — SAFE INTERIM POSITIONS APPROVED**
The Owner approved the safe interim recommendations for OD-01 through OD-17 on 2026-12-30. Project Lock v4 remains the sole authority. This approval accepts the interim safeguards below; it does not close deferred technical-design details or authorize code/UI changes, test creation or execution, package installation, database operations, servers, or browser activity. Those activities still require separate, exact-scope approval.

OD-01's current-scope decision is recorded in the Lock and [persistent-write clarification](PROJECT_LOCK_PERSISTENT_WRITE_CLARIFICATION.md); production persistence remains disabled, and any future persistence policy remains open. The Owner confirmed on 2026-12-08 and reaffirmed on 2026-12-30 that Phase 1 remains a static/disconnected UI with no live Core–UI bridge. OD-17 is resolved for the current Phase 1 scope only; future integration requires a separate decision and approval.

| ID | Decision / detail still to define | Owner-approved interim position (2026-12-30) |
|---|---|---|
| OD-01 | Future policy for persistent writes, beyond the current-scope decision. | **Current-scope safeguard approved; future policy remains open.** Production Memory Persistence stays DISABLED. No persistent write, database creation, migration, or deletion. |
| OD-02 | Exact authoritative manifest version and treatment of optional planned IDs. | Use only the existing seven official module IDs; do not add optional, unknown, or extra implementation claims. Exact manifest provenance/version remains a design detail before any live integration. |
| OD-03 | Stream lifecycle, restart identity, ID registry, and behavior after event 50. | Keep the 50-event bound; no silent eviction, reset, or automatic rollover. Treat unavailable/exhausted data as unavailable, not as a fresh stream. |
| OD-04 | How to distinguish a retransmission, overlap, and a new event. | Reject duplicates in the current sequence; when history is unknown, fail closed rather than assume the event is new. |
| OD-05 | Snapshot completeness and handoff to a live subscription, including gaps and recovery. | Keep the Phase 1 UI static and disconnected. Do not accept or display an unverified live snapshot/stream. |
| OD-06 | Trusted Core identity, message authenticity/integrity, transport, and authorization. | No bridge or server and no live-activity claim until the trust and authorization design is separately decided and approved. |
| OD-07 | Evidence needed to claim `COMPLETED` or `FAILED`. | Show a terminal status only with valid correlation, time/provenance, and outcome evidence; otherwise show incomplete/UNKNOWN. |
| OD-08 | A single module status when concurrent cycles disagree. | Preserve each cycle's events; show the combined status as UNKNOWN when multiple outcomes exist rather than invent a definitive aggregate. |
| OD-09 | Closing known cycles at the 10-incomplete-cycle cap and handling expired cycles. | Keep the 10-cycle bound; only close an already-known cycle with valid evidence; reject new incomplete cycles at the cap; never silently evict expired cycles. |
| OD-10 | Freshness across clock differences, suspension, resume, and disconnect. | Keep the 60-second UI rule; mark STALE only when prior valid evidence exists, and require fresh evidence before showing ACTIVE again. |
| OD-11 | Meaning of timeline retention and truncated history. | Keep the 100-event display bound, but explicitly show gaps/truncation and never present the retained subset as complete history. |
| OD-12 | Trusted approval identity, role, scope, expiry, revocation, and replay protection. | No effectful action or executor. A boolean or unknown approval cannot authorize an action. |
| OD-13 | Additional resource bounds, privacy categories, retention, deletion, and redaction. | Use only already-approved explicit input bounds; invent no new limits. Keep persistent storage disabled and do not retain data persistently. |
| OD-14 | Database schema/versioning, recovery, concurrency, and audit continuity. | No database creation, schema execution, migration, or write. Decide and approve safeguards before any future database use. |
| OD-15 | Exact scope and separate approval for source/test changes and operational activities. | Before each new code change, package, or test, obtain separate Owner approval. Do not infer approval for test execution, builds, servers, browser use, or other operations. |
| OD-16 | Reconciliation and labeling of older documents/status claims. | Project Lock v4 is highest authority. Treat conflicting older claims as draft/historical; do not silently treat them as approved or implemented. |
| OD-17 | Phase 1 UI/Core boundary and any future integration. | **Resolved for current Phase 1; reaffirmed 2026-12-30.** UI stays static/disconnected; no live bridge. Future integration needs a separate decision and approval. |

## Effect of this approval

The interim safeguards above are approved for the current scope. Technical details explicitly described as remaining open are not silently decided by this approval. This decision-register update is documentation only; it does not authorize implementation, test creation or execution, persistence, database operations, package installation, server/network use, or UI/browser activity. Obtain separate, exact-scope approval before any such work.
