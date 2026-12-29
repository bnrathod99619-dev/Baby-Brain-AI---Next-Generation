STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 1 3D UI Foundation Implementation Specification

## 1. Authority and final requirements

This is the Developer Agent's proposed clean-room UI workstream specification. [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md) remains the sole and highest Project Lock and is unchanged. The Human Owner's final UI decisions are captured as requirements; they do not approve any proposed file, dependency, transport, server, test execution or implementation.

The UI workstream starts in parallel with the Brain Core in Phase 1. It is a browser application for Chrome and Edge, initially fully read-only, unable to change Brain Memory or any database, and independently renderable as a static preview without the Core. Runtime activity may be shown only from actual, validated Core telemetry. Unimplemented modules must never be shown as active. Phase 6 owns advanced 3D visualization and full Core/UI integration.

## 2. Phase boundary

### Phase 1 UI Foundation

- Implement the approved browser shell, conceptual 3D scene, module/connection catalog, status mapping, accessible status view and read-only telemetry client interface.
- Provide a standalone static preview with no Core process, database, network telemetry or invented sample activity.
- Define the reader contract and live-mode behavior, but default to disconnected/static mode until an authorized transport provides real telemetry.
- Do not add a user-input form, approval control, memory/database write, action command, Core mutation path or unapproved browser persistence.

### Phase 6

Full Core/UI integration, approved read-only telemetry bridge and replay/resynchronization, approved new anatomical 3D model, richer region interactions, timelines and advanced visualization. Phase 6 extends the Phase 1 UI; it does not start the UI workstream.

## 3. Recommended lightweight web stack

**Recommendation — HUMAN DECISION REQUIRED; not approved or installed.**

| Layer | Recommendation | Reason / limit |
|---|---|---|
| Browser UI | Native HTML and CSS with strict TypeScript modules | Small surface, accessible DOM controls and no UI framework runtime. |
| 3D rendering | Three.js (`three`) | One focused runtime dependency for a conceptual 3D scene and contract graph. Use native WebGL/browser APIs through Three.js; do not add React Three Fiber. |
| Build and local preview | Vite (`vite`), with npm recommended as package manager | Serves/builds the UI separately from Core; static preview does not require Core or a database. Running its local server still requires explicit approval. |
| Type checking | TypeScript (`typescript`) with strict compiler options | Compile-time checks for telemetry/status contracts. |
| HTTP/SSE | Browser-native `fetch` and `EventSource` behind the read-only adapter | No Axios/client dependency; Phase 1 has no live bridge by default. |
| UI framework | None recommended initially | Avoid React/Vue and component libraries until a demonstrated need and Human Owner approval. |
| Unit/component tests | Vitest and a minimal DOM environment are optional Tester tooling | Separate test dependency approval; not needed to author this architecture. |
| Browser tests | Playwright, targeting approved Chrome and Edge installations | Optional independent Tester tooling; browser setup/run needs separate approval. |

Minimum proposed application packages are `three` at runtime and `typescript` plus `vite` for build/preview. Test packages are separate optional tooling and are not part of the application runtime. npm and its `package-lock.json` are recommended, not selected. Exact versions, package manager, license review, lockfile and any additional dependency are `HUMAN DECISION REQUIRED`. No package is installed or server started by this task.

## 4. UI modules and data flow

### 4.1 UI module responsibilities

| UI module | Responsibility |
|---|---|
| Browser shell / mode selector | Start in `STATIC_PREVIEW`; show a persistent static/no-live-data banner; enter live mode only after telemetry validation. No input or approval controls in Phase 1. |
| 3D scene renderer | Render conceptual nodes and contract edges; provide accessible selection and a 2D text fallback. Phase 1 geometry is not an anatomical model. |
| Region catalog | Map each Core module ID to one stable conceptual visual descriptor, label and accessible text. |
| Connection graph | Render only allowlisted typed contracts; represent structure statically and actual event flow only with matching evidence. |
| Read-only telemetry client | Consume snapshot, capability manifest and ordered event stream through read-only methods only; report disconnected, stale and invalid conditions. |
| Status mapping and panel | Map trusted implementation/operational status and reason into explicit text/icon/shape cues, never color alone. |
| Activity timeline | Show only actual event references, timestamps, module IDs and correlation IDs from validated telemetry. |
| Accessibility/status table | Provide keyboard-accessible module list, status text, Gujarati-friendly labels and a 2D fallback independent of WebGL. |

### 4.2 Module-to-region mapping

Names below are functional metaphors, not biological equivalence. Static geometry is not activity.

