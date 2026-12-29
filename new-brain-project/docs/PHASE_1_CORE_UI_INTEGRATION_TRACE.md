# Phase 1 Core–UI Integration Trace

**DRAFT — OWNER REVIEW REQUIRED**

## Correction-pass update

The findings below are a historical source trace and include pre-correction observations. Current Phase 1 source adds `stream_exhausted` to schema-v2 Python snapshots/batches and TypeScript snapshot/batch contracts; Python keeps the 50th event readable and marks a duplicate ID stale; and the UI presents per-correlation cycle outcomes without selecting an aggregate when more than one exists. `ModuleStatus` carries correlation identity; ACTIVE and terminal states require correlation plus a UTC observation time. The UI preserves UNKNOWN and UNAVAILABLE, marks only timestamped prior evidence STALE, and warns when its 100-event display history truncates. These UI rules now have focused offline Node unit tests.

The integration classification is unchanged: **NOT CONNECTED**. `main.ts` still uses the disconnected reader, and no transport, serializer, server, or browser runtime verification was added. Targeted unit tests passed, but they do not prove Core–UI runtime behavior; see [`IMPLEMENTATION_STATUS.md`](IMPLEMENTATION_STATUS.md).

## Bottom line in simple Gujarati

**હાલ Python Core events browser UI સુધી આપમેળે પહોંચતા નથી.** Core પાસે processની અંદર event રાખવા અને વાંચવા માટેના Python methods છે. UI પાસે TypeScript reader interface અને disconnected default છે. આ બંને વચ્ચેનો adapter, server/transport અથવા data conversion path આ inspected sourceમાં મળ્યો નથી. તેથી UIમાં Coreની live સ્થિતિ દેખાય છે એવો દાવો કરવો યોગ્ય નથી.

## Requested path: actual code path by stage

