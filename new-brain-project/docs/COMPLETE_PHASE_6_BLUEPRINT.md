STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 6 — Full 3D Holographic UI & System Integration

## Objective and status

Complete integration of the 3D UI Foundation that starts in parallel with Brain Core in Phase 1. Phase 6 adds the approved live read-only Core telemetry transport, consistency/replay handling, new provenance-reviewed anatomical model and advanced visualization, making every implemented/unimplemented module and actual event state inspectable in an accessible, Gujarati-friendly interface. No UI, GLB model, bridge or live telemetry is reported implemented. This phase is not permission to reuse the existing root `model.glb` or old project assets.

## Modules and UI-file roles

| Module | Responsibility | Candidate file/package role |
|---|---|---|
| Core event producers | Emit truthful versioned events and state transitions for real operations. | Each module's event interface; no telemetry fabricated by UI. |
| Read-only telemetry bridge | Provide consistent snapshot + bounded ordered stream/replay to authorized reader. | Separate bridge/service; server/network approval required. |
| Capability/status manifest | State what is implemented and observable, with version and evidence source. | Read-only Core-owned manifest; unknown manifest → `UNKNOWN`. |
| UI data client/store | Validate schema, checkpoint, sequence, freshness and error state; UI state only. | Frontend typed client/store. |
| 3D brain scene | New provenance-reviewed model, 360° rotate/zoom, conceptual region selection. | UI rendering layer; region names are functional labels, not biological equivalence. |
| Operator dashboard | Gujarati-friendly experience submission, memory/knowledge inspection, timeline, error and approval review. | Separate validated command/input channel; no direct Core/DB control. |
| Accessibility / fallback | Keyboard controls, non-color status, reduced motion, readable 2D data view. | Frontend presentation layer. |

## Data and communication

Inputs: trusted event envelopes/snapshot with `stream_id`, `epoch_id`, contiguous sequence scope, consistent checkpoint, timestamp, module ID, correlation ID, actual status, reason and provenance; static region metadata; explicit capability manifest.

Handoff: subscribe/buffer before snapshot; apply consistent checkpoint `C`; replay/consume contiguous events `C+1…H`; transition to live `H+1`. Gap, out-of-order/conflicting duplicate, overflow, epoch change, stale freshness, missing replay or inconsistent snapshot → `STALE`, `UNKNOWN` or `UNAVAILABLE`, not fabricated state. No event does not imply `IDLE`; transport heartbeat does not imply neural activity.

Operator input and approvals are separate from read-only telemetry. The UI can request a human-initiated experience through a validated command boundary but must not write database, change Safety policy, execute an experiment, or control a body. Use only actual identifiers and event references.

## Safety, error handling and recovery

No private raw sensor text in general telemetry; display only permission-scoped data. No `approved=true` UI flag can authorize execution. Core operation is unaffected by UI disconnect. No activity glow/pulse unless supported by real event/state; static visual decoration must be labeled static. `ACTIVE`, `IDLE`, `COMPLETED`, `FAILED`, `NOT_IMPLEMENTED`, `STALE`, `UNKNOWN`, `UNAVAILABLE` are distinct and evidence-backed.

On disconnect or gap, freeze/mark stale, attempt only approved read-only resynchronization, and surface explicit recovery status. If no consistent checkpoint is obtained, do not claim freshness. If bridge auth/origin/availability is uncertain, block data/action channel per policy. Asset/license/provenance uncertainty blocks model integration.

## Testing and acceptance

Focused tests: event-to-region correlation; no-event/no-active indicator; trusted manifest status; stale/gap/reconnect/checkpoint/watermark/duplicate/epoch cases; telemetry redaction; invalid schema/version; Core unaffected by UI failure; no UI path to database/Safety/body; human approval separation; Gujarati labels, keyboard/accessibility, reduced motion, fallback, 360° rotation/zoom under approved browser test scope.

Acceptance: every visible activity has a traceable real Core source and time; unimplemented components are visibly `NOT_IMPLEMENTED`; stale/unavailable states are truthful; all Core-to-UI data is read-only; operator sees memory, learning/verification and errors without reading Python. Browser execution, server and dependency installation require separate approval.

Downstream: Phase 7 requires approved bridge/asset provenance, event coverage and resynchronization evidence. UI display must not be used as evidence that the underlying capability is scientifically valid.

## Human approval gates

Separate approvals for model creation/asset licensing, frontend code and dependencies, browser tests, bridge/server, local network/origin/auth policy, persistent input submission, telemetry privacy, operator approval workflow and any device action. The conceptual UI shell, module/connection map, status vocabulary, accessibility foundation and read-only adapter seam begin in Phase 1 as a parallel workstream; Phase 6 does not start the UI, but delivers full Core integration and advanced visualization.