| Core module | Conceptual scene element | Permitted runtime detail |
|---|---|---|
| Perception | Outer input node | Actual accepted/rejected input event and provenance-safe source reference. |
| Attention | Focal ring | Actual assessment/routing result and rationale; no activity halo without an event. |
| Innate Core | Fixed baseline node | Actual policy version/read event if emitted; no mutable policy visual. |
| Safety Governor | Guard/gate node | Actual `ALLOW`/`DENY`/`DEFER` decision with request reference; UI cannot generate approval. |
| Memory Foundation | Layered store node | Only an authorized, sanitized read/commit projection; write appears committed only after Core commit. No UI write controls. |
| Brain Coordinator | Central routing hub | Actual cycle/stage events; no inferred downstream progress. |
| Event/Telemetry Foundation | Peripheral event relay | Actual stream/cursor/freshness/gap state; transport heartbeat is not neural activity. |
| 3D UI Foundation | External shell/overlay | Local render/connection state only; it is not a Core module or brain region. |

### 4.3 Data flow

```text
STATIC_PREVIEW:
Browser shell → static module catalog + static CONTRACT graph → visible no-live-data state
                  (no Core, DB, mock events or external requests)

LIVE_READ_ONLY (only after approved Phase 6 transport exists):
Core-owned events/capabilities → read-only telemetry projection → UI reader
                               → schema/freshness/sequence validation
                               → status panel + event-linked scene/timeline
```

In Phase 1 the live reader defaults to `DISCONNECTED`; no live Core bridge is implied. A separate local static-preview runner may be required to serve browser assets; its tool, package and execution need explicit Human Owner approval. It is not a Core server or telemetry bridge.

## 5. Telemetry interface and truthful status behavior

The Core is authoritative for implementation capability, operational status and event creation. The browser consumes a versioned read model using only these conceptual methods:

```text
readSnapshot()                    → snapshot + cursor + freshness/consistency
readCapabilities()                → module manifest + version + evidence source
subscribe(afterCursor)            → actual ordered events + explicit stream errors
```

The UI interface has no `write`, `submit`, `approve`, `execute`, `delete`, SQL, migration, Safety-policy or Body method. For eventual HTTP/SSE integration, the proposed read surface is limited to `GET /api/v1/snapshot`, `GET /api/v1/capabilities`, and a GET/SSE event stream. These are Phase 6 protocol candidates, not implemented endpoints or permission to start a server. No `POST`, `PUT`, `PATCH` or `DELETE` route is exposed to the UI origin.

| State | Required evidence and display |
|---|---|
| `NOT_IMPLEMENTED` | Valid Core-owned manifest explicitly declares the module unimplemented. Never inferred from silence. |
| `UNAVAILABLE` | Core/reader is disconnected or data cannot be retrieved. |
| `UNKNOWN` | Manifest, module ID, schema or status is missing or invalid. |
| `STALE` | Expired freshness bound, sequence gap, overflow, restart or unresolved replay. |
| `IDLE` | Explicit current Core state or trusted snapshot says idle; absence of events is insufficient. |
| `ACTIVE`, `COMPLETED`, `FAILED` | Actual event/state with module ID, timestamp and correlation/event reference. |
| `STATIC_PREVIEW` | Static conceptual scene and `CONTRACT` edges only; persistent `STATIC / NO LIVE CORE TELEMETRY` label and no runtime markers. |
| `LIVE_READ_ONLY` | Enter only after valid manifest/snapshot and a consistent ordered event stream; show evidence and freshness for each active marker. |

Invalid, stale or disconnected data must clear/freeze activity indicators and surface the appropriate status; it must not fall back to `ACTIVE` or `IDLE`. Test fixtures may be used inside isolated tests only, never as application runtime/demo telemetry.

## 6. Read-only security architecture

The following are hard acceptance requirements, not optional UI conventions:

1. **No direct storage access:** Browser bundle has no SQLite/database package, DB path, DB credential, filesystem writer, Core `MemoryStore` import or SQL interface.
2. **No browser persistence:** Phase 1 UI stores no Brain data in `localStorage`, `sessionStorage`, IndexedDB, Cache API or service-worker storage. Ephemeral rendering state is in memory only.
3. **Separate reader capability:** UI receives a `ReadOnlyTelemetryReader` object/client with only the three read operations in Section 5. No write-capable Core service/client is injected.
4. **Read-only server boundary in Phase 6:** Any bridge exposed to UI is a distinct projection service with no write-capable DB connection and no mutation routes. If sanitized memory projections are later approved, they remain read-only and do not provide a DB handle to the browser.
5. **Transport restrictions:** Only same-origin or explicitly allowlisted telemetry origin; no wildcard CORS, no credentials/secrets embedded in the bundle, no arbitrary URL input. Exact origin/auth/TLS policy is `HUMAN DECISION REQUIRED`.
6. **Browser content policy:** Recommend a restrictive Content Security Policy, no inline/eval scripts, no unapproved external scripts/assets, and a narrowly scoped `connect-src` for the approved telemetry origin only.
7. **No user mutation paths:** Phase 1 has no memory edit, delete, submit, approve, execute, policy-edit or action UI. Read views do not imply permission to change data.
8. **Auditable negative capability:** Independent tests verify UI method allowlist, absence of storage APIs/DB imports, blocked mutation-method requests, no write route in the bridge contract, and unchanged DB state across read-only UI operations. Server/DB tests apply only once that separately approved bridge exists.

