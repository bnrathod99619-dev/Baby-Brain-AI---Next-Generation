# Phase 1 Fix Candidates

**DRAFT — OWNER REVIEW REQUIRED**

This is a read-only audit register of potential corrections. It is not approval to edit source, create tests, start UI/servers, add packages, connect a database, or begin another phase. Recommendations are conditional on Owner decisions and exact-scope approval.

## Prioritized candidates

| Priority | Candidate | Evidence / issue | Suggested disposition | Verification required after separate approval |
|---|---|---|---|---|
| 1 — Contract blocker | Resolve Core/UI `ModuleStatus` correlation and terminal evidence linkage. | Core status omits `correlation_id`, while UI requires it for COMPLETED/FAILED: [contracts.py:283](../phase1_greenfield/src/baby_brain/contracts.py#L283), [contracts.ts:197](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L197). | Owner approves a shared versioned representation and defines which event proves which status. | Contract fixtures for no/matching/mismatched IDs and evidence; actual producer-consumer contract test. |
| 2 — Integration boundary | Decide whether Phase 1 stays disconnected or future live integration occurs in its planned phase. | `main.ts` passes no reader; app defaults to disconnected reader: [main.ts:9](../phase1_greenfield/ui/brain-ui/src/main.ts#L9), [app.ts:26](../phase1_greenfield/ui/brain-ui/src/app.ts#L26). | Keep the current Phase 1 no-bridge boundary unless Owner explicitly authorizes otherwise; any later transport requires trust and origin design. | Assert default is visibly disconnected/static; if future bridge is approved, test origin, auth, schema conversion and failure modes. |
| 3 — Stream handoff | Define snapshot completeness, sequence handoff, replay, gaps, restart and resynchronization. | UI rejects sequence != 0 and active/terminal snapshots: [app.ts:126](../phase1_greenfield/ui/brain-ui/src/app.ts#L126); Core has only bounded in-process state: [event_telemetry.py:103](../phase1_greenfield/src/baby_brain/event_telemetry.py#L103). | Do not weaken fail-closed gate without a complete approved handoff contract. | Boundary/integration tests for snapshot-subscribe race, buffer gaps, duplicate IDs, stream/epoch change and restart. |
| 4 — Safety approval semantics | Clarify `approval_verified` and trusted approval verification. | Contract validates field but Safety decision code does not read it: [contracts.py:236](../phase1_greenfield/src/baby_brain/contracts.py#L236), [safety_governor.py:37](../phase1_greenfield/src/baby_brain/safety_governor.py#L37). | Keep approval-required operations deferred; decide authenticated receipt/identity/scope/expiry/revocation/replay rules before any action capability. | Missing, forged, wrong-policy/scope, expired, revoked and replayed approval cases; no action execution unless separately approved. |
| 5 — Status after disconnect | Preserve UNKNOWN/UNAVAILABLE when no valid prior proof exists. | Current `staleStatuses` marks all implemented modules STALE: [app.ts:534](../phase1_greenfield/ui/brain-ui/src/app.ts#L534). | Derive stale only from module-specific previously valid evidence; preserve statuses without history. | Disconnect tests with mixed initial states and evidence ages. |
| 6 — Timeline history | Disclose truncation/gap when UI event list is bounded to 100. | Oldest event silently removed after 100: [app.ts:364](../phase1_greenfield/ui/brain-ui/src/app.ts#L364). | Show “partial history” and sequence range, or use approved retention semantics; do not imply completeness. | Feed >100 events; verify visible warning and correct remaining sequence history. |
| 7 — Coordinator failure reporting | Preserve primary and telemetry failures, including cycle-start publication failure. | Start event publish occurs before error-handling `try`: [coordinator.py:66](../phase1_greenfield/src/baby_brain/coordinator.py#L66), [coordinator.py:77](../phase1_greenfield/src/baby_brain/coordinator.py#L77); later telemetry failure can mask original exception: [coordinator.py:89](../phase1_greenfield/src/baby_brain/coordinator.py#L89). | Specify a structured explicit dual-failure result without broad catches or false success. | Inject each publish failure and assert original cause plus telemetry failure remain visible. |
| 8 — Resource bounds | Approve explicit text input/per-cycle size limits. | No visible maximum in `InputEnvelope` or `Perception.process`: [contracts.py:158](../phase1_greenfield/src/baby_brain/contracts.py#L158), [perception.py:38](../phase1_greenfield/src/baby_brain/perception.py#L38). | Owner selects limits and error policy; do not invent threshold. | Below/at/above bound; bounded memory/time expectation with explicit rejection. |
| 9 — Core event limits | Confirm semantics at event 50 and incomplete cycle 10. | Constants and checks: [event_telemetry.py:27](../phase1_greenfield/src/baby_brain/event_telemetry.py#L27), [event_telemetry.py:178](../phase1_greenfield/src/baby_brain/event_telemetry.py#L178), [event_telemetry.py:195](../phase1_greenfield/src/baby_brain/event_telemetry.py#L195). | Preserve 50/10 and fail-closed; Owner resolves terminal-at-cap/lifecycle semantics before any adjustment. | 49/50/51 events; 9/10/11 correlations; expired and terminal close; no silent eviction/restart. |
| 10 — Source-matched test coverage | Obtain independent tests for actual greenfield contracts/modules/UI. | No tests were run for this audit. Existing earlier tests are not evidence for the greenfield API. | Tester authors and executes under separately approved scope; do not copy old tests as new tests. | Retained exact revision, environment, commands, results, errors and independent report. |

## Conditional status per module

| Module | Correction candidate | Do not do |
|---|---|---|
| Perception | Define/verify input size bound and error semantics. | Do not claim semantic understanding or truth verification. |
| Attention | Keep `UNKNOWN` unless an approved policy is designed and tested. | Do not invent a score/routing algorithm during implementation. |
| Innate Core | Test fixed policy coverage and unknown values; resolve action taxonomy separately. | Do not weaken prohibited/unknown handling or imply a universal safety guarantee. |
| Safety Governor | Define trusted approval semantics; preserve decision-only behavior. | Do not add executor, UI approval button, or use a boolean as authenticated evidence. |
| Memory Foundation | Keep persistence disabled pending Owner Lock/write/schema decision. | Do not create/open/write DB, initialize schema, or enable persistence. |
| Coordinator | Clarify primary-versus-telemetry failure reporting and resource bounds. | Do not persist observations or claim a full developmental learning loop. |
| Event Telemetry | Test and document lifecycle/gap/limit semantics after Owner decision. | Do not silently evict IDs, reset stream identity or expose unauthenticated live status. |

## Approval sequence

1. Human Owner reviews and decides which candidates are in scope.
2. Architect reconciles affected contracts/specifications without changing the Project Lock.
3. Developer changes only explicitly approved files and reports exact diffs.
4. Tester independently runs only explicitly approved tests.
5. Owner decides acceptance from retained evidence; no candidate is self-approved by this report.

## Explicit non-actions

No source or UI was changed; no database was created, opened or queried; no test/build/server/browser/package/network operation was run. This report recommends corrections but makes no claim that any correction is implemented.