| Stage | Source and what the code does | Status |
|---|---|---|
| 1. Core operation creates event | `Perception.process` returns events; `Attention.assess` returns one event; `SafetyGovernor.evaluate` returns a decision event. `BrainCoordinator` calls these and publishes them. Evidence: [perception.py:38](../phase1_greenfield/src/baby_brain/perception.py#L38), [attention.py:26](../phase1_greenfield/src/baby_brain/attention.py#L26), [safety_governor.py:37](../phase1_greenfield/src/baby_brain/safety_governor.py#L37), [coordinator.py:106](../phase1_greenfield/src/baby_brain/coordinator.py#L106). | Source-level Core work exists; no runtime claim. |
| 2. Core event contract | `CoreEvent` includes `event_id`, type, module ID, correlation ID, UTC time, status, payload and optional stream/epoch/sequence. `create_event` makes unpublished events. Evidence: [contracts.py:310](../phase1_greenfield/src/baby_brain/contracts.py#L310), [contracts.py:498](../phase1_greenfield/src/baby_brain/contracts.py#L498). | Implemented as Python data contract; no wire format. |
| 3. Core telemetry publish | Coordinator invokes `InMemoryEventTelemetry.publish`; telemetry sequences event and records it in bounded in-memory storage. Evidence: [coordinator.py:77](../phase1_greenfield/src/baby_brain/coordinator.py#L77), [coordinator.py:108](../phase1_greenfield/src/baby_brain/coordinator.py#L108), [event_telemetry.py:167](../phase1_greenfield/src/baby_brain/event_telemetry.py#L167). | In-process source path exists; not a network broadcast. |
| 4. Core read projection | `read_only_view()` returns `_ReadOnlyTelemetryView`, whose Python methods return snapshot, capabilities and batches. Evidence: [event_telemetry.py:32](../phase1_greenfield/src/baby_brain/event_telemetry.py#L32), [event_telemetry.py:279](../phase1_greenfield/src/baby_brain/event_telemetry.py#L279), [contracts.py:485](../phase1_greenfield/src/baby_brain/contracts.py#L485). | Python-only reader boundary; no observed caller in UI. |
| 5. Shared/wire contract to UI | UI declares its own TypeScript `TelemetryEvent`, `TelemetrySnapshot`, `CapabilityManifest`, and async `ReadOnlyTelemetryReader` contract. Evidence: [contracts.ts:40](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L40), [contracts.ts:53](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L53), [contracts.ts:89](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L89). | **No actual Python-to-TypeScript mapper/transport found.** Python names/objects and TS async camelCase shapes differ. |
| 6. UI reader | `DisconnectedTelemetryReader.readSnapshot/readCapabilities/subscribe` return unavailable and explanatory reasons. Evidence: [telemetryReader.ts:12](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L12), [telemetryReader.ts:27](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L27). | Implemented disconnected adapter only; no Core connection. |
| 7. App entry | `main.ts` calls `mountApp(root)` without a reader. `mountApp` defaults to `new DisconnectedTelemetryReader()`. Evidence: [main.ts:9](../phase1_greenfield/ui/brain-ui/src/main.ts#L9), [app.ts:26](../phase1_greenfield/ui/brain-ui/src/app.ts#L26). | Current launch path stays disconnected/static. |
| 8. UI validation and state | If an external caller injects a custom reader, `mountApp` requests capability + snapshot concurrently, checks both, then can subscribe. It requires sequence zero and no active/terminal snapshot statuses; the handshake cursor must match. Evidence: [app.ts:120](../phase1_greenfield/ui/brain-ui/src/app.ts#L120), [app.ts:426](../phase1_greenfield/ui/brain-ui/src/app.ts#L426), [app.ts:491](../phase1_greenfield/ui/brain-ui/src/app.ts#L491). | Conditional code exists, but current app supplies no such reader. |
| 9. Visible components | Event callback updates per-module status, then renders module list and 2D table; timeline receives events. Static 3D scene is rendered independently and labels glow/lines as non-activity. Evidence: [app.ts:364](../phase1_greenfield/ui/brain-ui/src/app.ts#L364), [app.ts:411](../phase1_greenfield/ui/brain-ui/src/app.ts#L411), [moduleStatusPanel.ts:5](../phase1_greenfield/ui/brain-ui/src/status/moduleStatusPanel.ts#L5), [activityTimeline.ts:3](../phase1_greenfield/ui/brain-ui/src/timeline/activityTimeline.ts#L3), [app.ts:39](../phase1_greenfield/ui/brain-ui/src/app.ts#L39). | Rendering code exists; no live data reaches it in the current entry flow. |

## Source-level flow diagram

```text
Python caller
  └─ BrainCoordinator.run_cycle(InputEnvelope)
       ├─ Perception.process → Observation + CoreEvent
       ├─ Attention.assess → UNKNOWN assessment + CoreEvent
       └─ InMemoryEventTelemetry.publish(CoreEvent)
            └─ Python read_only_view()
                 └─ [MISSING: serialization / transport / UI adapter]

main.ts
  └─ mountApp(root) [no reader passed]
       └─ DisconnectedTelemetryReader
            ├─ snapshot: UNAVAILABLE
            ├─ manifest: UNAVAILABLE
            └─ subscribe: UNAVAILABLE

[If a reader were injected in another caller only:]
reader callbacks → app event/cycle state → module status panel + 2D table + timeline
```

This is a source trace only. No UI was launched to observe it.

## Core–UI contract mismatches and defects

1. **Snapshot-to-subscription handoff remains restricted:** UI accepts only a fresh, non-exhausted sequence-zero snapshot with no ACTIVE or terminal module statuses. There is no atomic snapshot/replay/resync path or snapshot cycle ledger. An existing stream therefore cannot be handed off to the UI; this is a current limitation, not evidence of a connected reader. Evidence: [app.ts:126](../phase1_greenfield/ui/brain-ui/src/app.ts#L126), [contracts.py:410](../phase1_greenfield/src/baby_brain/contracts.py#L410).
2. **No transport or adapter:** Python contracts/methods remain synchronous and snake_case; UI contracts are asynchronous and use their own TypeScript shapes. No serializer, adapter, transport, or localhost service was found. Evidence: [contracts.py:485](../phase1_greenfield/src/baby_brain/contracts.py#L485), [contracts.ts:89](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L89), [main.ts:9](../phase1_greenfield/ui/brain-ui/src/main.ts#L9).
3. **History is bounded, not complete:** a Python Stream accepts at most 50 unique event IDs and does not roll over; event 51 is rejected and the exhaustion flag is separate from freshness. It tracks at most 10 incomplete concurrent correlations and expires ACTIVE evidence after 60 seconds using monotonic time. The browser timeline retains at most 100 events and now labels dropped history. Snapshot module statuses are not a complete event/cycle ledger, and no persistent history or restart recovery exists. Evidence: [event_telemetry.py:22](../phase1_greenfield/src/baby_brain/event_telemetry.py#L22), [event_telemetry.py:176](../phase1_greenfield/src/baby_brain/event_telemetry.py#L176), [app.ts:403](../phase1_greenfield/ui/brain-ui/src/app.ts#L403), [activityTimeline.ts:31](../phase1_greenfield/ui/brain-ui/src/timeline/activityTimeline.ts#L31).
4. **Freshness and disconnect semantics are source-tested, not browser-tested:** UNKNOWN and UNAVAILABLE remain distinct; only implemented statuses with a prior observation timestamp are marked STALE after live evidence is lost. The default reader returns UNAVAILABLE and does not expose write methods. The focused Node tests cover these pure functions and reader behavior, but do not exercise browser lifecycle, UI rendering, or an injected live reader. Evidence: [statusMapping.ts:1](../phase1_greenfield/ui/brain-ui/src/status/statusMapping.ts#L1), [telemetryReader.ts:12](../phase1_greenfield/ui/brain-ui/src/telemetry/telemetryReader.ts#L12).
5. **3D visualization remains static by design:** nodes, glow, and contract lines are conceptual and are not driven by Core events or module status. The UI labels this explicitly; status is shown in separate panels. No live 3D telemetry synchronization is implemented or claimed. Evidence: [app.ts:39](../phase1_greenfield/ui/brain-ui/src/app.ts#L39), [brainScene.ts:112](../phase1_greenfield/ui/brain-ui/src/brain/brainScene.ts#L112).

## Offline and local-origin boundary

The inspected entry HTML uses same-origin CSP sources, including `connect-src 'self'`; UI source inspection found no fetch, WebSocket, EventSource, XHR, or beacon call. The entry point imports the local UI app and supplies no telemetry reader, so its default behavior is disconnected. This is static source evidence only: no server, browser, network monitor, or runtime offline test was started, and no localhost Core transport exists. The CSP permits same-origin connections if a future local service is configured; it does not itself prove the application is 100% offline or provide a read-only transport.

The current 3D view is an interactive static rendering (rotate/zoom/select), not a live sensor or activity display. The Core reader is read-only and in-memory; the browser default reader is disconnected. No database or persistence path was exercised.

## What is genuinely connected today?

- **Core-to-Core:** source-level Coordinator calls Perception and Attention and publishes to in-memory telemetry; Safety is used for a persistence decision pathway. The Innate Core is called by Safety, but it does not independently publish an event. Memory is queried for status only and remains disabled.
- **Core-to-UI:** no connected runtime path was found. UI `LIVE_READ_ONLY` is conditional on a supplied reader and passing validation, but `main.ts` supplies none.
- **UI component-to-component:** app state/render functions update status panel, accessible table, and timeline from the supplied reader callback. Static 3D graph selection maps catalog node IDs to explanatory text; it is not an anatomical model or Brain activity sensor.

## Recommended next inspection/fix decision

Phase 1 continues to preserve disconnected/static behavior; no live integration is implemented here. Any future transport or live 3D synchronization requires separate Owner authorization and must follow the approved phase boundary. Before that work, the Owner must approve producer trust, serialization/schema mapping, snapshot completeness, correlation/evidence linkage, ordering/gap recovery, freshness, and independent integration tests.