If a later architecture cannot enforce this separation at the service boundary, live telemetry integration is blocked; UI-only button hiding is not sufficient security.

## 7. Developer Agent file-by-file specification

All paths are relative to `new-brain-project/`. Every item below is proposed and needs explicit file/scope approval before creation. `package-lock.json` is generated only after package approval; no installation is authorized here.

| Exact proposed file | Purpose and responsibilities | Acceptance criteria |
|---|---|---|
| `phase1_greenfield/ui/brain-ui/package.json` | Declare only approved `three` runtime and `typescript`/`vite` build dependencies plus standalone preview/build scripts. | Approved exact versions/licenses; no database, network client, UI framework or unapproved dependency; no install/run as part of this task. |
| `phase1_greenfield/ui/brain-ui/package-lock.json` | Lock the approved package graph reproducibly. | Generated only after manifest approval; no unexpected/transitive package or registry source; reviewed before use. |
| `phase1_greenfield/ui/brain-ui/tsconfig.json` | Enable strict TypeScript checking, DOM types and module settings. | Type checking rejects invalid module/status/event fields; no unchecked escape hatches. |
| `phase1_greenfield/ui/brain-ui/vite.config.ts` | Configure browser-only build and local static-preview runner; no Core proxy by default. | Preview works without Core; build has no injected secrets/backend write proxy; server is never started without approval. |
| `phase1_greenfield/ui/brain-ui/index.html` | Browser document shell, viewport metadata, CSP delivery hook and accessible root node. | Chrome/Edge load shell; safe defaults; static-mode banner/root exists even if WebGL fails. |
| `phase1_greenfield/ui/brain-ui/src/main.ts` | Bootstrap the UI in `STATIC_PREVIEW` and initialize optional read-only client only when explicitly configured. | No Core startup, DB connection, automatic live mode or fabricated events. |
| `phase1_greenfield/ui/brain-ui/src/app.ts` | Own view composition, mode state and explicit connection/error messages. | Only `STATIC_PREVIEW`, `DISCONNECTED` or verified `LIVE_READ_ONLY`; no action/mutation controls. |
| `phase1_greenfield/ui/brain-ui/src/brain/brainScene.ts` | Render conceptual Three.js nodes/edges and provide a non-WebGL fallback hook. | All module visuals are selectable/accessibly labelled; static edges do not animate as activity; no unlicensed anatomical asset. |
| `phase1_greenfield/ui/brain-ui/src/brain/regionCatalog.ts` | Define stable module IDs, conceptual geometry/labels and accessible descriptions. | Every Phase 1 module appears exactly once; UI is marked external, not Core; no missing/unknown module is silently hidden. |
| `phase1_greenfield/ui/brain-ui/src/brain/connections.ts` | Define allowlisted edges by ID, source/target, direction and `CONTRACT` label. | Every edge maps to a documented interface; no UI-to-Core command/write edge; no invalid endpoint. |
| `phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts` | Define versioned read-only TypeScript DTOs for snapshot, capability manifest, cursor, event and stream error. | Matches the approved Core contract; no mutation or command types; rejects unknown/incompatible schema. |
| `phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts` | Implement the read-only adapter seam and disconnected default; later approved transport may implement the same interface. | Exposes snapshot/capability/subscription reads only; disconnected mode returns explicit `UNAVAILABLE`; no request other than allowlisted GET/SSE. |
| `phase1_greenfield/ui/brain-ui/src/status/statusMapping.ts` | Map trusted implementation/operational status into explicit text, icon/shape and freshness labels. | `NOT_IMPLEMENTED`, `UNAVAILABLE`, `UNKNOWN`, `STALE`, `IDLE`, `ACTIVE`, `COMPLETED`, `FAILED` remain distinct and evidence-backed. |
| `phase1_greenfield/ui/brain-ui/src/status/moduleStatusPanel.ts` | Render selected module status, reason, timestamp and evidence reference. | No active state without actual event/snapshot; keyboard accessible; status does not rely on color alone. |
| `phase1_greenfield/ui/brain-ui/src/timeline/activityTimeline.ts` | Render actual ordered event references and timestamps. | No synthetic events; gaps/stale sequence are visible; preserves event-to-module traceability. |
| `phase1_greenfield/ui/brain-ui/src/accessibility/statusTable.ts` | Render a Gujarati-friendly, keyboard-accessible 2D module/status fallback. | Usable when WebGL is unavailable; labels, status and freshness are available without color or 3D. |
| `phase1_greenfield/ui/brain-ui/src/styles/brain.css` | Provide responsive layout, focus visibility, reduced-motion and status styling. | Static/live distinction remains visible; reduced-motion and high-contrast cues work; no animation implies activity. |

