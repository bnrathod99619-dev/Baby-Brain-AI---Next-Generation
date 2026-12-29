# Phase 1 Remediation and Closure Plan

**STATUS: DRAFT — OWNER REVIEW REQUIRED**  
**Scope:** Ordered architecture/remediation plan only. No source changes, tests, builds, database operations, installations, browser or server actions are authorized.

## 1. Gate and dependencies

This plan does not authorize implementation. The controlling Project Lock v4 remains unchanged. Each source, package, database, test, browser, server, network and operational action needs its own applicable approval. Phase 2 remains out of scope.

**Owner scope decision (2026-12-08):** Phase 1 remains a static/disconnected UI with no live Core–UI bridge. This records the current scope only; it does not authorize source changes, test creation/execution, or future integration.

```text
Owner decisions / exact approved scope
        ↓
Reconcile telemetry + Safety + persistence contracts
        ↓
Approve minimal Core/UI source corrections and exact files
        ↓
Developer implementation and self-check (not acceptance)
        ↓
Independent Tester test design + separate execution approval
        ↓
Unit/boundary → contract → integration/accessibility (only approved scope)
        ↓
Evidence + documentation reconciliation + residual risk review
        ↓
Human Owner Phase 1 acceptance decision
```

Do not implement dependent tasks before their input decisions are settled. Document ordering does not imply dependencies except where specified below.

## 2. Ordered remediation work

### Stage 0 — Preserve evidence and scope

- Retain Project Lock v4 unchanged.
- Preserve existing source, tests and reports; do not reuse legacy code/tests/database.
- Label both roots explicitly: greenfield `phase1_greenfield/` and earlier `src/` plus `tests/`.
- Keep Phase 1 UI static/disconnected; exclude live Core–UI integration and bridge work from this scope.
- Obtain Owner approval for a concrete file list, acceptance scope, and any further documentation revisions.
- **Exit evidence:** Owner-approved scope; exact greenfield revision and no-conflict inventory.

### Stage 1 — Resolve blocking Human Decisions

Resolve the decisions listed in [PHASE_1_OWNER_DECISIONS_REQUIRED.md](PHASE_1_OWNER_DECISIONS_REQUIRED.md), prioritizing:

1. **Current-scope persistence decision already recorded:** Option C keeps Memory Persistence DISABLED; no persistent write or database operation is authorized. Do not reopen this as an unresolved current-scope conflict. A future persistent-write policy still needs a separate Owner decision and explicit scope-specific approval.
2. **Current UI boundary recorded by Owner:** Phase 1 remains static/disconnected; no live bridge or Core–UI integration. OD-05 through OD-07 and transport/source-trust decisions are deferred for any future integration scope, not silently resolved.
3. Resolve only the remaining decisions that affect the approved disconnected Phase 1 acceptance scope. Decisions about future telemetry lifecycle, terminal evidence, persistence, or effectful actions remain prerequisites only if those capabilities are proposed later.
- **Exit evidence:** recorded Owner decisions, affected contract/ADR list, accepted wording, and no unresolved choice silently left to Developer. OD-01's current-scope decision and the disconnected Phase 1 boundary are recorded; future policies remain open.

### Stage 2 — Reconcile architecture and documents

Update only after explicit documentation approval:

- Core/TypeScript contracts and v3 proposal/ADRs to one exact field, identity, terminal evidence, and lifecycle model.
- Phase 1 Core/UI specs and module inventory with exact greenfield paths and test ownership.
- `IMPLEMENTATION_STATUS.md`, `COMPLETE_PHASE_1_BLUEPRINT.md`, UI status reports and historical test references so each claim identifies root, revision, and evidence class.
- Database design/schema docs to keep proposals distinct from any future approved DB operation.
- Issue, requirement and acceptance matrix status only when corresponding evidence exists.
- **Exit evidence:** cross-reference check; contradictory status text removed or explicitly labeled historical/open; reviewer can trace every requirement to one approved source.

### Stage 3 — Owner-authorized source changes (not authorized by this plan)

Potential minimal corrections to scope only if the Owner approves exact files:

