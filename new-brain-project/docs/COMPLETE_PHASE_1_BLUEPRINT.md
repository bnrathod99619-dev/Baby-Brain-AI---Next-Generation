STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 1 — Brain Foundation

## Objective and status

Establish a safe, body/UI-independent Core foundation and truthful observability contracts through two parallel workstreams: Brain Core and 3D UI Foundation. Phase 1 includes an independently runnable conceptual 3D shell, module/connection map and read-only telemetry seam; Phase 6 is reserved for full Core/UI integration and advanced visualization. Existing implementation reports a foundation subset, but the integrated Phase 1 capability is not complete.

## Modules and Python-file roles

| Module | Responsibility | Current/recommended location |
|---|---|---|
| Shared contracts | Immutable observation, event, state and action types with validation/versioning. | Existing `src/baby_brain/contracts.py` (reported). |
| Innate Core | Non-learned baseline constraints/allowlist. | Existing `src/baby_brain/innate_core.py` (reported). |
| Safety Governor | Decision-only fail-closed gate; no action execution. | Existing `src/baby_brain/safety.py` (reported). |
| Perception | Text normalization, source/context and quality; later approved sensor adapters. | Existing `src/baby_brain/perception.py` (text-only path; composed by the current Coordinator source). |
| Attention | Bounded priority/novelty from observation and read-only context. | Existing `src/baby_brain/attention.py` (exact-text path; composed by the current Coordinator source; Memory context remains unavailable). |
| Memory System | Explicit-path SQLite storage for episodes, observations, evidence, versions and audit. | Existing `src/baby_brain/memory_store.py` (reported); new schema requires approval. |
| Brain Coordinator | Orchestrate intake, correlate stages and report incomplete stages/errors. | Existing `src/baby_brain/coordinator.py` (reported). |
| Event/telemetry foundation | Record actual state transitions with version, timestamps, IDs and provenance. | Contract responsibility; choose a file only after code audit and approval. |
| 3D UI foundation | Standalone conceptual 3D shell, module/connection map, accessibility, status mapping and read-only telemetry seam; no fake activity. | New `phase1_greenfield/ui/brain-ui/` workstream, parallel with Core after the shared event/read-model contract; no Core process is required for static preview. Framework, runner and dependency approvals remain required. |

## Data, contracts and flow

Input: human-submitted text with provenance/context; future sensors only after explicit consent and approved adapter.

Processing: validate input → preserve source reference/raw input under privacy policy → normalize → assess quality/uncertainty → bounded attention → persist only under approved write policy → emit acceptance event only after commit → coordinator reports remaining stages as `NOT_IMPLEMENTED`/`UNKNOWN`.

Output: observation/cycle result, explicit stage statuses, errors and traceable events. No verified-knowledge promotion, experiment execution, body action, or fabricated neural activity.

Existing logical tables are reported in the database design/status. Future data groups: source, episode, observation, event/audit, policy decision, and module-status/capability manifest. No schema migration or production DB initialization is implied. Event envelope must include applicable `event_id`, type/schema version, UTC timestamp, source module, stream/epoch/sequence when supported, correlation ID, provenance reference, actual status and reason. Snapshot checkpoint and stream need consistency rules before live use.

## Dependencies, safety, failure and recovery

Dependencies: Phase 0 accepted architecture; contracts → modules; coordinator → explicitly injected dependencies. The current greenfield source composes Perception and Attention through `BrainCoordinator` as an in-process Core-to-Core path. This source-level composition is not, by itself, integration verification or Owner acceptance. Memory persistence remains disabled, and no live Core–UI bridge is present; full Core/UI integration belongs to Phase 6. Core must work without Body/UI imports.

**Phase 1 stability and Phase 2 compatibility gate:** Phase 2 design may proceed without formal Phase 1 acceptance, but Phase 2 integration or implementation must not silently change accepted Phase 1 contracts or behavior. Before integration, review compatibility against the actual Phase 1 interfaces, behavior, and regression evidence. Any required Phase 1 change needs a separate Human Owner decision and explicit approval; until then, preserve the Phase 1 baseline and keep the dependent Phase 2 work blocked.

Safety: no external AI/API key, unapproved network, capture without consent, automatic DB creation, unapproved persistent write, unapproved migration, or real-world action. Unknown action/risk fails closed. UI receives read-only actual state; human input/approval uses a separate command boundary.

Failure behavior: invalid input rejects explicitly; store/read/commit failure surfaces an error and does not report accepted persistence; unavailable Safety denies/defer; missing telemetry is `UNKNOWN`/`UNAVAILABLE`, not `IDLE`; disconnected UI does not alter Core state. Recovery preserves source, correlation and transaction boundaries; retry/idempotency policy requires review.

## Testing and acceptance

Focused approved tests: contract/schema validation; immutable payload; input normalization/provenance; malformed/unsupported text; priority bounds and missing context; Safety unknown/deny/defer; coordinator failure/no-success-on-write-error; commit-before-accepted-event; no fabricated status; UI read-only boundary and Core operation with UI absent.

The Architect Agent defines these acceptance conditions; the Tester Agent independently executes the explicitly approved test scope and reports evidence. The Developer Agent does not substitute its own implementation checks for independent validation.

Acceptance evidence: each observed event traces to actual module operation; exact component statuses match implementation evidence; no unapproved write path or UI control path; error/unknown states are explicit; all focused and applicable regression tests have retained results. Do not run tests until scope is approved.

Completion proof: Human Owner accepts test evidence, implementation-status update, module interface map, event coverage and known limitations. Current reported partial modules do not satisfy the integrated Phase 1 exit by themselves.

Downstream: Phase 2 requires integrated observation/memory context, stable contracts and reviewed claim/provenance boundary. Phase 6 performs full UI/Core integration and advanced visualization using actual Phase 1 events plus separately approved read-only bridge and consistency/replay design.

## Human approval gates

Separate approval required for source-code changes, test execution, persistent writes, DB migration, sensors/consent, UI dependencies/runner/assets, Core telemetry bridge/server, and any network/device operation. The decision to begin the UI Foundation workstream in Phase 1 is settled; the technology and execution scope still require approval. Routine persistent-write policy remains unresolved.

### Developer Agent Phase 1 start gate

The Developer Agent may begin Phase 1 only after the Human Owner accepts the Phase 0/Phase 1 blueprint and approves a concrete implementation scope, including the permitted files and data effects. If Phase 1 requires persistent SQLite writes, the Human Owner must first resolve and approve the applicable write policy; otherwise scope the work to avoid persistence and do not claim accepted durable observations. No production database initialization/migration, tests, package installation, server, network or device operation is implied. Test execution is assigned independently to the Tester Agent under its own approved test scope.

Before editing an existing implementation file or proposing a new one, perform the Lock-required read-only audit of current responsibility, dependencies, tested capability, gaps, and retain/update/create recommendation. A new file requires a demonstrated non-duplicate responsibility and separate Human Owner approval.