The UI file list is clean-room and separate from Core. New model/assets, memory browser, command controls, browser storage, additional packages, API bridge, server and deployment files are excluded unless separately specified and approved.

## 8. Independent Tester Agent requirements

The Tester Agent owns independent test authorship and execution after a separate Human Owner test approval. Do not copy old tests, fixtures, output or UI assets.

Proposed UI test paths:

```text
phase1_greenfield/tests/ui/region_catalog.test.ts
phase1_greenfield/tests/ui/connections.test.ts
phase1_greenfield/tests/ui/brain_scene.test.ts
phase1_greenfield/tests/ui/status_mapping.test.ts
phase1_greenfield/tests/ui/telemetry_reader.test.ts
phase1_greenfield/tests/ui/static_preview.test.ts
phase1_greenfield/tests/ui/read_only_security.test.ts
phase1_greenfield/tests/ui/browser_compatibility.spec.ts
```

Independent requirements:

- Launch in standalone mode with Core absent and no external network calls; prove no runtime events/activity are fabricated.
- Verify region/catalog completeness, unique module IDs, edge allowlist and no UI-to-Core write/command edge.
- Verify scene initialization, static geometry/edges, WebGL fallback and no activity animation without event evidence.
- Exercise all valid/invalid status mappings, including no-event, unimplemented manifest, disconnected, schema mismatch, stale cursor, gap, overflow and restart.
- Confirm actual event markers carry event/module/correlation/time provenance and are removed/frozen when freshness is lost.
- Assert no DB imports/packages/credentials, no browser persistent-storage use, and no UI code path to memory mutation.
- Instrument the reader/network boundary; reject any write method and confirm only approved GET/SSE read operations are possible.
- If an approved read-only bridge is introduced later, independently verify it has no mutation route/write-capable DB handle and that UI reads leave database state unchanged.
- Test keyboard operation, Gujarati-friendly labels, non-color status, reduced motion and 2D fallback.
- Test supported Chrome and Edge versions; exact minimum versions are `HUMAN DECISION REQUIRED`.
- Report unit/component results separately from browser/bridge tests. Browser install, server and network use require explicit approval.

Suggested Tester-only tooling is Vitest for isolated UI logic and Playwright for browser tests. These are recommendations only; exact tools and installation need separate approval.

## 9. UI acceptance criteria

Phase 1 UI Foundation is acceptable only when:

1. The browser app can render its conceptual static shell independently of Core and database.
2. The static banner is unmistakable; the disconnected UI has no live activity markers or fake data.
3. All Core modules have conceptual representations and all edges match approved contracts.
4. `LIVE_READ_ONLY` is impossible without a valid actual Core manifest/snapshot/event stream.
5. Unimplemented modules cannot be shown `ACTIVE`; missing evidence resolves to `UNAVAILABLE`, `UNKNOWN` or `STALE`.
6. The UI has no database handle, write API, mutation request, policy/approval/action control or persistent browser storage.
7. Core remains unaffected by UI start, render failure or disconnect.
8. Chrome and Edge compatibility is demonstrated by the Tester under approved browser scope.
9. Phase 6 integration/advanced visualization is not misreported as a Phase 1 capability.

## 10. HUMAN DECISION REQUIRED and implementation gate

The following are not resolved by the final requirements and must not be silently selected:

1. Approve this exact UI file list and the `phase1_greenfield/` root.
2. Approve the recommended native TypeScript + Three.js + Vite stack, exact versions, package manager, licenses and lockfile.
3. Approve the local static-preview runner and its execution; this task starts no server.
4. Approve the Phase 6 telemetry transport, exact origin/CORS/authentication/TLS policy and any read-only memory projection.
5. Approve the data fields the UI may display, privacy/redaction/retention limits and freshness thresholds.
6. Approve the new 3D model and asset licensing/provenance for Phase 6.
7. Approve Tester tools, dependency installation, test/browser execution and any bridge/server tests.

**UI Developer start status: NOT READY.** The architecture recommends a lightweight stack but does not approve it. This document and all proposed files remain `DRAFT / NOT APPROVED`.