1. **Core contract/telemetry:** expose correlation/evidence linkage only as approved; define exhaustion/terminal behavior, event-ledger/handoff as approved; preserve 60/50/10 limits and fail closed.
2. **Safety contract:** make approval semantics trustworthy and unambiguous. No executor, Body adapter, external action or approval bypass.
3. **Coordinator/Perception:** preserve all primary and telemetry failures; apply resource bounds only after policy is decided.
4. **UI handoff and statuses:** preserve the static/disconnected Phase 1 default. Any correction to the disconnected presentation still needs an exact approved file list; live handoff, bridge, snapshot recovery and live terminal-status work are outside this scope and require separate approval.
5. **Accessibility/lifecycle:** only correct behavior demonstrated by approved test findings.
- **Forbidden:** alter Lock, add official Phase 1 modules, implement Memory persistence, create/open a DB, start Phase 2, add a bridge/server, install packages, or claim runtime behavior without evidence.
- **Exit evidence:** file-by-file Developer change report, exact diff/revision, no unapproved files/dependencies/data effects, and self-check clearly separated from independent PASS.

### Stage 4 — New, source-matched tests

Tester (not Developer) prepares new tests for greenfield source; old suite is reference only and must not be copied as the new suite. Creation and execution both require separate explicit approvals. Minimum test groups:

- **Unit:** contract validation; Perception malformed/empty/size-bound input; Attention remains UNKNOWN; Innate policy; Safety allow/deny/defer and approval semantics; Memory explicit disabled failures/no side effects; Coordinator stage/publish failures.
- **Telemetry boundary:** 49/50/51 unique event IDs; duplicates; stream/epoch/sequence gaps; 9/10/11 incomplete correlations; expired correlations; terminal events at cap; exact 59.999/60.000 monotonic expiry; snapshot read does not renew; process/object restart; event-buffer loss.
- **UI contract:** required seven IDs, optional planned IDs per approved decision, duplicate/unknown IDs, schema/version errors, missing/mismatched terminal correlation and evidence, snapshot interleavings.
- **UI behavior:** concurrent correlations, freshness, page hidden/suspended/resume, old/future timestamps, 100+ event timeline retention warning, disconnection reasons, static versus live labeling, 2D equivalent, keyboard/screen-reader/forced-colors/reduced-motion.
- **Integration/contract:** only after transport/handoff is approved; authenticated origin, snapshot/subscribe race, replay/gap recovery, source identity, disconnect/reconnect and stale states.
- **Independent safety:** unknown/unverified/replayed/expired/wrong-scope approvals remain deny/defer; no command or persistent write path from UI.
- **Exit evidence:** test ID, exact test source/revision, approval, command/tool, environment, fixture, actual output/state/error, timestamp, PASS/FAIL/BLOCKED/NOT RUN and known limitation. No aggregate count without underlying result evidence.

### Stage 5 — Independent acceptance and closure

Independent Tester must report every matrix requirement with actual execution evidence. Developer PASS cannot substitute. Architect reconciles findings and residual issues without self-acceptance. Human Owner decides acceptance after reviewing:

- all applicable matrix rows and tests;
- all HIGH/CRITICAL issues fixed or explicitly accepted as residual risk;
- memory remains disabled unless separately approved;
- truthful status and evidence, complete handoff/recovery if integration is in scope;
- backup/recovery only if DB operations are separately authorized;
- no unauthorized changes, dependencies, servers, network, or Phase 2 work.

**Phase 1 closure condition:** Independent evidence is complete, documentation and source status align, no acceptance-critical gap remains, and Owner records explicit acceptance. Until then: **Phase 1 NOT COMPLETE; Phase 2 BLOCKED.**

## 3. Prerequisite dependency table

| Work item | Depends on | Blocks |
|---|---|---|
| Telemetry contract finalization | Manifest authority, source trust, identity/lifecycle, terminal-evidence decisions | Core/UI interoperability and live integration |
| Safety approval contract | Trusted approver, receipt scope, expiry/revocation/replay policy | Any effectful action (none authorized in Phase 1) |
| Persistence design/implementation | Current-scope Memory Persistence is DISABLED by the recorded Option C decision; any future write policy plus data/privacy/retention and schema/recovery approvals | All future persistent Memory/database operations |
| UI final status semantics | Evidence contract, stale/disconnect/truncation decisions | UI terminal/stale claims and independent UI acceptance |
| Source correction | Exact Owner-approved files/scope and approved contract | New matching test target revision |
| Independent tests | Stable approved expected behavior, test scope approval | Phase 1 acceptance |
| Phase 1 acceptance | Completed independent evidence, resolved/reviewed issues, Owner decision | Phase 2 (not authorized here) |

## 4. Completion report format

Future Developer and Tester reports should state: role; exact revision; approved scope and file list; per-requirement status; exact commands/tools/environment and timestamps; test IDs and inputs; actual results and retained evidence; failures/blocked/not-run items; database/package/network/device side effects; deviations; residual risk; and independent/Owner approval status. Never call static inspection or a historical count a runtime PASS.
