# Phase 1 Module-by-Module Status

**DRAFT — OWNER REVIEW REQUIRED**

## How to read this report

The module list is the seven official Phase 1 Core modules. Each status is based on source inspection only. All modules have the qualifier **NOT VERIFIED** because no tests or runtime operations were performed. `PARTIALLY IMPLEMENTED` describes actual code scope, not acceptance.

The files exist under `new-brain-project/phase1_greenfield/src/baby_brain/`. The package also contains shared `contracts.py` and an inert `__init__.py`; neither is an eighth official Core module. The package initializer's no-I/O statement is at [__init__.py:1](../phase1_greenfield/src/baby_brain/__init__.py#L1).

## 1. Perception — `perception.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** આ module માણસે આપેલું લખાણ તપાસીને Unicode NFC સ્વરૂપમાં ગોઠવે છે અને observation બનાવે છે. લખાણનો દાવો સાચો છે કે વિશ્વસનીય છે તે નક્કી કરતું નથી.
- **File / existence:** Exists: [perception.py](../phase1_greenfield/src/baby_brain/perception.py).
- **Classes/functions:** `PerceptionResult` with invariant check; `Perception.process(envelope, correlation_id=None)`.
- **Input:** `InputEnvelope` and optional correlation ID. Contract validation for envelope fields is in [contracts.py:158](../phase1_greenfield/src/baby_brain/contracts.py#L158).
- **Output:** `PerceptionResult` contains exactly one of `Observation` or `OperationError`, plus event tuple; result invariant is [perception.py:23](../phase1_greenfield/src/baby_brain/perception.py#L23).
- **Actually implemented:** rejects wrong envelope type and empty/whitespace text; NFC-normalizes content; creates TEXT observation with source/context/timestamp; emits COMPLETED or FAILED event. Source: [perception.py:38](../phase1_greenfield/src/baby_brain/perception.py#L38), [perception.py:50](../phase1_greenfield/src/baby_brain/perception.py#L50), [perception.py:65](../phase1_greenfield/src/baby_brain/perception.py#L65), [perception.py:81](../phase1_greenfield/src/baby_brain/perception.py#L81).
- **Genuinely functional operations:** Source has concrete normalization and result construction, not a placeholder. Not runtime-tested.
- **Cannot do / incomplete:** no image/audio/sensor input, semantic interpretation, truth/claim verification, source authentication or visible size/resource cap in the inspected code. Quality is set to ACCEPTED for nonempty text; that means accepted as input, not verified as true.
- **Actual module communication:** Directly called by `BrainCoordinator._run_started_cycle`; it returns events which Coordinator publishes. It has no direct telemetry object or UI dependency. Source: [coordinator.py:106](../phase1_greenfield/src/baby_brain/coordinator.py#L106), [coordinator.py:108](../phase1_greenfield/src/baby_brain/coordinator.py#L108).
- **Defects/limitations:** no maximum text length; correlation defaults to a new ID if caller's supplied ID is falsey; empty input is rejected but not independently tested.
- **Recommended correction:** Owner approves a resource bound and requirements; then test malformed input, normalization, provenance and exact error/event outputs. Do not add modalities without approval.

## 2. Attention — `attention.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** આ module નોંધે છે કે કઈ માહિતી ઉપલબ્ધ છે, પણ હાલ priority નક્કી કરતું નથી; પરિણામ `UNKNOWN` છે.
- **File / existence:** Exists: [attention.py](../phase1_greenfield/src/baby_brain/attention.py).
- **Classes/functions:** `Attention.assess(observation, user_priority=None, memory_snapshot=None, correlation_id=None)`.
- **Input:** `Observation`, optional user priority, optional `MemorySnapshot`, optional correlation ID.
- **Output:** `(AttentionAssessment, CoreEvent)`; contract fields and routing enum at [contracts.py:104](../phase1_greenfield/src/baby_brain/contracts.py#L104), [contracts.py:211](../phase1_greenfield/src/baby_brain/contracts.py#L211).
- **Actually implemented:** records three binary availability factors; emits `ATTENTION_POLICY_UNAVAILABLE` with status UNKNOWN; returns `RoutingRecommendation.UNKNOWN`. Source: [attention.py:26](../phase1_greenfield/src/baby_brain/attention.py#L26), [attention.py:31](../phase1_greenfield/src/baby_brain/attention.py#L31), [attention.py:54](../phase1_greenfield/src/baby_brain/attention.py#L54).
- **Genuinely functional operations:** explicit assessment/result construction and unknown status. No ranking or routing takes place.
- **Cannot do / incomplete:** no score, priority ordering, risk/novelty/reliability evaluation, queue, deferred work or memory retrieval. The optional snapshot contributes only an availability factor/reference.
- **Actual module communication:** invoked by the Coordinator after a Perception observation; the Coordinator passes `user_priority` and no memory snapshot. Coordinator publishes returned event. Source: [coordinator.py:136](../phase1_greenfield/src/baby_brain/coordinator.py#L136), [coordinator.py:142](../phase1_greenfield/src/baby_brain/coordinator.py#L142).
- **Defects/limitations:** intentional policy gap; assessment arguments other than the recorded flags do not affect routing. Inputs do not receive additional explicit type validation in this method.
- **Recommended correction:** Keep routing UNKNOWN until an approved policy exists. Tests should prevent any implied priority route or truth judgement.

## 3. Innate Core — `innate_core.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** આ module થોડા નિશ્ચિત action પ્રકારો માટે મૂળભૂત risk label આપે છે; આ સંપૂર્ણ, બદલાવી ન શકાય તેવી Safety system હોવાનો પુરાવો નથી.
- **File / existence:** Exists: [innate_core.py](../phase1_greenfield/src/baby_brain/innate_core.py).
- **Classes/functions:** `RiskClass`, frozen dataclasses `PolicyRule`, `PolicySnapshot`, `ActionClassification`; `InnateCore.__init__`, `read_policy`, `classify`.
- **Input:** `ActionKind` for `classify`.
- **Output:** fixed `PolicySnapshot` and `ActionClassification` with risk, allowed-without-approval, policy version and reason. Source: [innate_core.py:13](../phase1_greenfield/src/baby_brain/innate_core.py#L13), [innate_core.py:21](../phase1_greenfield/src/baby_brain/innate_core.py#L21), [innate_core.py:58](../phase1_greenfield/src/baby_brain/innate_core.py#L58), [innate_core.py:68](../phase1_greenfield/src/baby_brain/innate_core.py#L68).
- **Actually implemented:** static rules allow read-only memory/local computation without approval; defer persistence and prohibit external action; unknown kinds map to UNKNOWN/fail closed. Rule list is [innate_core.py:42](../phase1_greenfield/src/baby_brain/innate_core.py#L42); fallback is [innate_core.py:79](../phase1_greenfield/src/baby_brain/innate_core.py#L79).
- **Genuinely functional operations:** reads/classifies the local policy table in source.
- **Cannot do / incomplete:** no policy update/history, real-world capability discovery, authenticated approval, action execution, per-request telemetry or full Project Lock safety proof.
- **Actual module communication:** `SafetyGovernor` calls `read_policy()` and `classify()`. Coordinator calls `read_policy()` only to construct a persistence request version. Source: [safety_governor.py:41](../phase1_greenfield/src/baby_brain/safety_governor.py#L41), [coordinator.py:174](../phase1_greenfield/src/baby_brain/coordinator.py#L174).
- **Defects/limitations:** fixed allowlist is narrow; `classify` is typed but does not independently validate runtime input type. No direct event emission.
- **Recommended correction:** Preserve fixed fail-closed boundary; separately define and test action types and rule coverage before any extension.

## 4. Safety Governor — `safety_governor.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** request પ્રમાણે ALLOW, DENY અથવા DEFER નિર્ણય આપે છે. તે કોઈ file, device કે external action ચલાવતું નથી.
- **File / existence:** Exists: [safety_governor.py](../phase1_greenfield/src/baby_brain/safety_governor.py).
- **Classes/functions:** frozen `SafetyEvaluation`; `SafetyGovernor.__init__(innate_core)`; `evaluate(request, correlation_id=None)`.
- **Input:** `SafetyRequest`, injected `InnateCore`, optional correlation ID. Request contract includes `approval_verified`, but see limitation below: [contracts.py:236](../phase1_greenfield/src/baby_brain/contracts.py#L236).
- **Output:** `SafetyEvaluation` containing `SafetyDecision` and `CoreEvent`.
- **Actually implemented:** policy version mismatch -> DEFER; prohibited -> DENY; unknown -> DENY; observation persistence -> DEFER; approval-required -> DEFER; allowlisted low-risk -> ALLOW; otherwise DEFER. It emits `SAFETY_DECISION`. Source: [safety_governor.py:37](../phase1_greenfield/src/baby_brain/safety_governor.py#L37), [safety_governor.py:44](../phase1_greenfield/src/baby_brain/safety_governor.py#L44), [safety_governor.py:68](../phase1_greenfield/src/baby_brain/safety_governor.py#L68).
- **Genuinely functional operations:** deterministic decision logic against the injected static policy in source; no side-effect executor.
- **Cannot do / incomplete:** no actual approval verification, receipt/authentication, expiry, revocation, replay protection, resource isolation or action execution.
- **Actual module communication:** directly queries Innate Core. Coordinator invokes it only in `evaluate_persistence_request` and publishes its event. Source: [safety_governor.py:41](../phase1_greenfield/src/baby_brain/safety_governor.py#L41), [coordinator.py:180](../phase1_greenfield/src/baby_brain/coordinator.py#L180).
- **Defects/limitations:** `SafetyRequest.approval_verified` is validated but never read by `evaluate`; current approval-required requests defer regardless, so this is not evidence of an active bypass, but the field may mislead future callers. `evaluate_persistence_request` publishes event before returning decision; publish failure prevents returning it.
- **Recommended correction:** Owner defines approval contract. Keep approval-required actions deferred until a trusted verifier exists. Test each policy branch and telemetry failure.

## 5. Memory Foundation — `memory_foundation.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** હાલ Memory database બંધ છે. Module આ સ્થિતિ બતાવે છે અને read/write માંગણીઓ નિષ્ફળ કરે છે; તે Memory સાચવતું નથી.
- **File / existence:** Exists: [memory_foundation.py](../phase1_greenfield/src/baby_brain/memory_foundation.py).
- **Classes/functions:** `PersistenceDisabledError`, `MemoryUnavailableError`, `MemoryFoundation`; `status`, `read_snapshot`, `store_observation`.
- **Input:** None for status/read; `Observation` for store request.
- **Output:** `ModuleStatus` says IMPLEMENTED/UNAVAILABLE with persistence-disabled reason; read raises `MemoryUnavailableError`; store type-checks then raises `PersistenceDisabledError`. Source: [memory_foundation.py:34](../phase1_greenfield/src/baby_brain/memory_foundation.py#L34), [memory_foundation.py:43](../phase1_greenfield/src/baby_brain/memory_foundation.py#L43), [memory_foundation.py:48](../phase1_greenfield/src/baby_brain/memory_foundation.py#L48).
- **Actually implemented:** explicit disabled-state reporting and rejection. Module docstring states no SQLite import/path/filesystem work at [memory_foundation.py:24](../phase1_greenfield/src/baby_brain/memory_foundation.py#L24).
- **Cannot do / incomplete:** no memory read, write, retrieval, short/long-term store, knowledge promotion, provenance history, DB open/create, backup or recovery.
- **Actual module communication:** Coordinator holds it as injected dependency and reads its `status()` for cycle result; it does not call `store_observation` in the intake cycle. Source: [coordinator.py:50](../phase1_greenfield/src/baby_brain/coordinator.py#L50), [coordinator.py:151](../phase1_greenfield/src/baby_brain/coordinator.py#L151).
- **Defects/limitations:** method annotated `NoReturn` and raises intentionally; this must not be presented as working persistent Memory. No tests were run to prove absence of side effects.
- **Recommended correction:** No persistence change without Owner approval under the Lock. Preserve disabled behavior until the policy/schema decision and separate operation approval.

## 6. Brain Coordinator — `coordinator.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** એક લખાણ-input ચક્ર ગોઠવે છે: perception, unknown attention result અને event publication. Memoryમાં સાચવતું નથી અને learning loop ચલાવતું નથી.
- **File / existence:** Exists: [coordinator.py](../phase1_greenfield/src/baby_brain/coordinator.py).
- **Classes/functions:** frozen `CycleResult`; `BrainCoordinator.__init__`, `run_cycle`, `_run_started_cycle`, `evaluate_persistence_request`.
- **Input:** Injected Perception, Attention, Innate Core, Safety Governor, Memory Foundation and telemetry; `InputEnvelope` per cycle.
- **Output:** `CycleResult` with cycle/input IDs, statuses, optional observation/assessment, published event tuple and explicit operation errors; persistence request method returns `SafetyDecision`.
- **Actually implemented:** publishes cycle start, invokes Perception and publishes its events; on Perception error publishes cycle failure; otherwise invokes Attention, publishes event and cycle completion. Source: [coordinator.py:66](../phase1_greenfield/src/baby_brain/coordinator.py#L66), [coordinator.py:98](../phase1_greenfield/src/baby_brain/coordinator.py#L98), [coordinator.py:136](../phase1_greenfield/src/baby_brain/coordinator.py#L136).
- **Genuinely functional operations:** orchestration and in-process telemetry publication exist in source. No runtime execution verified.
- **Cannot do / incomplete:** does not store observation; does not route attention; no curiosity/reasoning/experiment/evidence/learning/consolidation; no user approval workflow.
- **Actual module communication:** direct dependencies are all other six official modules (plus contracts); calls Perception, Attention, Memory status, Innate policy and Safety; publishes to EventTelemetry. Imports at [coordinator.py:8](../phase1_greenfield/src/baby_brain/coordinator.py#L8) through [coordinator.py:28](../phase1_greenfield/src/baby_brain/coordinator.py#L28); concrete calls cited above.
- **Defects/limitations:** initial cycle-start publish occurs before the `try` handling later failure, so if it fails the Coordinator cannot publish a cycle failure event. If failure telemetry itself fails after a later exception, new RuntimeError reports both types but chains from telemetry error ([coordinator.py:77](../phase1_greenfield/src/baby_brain/coordinator.py#L77), [coordinator.py:89](../phase1_greenfield/src/baby_brain/coordinator.py#L89)). No input-size bound is visible.
- **Recommended correction:** Define explicit primary-plus-telemetry error behavior and resource bound; create focused tests after separate approval.

## 7. Event and Telemetry — `event_telemetry.py`

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **સરળ ગુજરાતી:** આ processની અંદર actual Core eventsને મર્યાદિત રીતે ક્રમમાં રાખે છે. Browser સુધી પોતે મોકલતું નથી.
- **File / existence:** Exists: [event_telemetry.py](../phase1_greenfield/src/baby_brain/event_telemetry.py).
- **Classes/functions:** `_ReadOnlyTelemetryView`; `create_phase1_manifest`; `InMemoryEventTelemetry`; methods `_expire_active`, `_event_status`, `publish`, `read_snapshot`, `read_capabilities`, `read_only_view`, `subscribe`.
- **Input:** `capacity`, optional capability manifest, published `CoreEvent`, and `EventCursor`.
- **Output:** sequenced Core event, immutable manifest/snapshot/batch and a read-only in-process view.
- **Actually implemented:** generated stream/epoch ID, sequence, `RLock`, event-ID de-duplication, bounded event deque, per-module/correlation active tracking, monotonic 60-second expiry, 50-ID and 10-incomplete-correlation checks, cursor gap and epoch error responses. Sources: [event_telemetry.py:27](../phase1_greenfield/src/baby_brain/event_telemetry.py#L27), [event_telemetry.py:103](../phase1_greenfield/src/baby_brain/event_telemetry.py#L103), [event_telemetry.py:131](../phase1_greenfield/src/baby_brain/event_telemetry.py#L131), [event_telemetry.py:167](../phase1_greenfield/src/baby_brain/event_telemetry.py#L167), [event_telemetry.py:252](../phase1_greenfield/src/baby_brain/event_telemetry.py#L252), [event_telemetry.py:282](../phase1_greenfield/src/baby_brain/event_telemetry.py#L282).
- **Genuinely functional operations:** source-level event storage/projection methods exist and are called by Coordinator. Not tested under runtime, thread contention or boundaries.
- **Cannot do / incomplete:** no persistence, network transport, source authentication, recovery/replay after buffer gaps, cross-process UI delivery or complete event-ID ledger in snapshots.
- **Actual module communication:** Perception/Attention/Safety create events, but Coordinator is the publisher in the inspected run flow. `read_only_view()` exposes the Python protocol only; no UI bridge found. Sources: [coordinator.py:77](../phase1_greenfield/src/baby_brain/coordinator.py#L77), [coordinator.py:108](../phase1_greenfield/src/baby_brain/coordinator.py#L108), [coordinator.py:142](../phase1_greenfield/src/baby_brain/coordinator.py#L142), [event_telemetry.py:279](../phase1_greenfield/src/baby_brain/event_telemetry.py#L279).
- **Defects/limitations:** `_event_status` copies event ID/time/status but omits event `correlation_id`; Core `ModuleStatus` contract also lacks that field ([event_telemetry.py:157](../phase1_greenfield/src/baby_brain/event_telemetry.py#L157), [contracts.py:283](../phase1_greenfield/src/baby_brain/contracts.py#L283)). After 50 IDs, snapshot/subscription are unavailable and the 51st publish raises; behavior is source-observed, not boundary-tested. A deque with caller-supplied capacity can evict older events; subscription reports a gap but does not replay them.
- **Recommended correction:** Resolve stream identity/handoff/retention/evidence semantics with Owner; retain explicit fail-closed behavior; independently test all limits before any acceptance claim.

## Shared contracts and dependency map

### Public contract classes and helpers

`contracts.py` defines status/ID/action enums; provenance, input, observation, attention, safety request/decision, module status, Core event, cursor, capability manifest, snapshot, batch, memory snapshot, operation error dataclasses; `ReadOnlyTelemetryReader`; and `create_event`, ID/time helpers and validation. Source index: [contracts.py:12](../phase1_greenfield/src/baby_brain/contracts.py#L12), [contracts.py:137](../phase1_greenfield/src/baby_brain/contracts.py#L137), [contracts.py:158](../phase1_greenfield/src/baby_brain/contracts.py#L158), [contracts.py:283](../phase1_greenfield/src/baby_brain/contracts.py#L283), [contracts.py:310](../phase1_greenfield/src/baby_brain/contracts.py#L310), [contracts.py:359](../phase1_greenfield/src/baby_brain/contracts.py#L359), [contracts.py:378](../phase1_greenfield/src/baby_brain/contracts.py#L378), [contracts.py:422](../phase1_greenfield/src/baby_brain/contracts.py#L422), [contracts.py:485](../phase1_greenfield/src/baby_brain/contracts.py#L485), [contracts.py:498](../phase1_greenfield/src/baby_brain/contracts.py#L498).

### Source-level Core connections

```text
Caller InputEnvelope
    → BrainCoordinator.run_cycle
        → Perception.process
        → Attention.assess (if Perception succeeds; route UNKNOWN)
        → InMemoryEventTelemetry.publish (Coordinator publishes returned events)

BrainCoordinator.evaluate_persistence_request
    → InnateCore.read_policy
    → SafetyGovernor.evaluate → InnateCore policy/classification
    → InMemoryEventTelemetry.publish(SAFETY_DECISION)
    [does not call MemoryFoundation.store_observation]
```

The import/call paths are shown in [coordinator.py:8](../phase1_greenfield/src/baby_brain/coordinator.py#L8), [coordinator.py:24](../phase1_greenfield/src/baby_brain/coordinator.py#L24), [coordinator.py:50](../phase1_greenfield/src/baby_brain/coordinator.py#L50), [coordinator.py:106](../phase1_greenfield/src/baby_brain/coordinator.py#L106), [coordinator.py:136](../phase1_greenfield/src/baby_brain/coordinator.py#L136), [coordinator.py:168](../phase1_greenfield/src/baby_brain/coordinator.py#L168), [safety_governor.py:41](../phase1_greenfield/src/baby_brain/safety_governor.py#L41).

## 8. `contracts.py` shared contract status

- **Status:** PARTIALLY IMPLEMENTED · NOT VERIFIED.
- **What exists:** frozen dataclasses and validation for schema v1, non-empty strings, UTC timestamps, enum types, complete event identity when publishing, unique manifest/snapshot IDs and contiguous event-batch sequence. Evidence: [contracts.py:119](../phase1_greenfield/src/baby_brain/contracts.py#L119), [contracts.py:124](../phase1_greenfield/src/baby_brain/contracts.py#L124), [contracts.py:131](../phase1_greenfield/src/baby_brain/contracts.py#L131), [contracts.py:324](../phase1_greenfield/src/baby_brain/contracts.py#L324), [contracts.py:422](../phase1_greenfield/src/baby_brain/contracts.py#L422).
- **Limitations:** no `ModuleStatus.correlation_id`; contracts do not authenticate producers, enforce an input size, guarantee snapshot/stream atomicity or provide persistence. Validation does not prove that a status is truthful.
- **Correction candidate:** Keep as the shared boundary; align Python and UI contracts under an Owner-approved version and test invalid/terminal/status edge cases.
