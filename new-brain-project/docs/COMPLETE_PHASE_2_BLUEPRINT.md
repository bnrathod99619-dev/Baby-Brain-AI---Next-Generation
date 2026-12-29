# Phase 1 Core–UI Integration Trace

**DRAFT — OWNER REVIEW REQUIRED**

**Read-only correction note:** The current source was checked for the correlation-contract claim below. A separately approved local static preview later confirmed the UI renders while disconnected; it did not test a Core bridge. The other UI findings in this draft remain audit observations that must be revalidated before Phase 6 integration.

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

1. **Correlation contract is present in current source:** Python `ModuleStatus` has an optional `correlation_id` and requires it plus an observation timestamp for `ACTIVE`, `COMPLETED`, and `FAILED`. The UI validator also requires correlation and a timestamp for those statuses. This is contract-level evidence only; no live Python-to-TypeScript mapper or transport exists. Evidence: [contracts.py:285](../phase1_greenfield/src/baby_brain/contracts.py#L285), [contracts.ts:251](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L251).
2. **Sequence-zero gate prevents existing-stream handoff:** UI rejects any valid snapshot with sequence other than zero and any snapshot showing ACTIVE/COMPLETED/FAILED. There is no snapshot ledger or replay/resync path here. Evidence: [app.ts:126](../phase1_greenfield/ui/brain-ui/src/app.ts#L126).
3. **No transport or adapter:** Python protocol is synchronous/snake_case while UI interface is asynchronous/camelCase; no conversion code or bridge was found. Evidence: [contracts.py:485](../phase1_greenfield/src/baby_brain/contracts.py#L485), [contracts.ts:89](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts#L89), [main.ts:9](../phase1_greenfield/ui/brain-ui/src/main.ts#L9).
4. **Timeline history truncation:** after 100 events the oldest is removed without a gap/truncated-history label. Evidence: [app.ts:364](../phase1_greenfield/ui/brain-ui/src/app.ts#L364).
5. **Disconnect status semantics:** `staleStatuses` maps every implemented module to STALE, regardless of whether it had valid prior proof; a disconnect can therefore create a stale label without per-module historical evidence. Evidence: [app.ts:534](../phase1_greenfield/ui/brain-ui/src/app.ts#L534).
6. **Static paths are not live Core messages:** `connections.ts` holds fixed conceptual relationships; `brainScene.ts` draws the fixed connections and nodes. They do not consume Core events. Evidence: [connections.ts:13](../phase1_greenfield/ui/brain-ui/src/brain/connections.ts#L13), [brainScene.ts:112](../phase1_greenfield/ui/brain-ui/src/brain/brainScene.ts#L112).

## What is genuinely connected today?

- **Core-to-Core:** source-level Coordinator calls Perception and Attention and publishes to in-memory telemetry; Safety is used for a persistence decision pathway. The Innate Core is called by Safety, but it does not independently publish an event. Memory is queried for status only and remains disabled.
- **Core-to-UI:** no connected runtime path was found. UI `LIVE_READ_ONLY` is conditional on a supplied reader and passing validation, but `main.ts` supplies none.
- **UI component-to-component:** app state/render functions update status panel, accessible table, and timeline from the supplied reader callback. Static 3D graph selection maps catalog node IDs to explanatory text; it is not an anatomical model or Brain activity sensor.

## Recommended next inspection/fix decision

The current Master Plan assigns full Core/UI integration to Phase 6. Preserve the disconnected Phase 1 behavior; this trace does not authorize a bridge or server. Before Phase 6 transport, approve producer trust, serialization/schema mapping, snapshot completeness, correlation/evidence linkage, ordering/gap recovery, freshness, and independent integration tests.
