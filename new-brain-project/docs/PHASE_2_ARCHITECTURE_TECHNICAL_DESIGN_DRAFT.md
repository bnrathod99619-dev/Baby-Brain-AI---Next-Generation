# Phase 2 Architecture and Technical Design

**STATUS: DRAFT — PHASE 2 FOUNDATION PARTIALLY IMPLEMENTED; REMAINING WORK BLOCKED**  
**Original draft date:** 2026-12-05  
**Review update:** 2026-12-08  
**Role:** Architect only for this design update  
**Scope of this deliverable:** Architecture, contracts, safety boundaries, and proposed test cases. This document does not itself authorize further implementation or test execution.

## 1. Authority, purpose, and evidence boundary

The Human Owner designates [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md) as the highest authority. This draft preserves its purpose: an independent, developmental, adaptable artificial-brain research system in which evidence, safety, human approval, and preservation of historical knowledge remain paramount. A proposal is not an implemented capability, and no claim of intelligence, truth, learning, or Phase 1 completion follows from this design.

This draft is subordinate to the Project Lock. It does not amend that Lock or decide an open policy question. Phase 2 design may proceed independently of formal Phase 1 acceptance. Phase 2 implementation is a separate gate and remains blocked until the documented F2 → P0 → P1 acceptance chain is complete, applicable implementation-blocking decisions are resolved, and the Human Owner separately authorizes the exact implementation scope. A previously approved, bounded Phase 2 foundation increment and its focused tests are historical work, not blanket authorization for further changes. Database access/writes, Phase 6 bridge work, servers, browsers, network use, dependencies, and implementation of Phases 3–7 remain unauthorized without their applicable separate approvals.

### Owner authorization and implementation update — 2026-12-05 (historical)

The previously approved Phase 2 foundation increment was limited to `phase1_greenfield/src/baby_brain/phase2_foundation.py` and its focused unit tests. The recorded focused local unit run for `tests/unit/test_phase2_foundation.py` passed **20/20**; this is not full Phase 2 acceptance and does not prove the rules clarified below. The Owner's current resource rules are: a maximum of 20 new Observations and a separate maximum of 20 existing Memory Records inspected per Curiosity Cycle; a maximum of 10,000 Context Assembly characters, including original, normalized and uncertainty-annotation text; and 500 ms as a Context Assembly performance target only. Exceeding the 500 ms target must not automatically stop Context Assembly or the Brain's wider work. This corrects the earlier combined-record interpretation and any hard-cutoff interpretation.

The current source and its tests have not been changed under this documentation-only authorization. The current source still applies a hard 500 ms Context Assembly cutoff, so its behavior and tests do not yet match the Owner's clarified target rule. The 20/20 result is historical and does not validate the independent 20 + 20 accounting, the clarified time-target behavior, a live Memory Provider, or the full Phase 2 design. No Memory connection, persistence, Phase 2 telemetry, inference from unannotated prose, external API/network, or action execution is established by this document. Memory persistence remains disabled.

### Owner direction for the next Phase 2 design increment — 2026-12-08

The Owner confirmed these design boundaries:

- Keep the initial proposal scope domain-neutral and limited to gaps/questions supported by explicit uncertainty annotations. Unannotated prose is not a verified claim, fact, or sufficient basis for a gap.
- No deterministic reasoning rules are approved. Reasoning remains `NEEDS_REVIEW`; reasoning and hypothesis outputs remain empty until named rules, typed inputs, and acceptance cases are separately approved.
- No additional hard limits are selected for conflict/goal fan-out, inference steps, concurrency, retries, or CPU/memory. Capabilities that depend on those limits remain blocked; do not invent values or turn the 500 ms Context Assembly target into a timeout.

These are design decisions only. They do not authorize implementation, test execution, database access, or changes to Phase 1. The existing Phase 2 foundation is still known to use a combined observation limit and a hard Context Assembly cutoff, so it does not yet conform to the approved 20 + 20 accounting and target-only timing rule.

### Phase 1 baseline used by this design

The current status report records:

- **29/29** targeted Phase 1 Python unit tests passed.
- **5/5** targeted UI contract tests passed.
- Core-to-UI live bridge and live browser integration are **not implemented / not verified**; the UI's default reader remains disconnected.
- A separately approved local browser preview rendered the static Phase 1 UI and 3D concept while showing `DISCONNECTED`. This is not live Core/UI integration or broad browser verification.
- Numeric input and processing-resource bounds remain unresolved.
- Phase 1 has **not** been independently accepted as complete. Targeted unit-test results are not full integration or acceptance evidence.

These are reported test results and source-status statements, not a new independent test run in this design task. No tests were run for this deliverable.

## 2. Phase 2 objective

Phase 2 should add a bounded, inspectable intelligence-foundation layer that turns already-provenanced observations and read-only memory context into **proposals**:

1. Detect explicit knowledge or context gaps.
2. Propose useful, non-duplicative questions.
3. Produce traceable inferences with assumptions and alternatives.
4. Form testable hypotheses without treating them as facts.
5. Flag possible contradictions for later review.
6. Propose bounded learning goals without granting permission or executing them.

The intended path is:

```text
Validated observation references
  + consistent read-only memory snapshot
  + optional validated attention assessment
        |
        v
Phase 2 Coordinator
  -> Context assembly
  -> Knowledge-gap detection
  -> Curiosity / question proposals
  -> Bounded reasoning and alternatives
  -> Hypothesis and contradiction candidates
  -> Goal proposals
  -> Validation, provenance checks, and result
```

Each stage may return `UNKNOWN`, `NEEDS_REVIEW`, `BLOCKED`, or `DEFERRED`. The pipeline must not manufacture a positive result to keep moving.

## 3. In-scope and explicitly out-of-scope capabilities

### Proposed Phase 2 scope

- Read-only comparison of current observations with an explicitly versioned memory snapshot.
- **Initial proposal increment:** domain-neutral gap and question proposals grounded only in explicit uncertainty annotations.
- Structured inference, hypothesis, contradiction, and learning-goal proposals are later capabilities; each remains blocked until its required rules, source/evidence policy, and hard resource limits are approved.
- Deterministic, inspectable reasoning over typed claims and evidence references is not enabled until named rules and typed premises are approved.
- Cycle correlation, provenance links, explicit uncertainty, and actual-operation telemetry.
- Offline operation using local project-approved code and data only.

### Not in Phase 2 scope

- Experiment execution, sandbox construction, or external/physical actions; those belong to Phase 3 and require separate approvals.
- Verification or promotion of a hypothesis to verified knowledge.
- Production Memory writes, destructive edits, deletion, consolidation, or changes to historical records. The Owner selected current-scope Option C on 2026-12-07: Memory Persistence is disabled, so Phase 2 proposals remain read-only and transient. Any future persistent-write policy needs separate, explicit, scope-specific Lock-consistent approval.
- Body, sensor, microphone, camera, or network integration.
- Core-to-UI bridge, localhost server, browser integration, or live 3D telemetry. Existing planning assigns full Core/UI integration to Phase 6; see D2-08 for unresolved bridge-contract and acceptance requirements.
- Self-modification of code, policy, innate rules, permission, or resource limits.
- External AI APIs or unapproved model/service dependencies.

## 4. Existing-document conflicts and design assumptions

1. The file named [`COMPLETE_PHASE_2_BLUEPRINT.md`](COMPLETE_PHASE_2_BLUEPRINT.md) currently contains a document titled “Phase 1 Core–UI Integration Trace,” not a Phase 2 blueprint. This draft does not overwrite or rename it; the Human Owner should decide how to correct the document inventory while preserving history.
2. The current integrated master plan (§4 and §6) allows Phase 2 design independently, gates implementation on F2 → P0 → P1 acceptance, applicable decisions, and separate scope approval, requires a Phase 1 compatibility check before integration, and assigns full Core/UI integration to Phase 6. It does not require a live UI bridge for Phase 2. Phase 2 must preserve accepted Phase 1 contracts and resolve its own claim/evidence decisions; this does not imply Phase 1 acceptance or authorize implementation.
3. The supplied Lock path is authoritative per the Owner. Its visible internal heading identifies itself as `PROJECT_LOCK.md`, revised version 2.0, while the path and master plan identify the v4 file as the sole Lock. This metadata inconsistency is recorded, not silently resolved or edited.
4. **Updated Phase 1 source boundary:** the current greenfield `BrainCoordinator` composes Perception and Attention in-process. Memory remains unavailable and persistence-disabled; the coordinator does not obtain a Memory Snapshot, and it passes no snapshot to Attention. The current Phase 2 foundation accepts a caller-supplied snapshot but has no live Memory Snapshot Provider or creation-time proof. Thus the earlier “Perception and Attention are standalone” statement is stale, while full Memory/Phase 2 integration remains unverified. Evidence: [coordinator.py:81](../phase1_greenfield/src/baby_brain/coordinator.py#L81), [coordinator.py:109](../phase1_greenfield/src/baby_brain/coordinator.py#L109), [memory_foundation.py:24](../phase1_greenfield/src/baby_brain/memory_foundation.py#L24), [phase2_foundation.py:150](../phase1_greenfield/src/baby_brain/phase2_foundation.py#L150), [phase2_foundation.py:517](../phase1_greenfield/src/baby_brain/phase2_foundation.py#L517).
5. **Owner direction, 2026-12-08:** the initial scope is domain-neutral and relies only on explicit uncertainty annotations. Unannotated free text is not a verified claim or sufficient basis for a gap; it remains `UNKNOWN` or `NEEDS_ANNOTATION`. No broader domain/vocabulary-based claim interpretation is approved.
6. Phase 1's 50-event, 10-incomplete-cycle, and 60-second ACTIVE limits are telemetry rules, not Phase 2 reasoning budgets. They must not be copied as question, inference, memory, or compute limits.

## 5. Logical component design

These are logical responsibilities, not a mandate to create one Python file per component. Existing files and imports must be audited before any file split. Proposed locations such as `gap_detection.py`, `curiosity.py`, `reasoning.py`, or `goal_proposals.py` are candidates only; the Owner must approve new files before implementation.

| Component | Responsibility | Input | Output | Prohibited responsibility |
|---|---|---|---|---|
| Phase 2 Coordinator | Own one correlated cycle, validate prerequisites, order components, enforce configured budgets, combine explicit outcomes. | `Phase2CycleRequest`; injected read-only interfaces. | `Phase2CycleResult`; actual-operation events. | No direct persistence, tool execution, policy changes, or success-shaped fallback. |
| Context Assembler | Build a minimal, immutable context from referenced observations and one consistent memory snapshot. | Observation/evidence references; snapshot and revision. | `ContextBundle` with source references and snapshot revision. | No truth adjudication, raw-data expansion, or hidden retrieval. |
| Knowledge-Gap Detector | Identify missing, ambiguous, stale, or contradictory context relevant to a request. | `ContextBundle`; optional explicit prior prediction/result reference. | `GapCandidate[]` with reasons and evidence references. | No assertion that a gap proves a claim false. |
| Curiosity / Question Proposer | Turn supported gaps into bounded, deduplicated questions. | `GapCandidate[]`; approved question schema. | `QuestionProposal[]`. | No autonomous experiment, network lookup, or repeated question loop. |
| Reasoning Engine | Apply versioned, inspectable rules to typed premises; expose assumptions and alternatives. | `ContextBundle`; `QuestionProposal` or typed claim. | `InferenceProposal[]` and `ReasoningTrace`. | No unsupported free-text fact, hidden model call, verified state, or memory mutation. |
| Hypothesis Manager | Form falsifiable candidate hypotheses and describe their history without modifying source records. | Inferences, claim revisions, evidence references. | `HypothesisProposal[]`; proposed lineage/history references. | No experiment execution, truth verdict, direct knowledge transition, or unapproved persistence. |
| Contradiction & Uncertainty Handler | Identify possible conflicts and expose missing or ambiguous evidence. | Context, compatible typed claims and provenance. | `ConflictCandidate[]`; uncertainty/review information. | No unsupported conflict verdict, truth selection, or silent deletion. |
| Goal Proposer | Propose learning objectives from gaps and evidence. | Gap/question/hypothesis references; declared capabilities and resource policy. | `GoalProposal[]`. | A goal does not authorize its own resources, execution, or permissions. |
| Safety / Innate boundary | Preserve immutable policy; expose applicable decision-only checks if a proposal describes a potentially affecting activity. | Typed proposal and policy/capability version. | Decision or explicit unavailable/unknown result. | No executor; `ALLOW` is not execution approval and cannot override human approval. |
| Memory Snapshot Provider | Supply a read-only, revision-identified snapshot through an injected interface. | Explicit read request. | Snapshot or explicit unavailable/error. | No implicit database initialization, write, migration, or schema change. |
| Telemetry | Record actual Phase 2 component transitions/errors with correlation and provenance references. | Actual operation outcome. | Bounded in-process events under approved Phase 1 contract. | No synthetic activity, durable-audit claim, UI connection, or raw private content by default. |

### Dependency direction

```text
Phase 2 Coordinator
  -> versioned contracts
  -> read-only Memory Snapshot Provider
  -> Gap Detector -> Curiosity
  -> Reasoning -> Contradiction & Uncertainty Handler / Hypothesis Manager
  -> Goal Proposer
  -> decision-only Safety/Innate interfaces where applicable
  -> in-process telemetry
```

Modules exchange immutable contracts or references, not mutable internal objects. Curiosity and Reasoning communicate through contracts and Coordinator-owned bounded orchestration; they must not create circular implementation imports. Memory stores records but does not decide truth. Safety decides but does not execute.

### 5.1 Six Phase 2 logical modules — Owner review draft

The Owner identified the following six Phase 2 logical responsibilities on 2026-12-05. They are distinct from the seven Phase 1 Core modules. This is a module-by-module design, not approval of a file split or evidence that the modules are implemented. The specifically named original `Baby_Brain_AI_Complete_Development_Master_Plan.md` was previously not found; the available [`COMPLETE_MASTER_DEVELOPMENT_PLAN.md`](COMPLETE_MASTER_DEVELOPMENT_PLAN.md) describes the Phase 2 capabilities but does not establish that the six names or their file layout came from the missing original.

**Shared proposed interface and boundaries:** each module receives a coordinator-scoped cycle ID and an immutable context only after the Coordinator accepts a fresh, cycle-specific Memory Snapshot. The Memory Provider is responsible for a storage-supported consistent read and evidence of the pinned revision and scoped completeness; the Coordinator validates that evidence, the Cycle ID, and the response before admitting dependent processing. A Snapshot created for another cycle, incomplete, revision-inconsistent, stale, or unverifiable is rejected. Each candidate output carries supporting observation/evidence IDs from that context and the same snapshot ID; parent candidates, rule version, uncertainty and opposing evidence are included where applicable. These references establish traceability, not source truth or trustworthiness. Missing or inconsistent context, required rules, source evidence, capability, or approved budget blocks the affected stage or yields explicit `UNKNOWN`/`NEEDS_REVIEW`; it must not be presented as a completed inference. All candidates remain `PROPOSAL` / `UNVERIFIED`; there is no action executor, network call, write, verification, or authority to change policy. Modules communicate through coordinator-owned contracts rather than circular imports.

The Owner-approved cycle limits are **20 new Observations** and, independently, **20 existing Memory Records inspected**; they are not a combined limit. Context Assembly has a **10,000-character maximum** (original text, normalized text and uncertainty annotations) and a **500 ms performance target**, not a hard timeout or whole-cycle deadline. Exceeding that target alone must not stop Brain work. At most **5 knowledge gaps** and **5 questions** may be emitted per cycle; reasoning proposals and hypotheses share a combined maximum of **5**. Existing within-cycle lexical deduplication uses NFKC, case folding and whitespace collapse, not semantic or cross-cycle deduplication. No conflict or goal limit, inference-depth limit, full-cycle budget, or history-retention limit has yet been approved.

#### 1. Curiosity Engine

- **Responsibility:** propose useful clarification questions from a supported gap, without treating a question as knowledge or automatically asking it.
- **Inputs / dependencies:** validated context, Gap Detector candidates and their evidence; approved question shape and deduplication semantics; Coordinator supplies cycle and limits.
- **Outputs:** `QuestionProposal` with ID, parent gap reference, supporting observation IDs, snapshot ID, question, uncertainty and `PROPOSAL` / `UNVERIFIED` status.
- **Safety / failure:** no network, tool invocation, experiment, autonomous follow-up, or invention of a question without a supported gap; absent prerequisites return an explicit blocked/review outcome.
- **Acceptance evidence required:** a supported gap yields a linked question; an unsupported gap yields none; duplicates are suppressed with source references preserved; 5/6 boundary and truncation are visible; no action or verified status is emitted.
- **Current implementation:** partial. `Phase2ProposalEngine` produces a generic clarification question for explicitly supplied uncertainty, not a standalone Curiosity Engine or general question generator.

#### 2. Reasoning Engine

- **Responsibility:** apply only approved, named and versioned deterministic rules to supported typed premises and describe the derivation, uncertainty and alternatives.
- **Inputs / dependencies:** validated same-revision context, typed claims/premises, evidence and context references, approved rule family and reasoning budget; uncertainty/conflict information where applicable.
- **Outputs:** `ReasoningProposal` / inference candidate with rule ID/version, premise and evidence references, assumptions, alternatives, conclusion and `PROPOSAL` / `UNVERIFIED` status.
- **Safety / failure:** no free-text truth inference, unsupported premise, hidden external model, verification, persistence or execution. Missing rule/schema/budget yields `NEEDS_REVIEW` or blocked, without a fabricated conclusion.
- **Acceptance evidence required:** valid typed premises and a separately approved rule produce a reproducible trace; missing, stale, contradictory or cross-snapshot premises and unknown rules do not produce a conclusion; alternatives remain visible; shared 5/6 hypothesis-and-reasoning cap is enforced.
- **Current implementation:** unavailable: no typed-premise rule engine or reasoning output exists; the current result reports `NEEDS_REVIEW`.

#### 3. Knowledge Gap Detector

- **Responsibility:** identify a supported missing, ambiguous or otherwise unresolved knowledge/context area without calling a claim false.
- **Inputs / dependencies:** validated observation/context references; explicit uncertainty annotation for the currently approved baseline; future claim/domain requirements need separate approval.
- **Outputs:** `GapCandidate` with reason, affected context/claim references when available, supporting observation IDs, snapshot ID and `PROPOSAL` / `UNVERIFIED` status.
- **Safety / failure:** no gap without source context; unknown, stale or incomplete context blocks dependent processing; no unapproved semantic interpretation of unannotated text.
- **Acceptance evidence required:** explicit uncertainty yields a source-linked gap; no annotation does not fabricate one; duplicate candidates retain supporting IDs; 5/6 boundary and truncation are visible; stale/missing context yields no proposal.
- **Current implementation:** partial. The existing proposal engine transforms explicit uncertainty annotations into gap candidates and performs within-cycle lexical deduplication; it does not establish general knowledge coverage.

#### 4. Contradiction & Uncertainty Handler

- **Responsibility:** preserve explicit uncertainty and identify possible contradictions only between comparable claims, without selecting a winner or erasing either side.
- **Inputs / dependencies:** validated context and provenance; for contradiction detection, approved typed claims, matching/comparability rules, revisions and supporting/opposing evidence. Current uncertainty annotations can be passed as data, not promoted to truth.
- **Outputs:** reviewable uncertainty descriptor or `ConflictCandidate` with both claim/revision references where applicable, evidence, snapshot ID, rationale and `PROPOSAL` / `UNVERIFIED` status.
- **Safety / failure:** missing relation, mismatched contexts, copied sources or insufficient evidence remain `UNKNOWN`/`NEEDS_REVIEW`; source independence is not assumed; original information is preserved.
- **Acceptance evidence required:** approved comparable contradictory inputs retain both sources; different or unknown contexts do not produce a definitive conflict; absent rules block conflict detection; no conflict outcome verifies or deletes knowledge. A conflict output cap requires an Owner decision before implementation.
- **Current implementation:** separate handler and contradiction detection are not implemented. Explicit uncertainty is used by the existing gap/question logic only.

#### 5. Hypothesis Manager

- **Responsibility:** propose falsifiable explanations supported by an approved inference and describe lineage/history without overwriting prior hypotheses.
- **Inputs / dependencies:** supported gap or question, approved reasoning trace, typed candidate claim, assumptions, alternatives, supporting/opposing evidence and falsifiable observation criteria.
- **Outputs:** `HypothesisProposal` with candidate ID, parent/revision references, evidence and snapshot IDs, assumptions, predictions and `PROPOSAL` / `UNVERIFIED` status; a proposed history representation is not durable storage.
- **Safety / failure:** no automatic verification, experiment, mutation or database creation; insufficient evidence, rule or falsifiable criterion yields no hypothesis and explicit review/blocking status.
- **Acceptance evidence required:** an approved inference and falsifiable criteria produce a traceable candidate; missing criteria or evidence yields no candidate; combined hypothesis/reasoning 5/6 cap applies; prior versions are not overwritten. Durable history must remain blocked until a separate persistence, retention and recovery policy is approved and tested.
- **Current implementation:** not implemented. Hypothesis outputs are empty; historical hypotheses cannot survive process restart under the present transient design.

#### 6. Goal Candidate Generator

- **Responsibility:** suggest what to investigate or learn next from a supported gap, question or hypothesis; a goal is not permission or an instruction to act.
- **Inputs / dependencies:** supported candidate and context, provenance, applicable risk/capability information, an approved goal schema and an approved goal-output budget.
- **Outputs:** `GoalProposal` with parent and evidence references, snapshot ID, proposed objective, criteria, identified risk/required permission and `PROPOSAL` / `UNVERIFIED` status.
- **Safety / failure:** no task scheduling, execution, network, resource reservation or permission elevation. Missing risk/capability information or an unapproved output budget blocks/defer the affected candidate rather than authorizing work.
- **Acceptance evidence required:** an evidence-backed goal references its source and states required approval; missing evidence or policy produces no actionable goal; duplicates and truncation follow an approved policy; simulated unsafe or unknown capabilities cannot trigger actions.
- **Current implementation:** not implemented; its output cap and goal-specific policy remain Owner decisions.

### 5.2 Flow, contracts and acceptance gate

Proposed orchestration: caller-supplied context -> Context Assembler -> Gap Detector -> Curiosity; the Contradiction & Uncertainty Handler supplies review information to Reasoning and Hypothesis Manager; approved typed premises/rules allow Reasoning -> Hypothesis Manager; supported candidates may feed the Goal Candidate Generator only when its policy and budget are approved. Feedback goes through the Coordinator as a separately bounded future cycle, not an uncontrolled recursive loop. The order is a dependency graph, not a requirement to execute unavailable stages.

The current example “heating water produces steam” is illustrative only: a raw observation alone does not establish that knowledge is incomplete, infer a mechanism, or produce a verified conclusion. Under today's conservative implementation a nonempty explicit uncertainty annotation can yield a generic gap and question. Without it, the current generator produces neither; named reasoning and hypothesis generation remain blocked.

Phase 2 acceptance requires independent evidence for all six modules and their cross-module contracts, each module's acceptance cases above, safety and no-write/no-network boundaries, approved resource budgets, history-preservation design, failure propagation, regression testing and explicit Owner acceptance. The previously reported 20/20 focused unit tests cover only the implemented foundation and are not six-module or end-to-end acceptance.

## 6. Proposed contracts

All contracts below are design proposals, not current APIs. Prefer immutable, typed records with explicit schema versions. IDs, correlation IDs, source references, and UTC timestamps must be validated. `null`, missing, stale, or unsupported values must remain explicit rather than becoming a guessed default.

### Common evidence and provenance references

`EvidenceRef` should carry:

- `evidence_id` and the originating `source_id` or event/observation ID;
- source record revision and, where available, source module;
- observed time and relevant context reference;
- derivation/parent references when evidence is transformed or copied;
- validation/availability state.

It should point to source data rather than copy private raw content into every proposal or telemetry event. A reference is not proof that the source is trustworthy or independent.

### Cycle and snapshot input

`Phase2CycleRequest`:

- `schema_version`, unique `cycle_id` (and correlation ID where needed), request time;
- observation and question references (not unbounded raw text);
- requested scope and caller/source reference;
- optional `AttentionAssessment` plus its version and provenance;
- declared policy/capability version and the applicable approved resource-budget identity.

`MemorySnapshot`:

- immutable `snapshot_id`, the requesting `cycle_id`, source and pinned revision token;
- the explicit requested/selected scope, schema version, and records or references with their revisions and provenance;
- capture interval, returned record count, and provider consistency evidence tied to the same pinned revision; the required proof records `R_start`, `R_pinned`, and `R_end`, which must match;
- explicit completeness, truncation, pagination-continuity, and error/availability indicators, as applicable.

Every Curiosity Cycle requests its own Snapshot. The Coordinator rejects a response whose `cycle_id` does not match the active cycle, or whose consistency/completeness evidence is missing, invalid, or unverifiable. If the Memory Revision changes during creation, the Provider must report the Snapshot invalid; it is discarded, and dependent processing waits for a new valid Snapshot for that same cycle. A later Memory Revision advance does not retroactively invalidate a Snapshot that was already completed, proven internally consistent, and pinned to its revision. No Snapshot may be reused across cycles.

**Owner-approved SQLite revision proof (`OWNER-APPROVED / LOCKED — design only; implementation not approved`):**

1. Maintain one authoritative, monotonic Memory Revision. Every committed Memory mutation must advance it atomically in the same SQLite write transaction; it must never be reset or reused. If any mutation path can bypass this invariant, the Provider cannot prove validity and must reject the Snapshot.
2. Read `R_start` immediately before Snapshot creation. Then open one dedicated SQLite read transaction, read its pinned revision `R_pinned` first, and retrieve every record/page in the declared selection scope from that same transaction. Assemble the Snapshot and close the read transaction.
3. Read the latest committed revision `R_end` in a fresh read after the Snapshot contents are assembled. Accept only if `R_start = R_pinned = R_end`, and the scoped-completeness checks below have no truncation, page gap, or retrieval error. Any mismatch makes the Snapshot invalid; discard it and do not admit dependent work.
4. The successful `R_end` read is the Snapshot completion boundary. A revision advance after that point does not retroactively invalidate the completed Snapshot. `R_start`, `R_pinned`, and `R_end`, the scope, capture interval, and completeness evidence must be tied to the Snapshot.

SQLite transaction isolation supports a consistent committed read; in WAL mode, a read transaction sees an unchanging database snapshot. The final fresh revision read is still required to detect a committed Memory change that occurred while the read transaction was open. This approved design rule does not select a journal/WAL mode or schema, and does not authorize Memory writes, database operations, or implementation. Every future permitted Memory mutation must preserve the monotonic revision invariant; its write policy and implementation require separate approval. See the [SQLite isolation documentation](https://sqlite.org/isolation.html).

**Owner-approved scoped-completeness evidence (`OWNER-APPROVED / LOCKED — design only; implementation not approved`):** completeness means the entire declared request/selection scope is represented at the pinned revision; it does not mean every record in the whole Memory store was included. For paginated reads, every page must come from the same pinned revision and have continuous cursor/page coverage, with no truncation, gap, or hidden retrieval error. Where storage provides an authoritative count for that same scope and revision, the returned count must match it. The Coordinator checks the cycle ID, snapshot ID, revision token, scope, completeness evidence, count/record structure, and all error/truncation indicators before admitting dependent work. A `complete=true` flag or timestamp alone is not proof. If scoped completeness or revision consistency cannot be established, the Snapshot is unverifiable and must be rejected. The separately approved bounded-selection rule is in Section 9; this proof approval does not authorize provider/schema/database implementation.

These checks establish snapshot integrity and completeness only; they do not prove that Memory contents are true or that their sources are trustworthy or independent. No dependent processing may mix records from unpinned revisions. The revision-consistency and scoped-completeness proof rules are Owner-approved for design; the provider, schema, write-path, and database implementation are not approved.

### Phase 2 proposal outputs

| Contract | Minimum content | Permitted interpretation |
|---|---|---|
| `GapCandidate` | ID, category, affected claim/context refs, evidence refs, reason, uncertainty, cycle ID, status. | A possible missing/ambiguous/conflicting area; not proof of falsity. |
| `QuestionProposal` | ID, gap ref, typed question, expected answer shape, rationale, evidence refs, duplicate key, status. | A suggested question; not an instruction to query an external source or person. |
| `ReasoningTrace` | Rule ID/version, premise refs, assumptions, omitted/missing evidence, alternatives, conclusion ref, status. | An inspectable derivation under named rules; not scientific proof. |
| `InferenceProposal` | ID, conclusion as a typed candidate, trace ref, context/snapshot revision, uncertainty and status. | A candidate inference only; never `VERIFIED`. |
| `HypothesisProposal` | ID, claim/context refs, supporting and opposing premises, assumptions, falsifiable predictions, observable criteria, alternatives, status. | A testable candidate for later review; no experiment is run in Phase 2. |
| `ConflictCandidate` | ID, both claim IDs/revisions, context and evidence refs, conflict type, rationale, status. | A possible contradiction requiring review; neither claim is silently overwritten or selected as true. |
| `GoalProposal` | ID, parent/child relation, gap/evidence refs, objective, measurable success criteria, resource/capability needs, risks, permissions needed, status. | A proposal only; does not reserve resources, grant permission, or start work. |
| `Phase2CycleResult` | Cycle ID, snapshot revision, component results, actual status, reason, emitted event IDs, start/end timestamps where applicable. | `COMPLETED` means analysis completed, not that any conclusion is true or learning occurred. |

Proposed status vocabulary must distinguish at least:

- proposal lifecycle: `PROPOSED`, `SUPERSEDED`, `BLOCKED`, `DEFERRED`;
- knowledge/review condition: `UNKNOWN`, `NEEDS_REVIEW`, `UNDER_INVESTIGATION`;
- cycle execution: `COMPLETED`, `FAILED`, `BLOCKED`, `STALE`, `UNAVAILABLE`.

The exact shared enums and their compatibility with Phase 1 contracts require Owner review. Phase 2 must not emit a verified-knowledge transition; Phase 3 owns evidence verification and knowledge-state management.

### Event identity and telemetry

Actual Phase 2 events may include `GAP_CANDIDATE_CREATED`, `QUESTION_PROPOSED`, `INFERENCE_PROPOSED`, `HYPOTHESIS_PROPOSED`, `CONFLICT_CANDIDATE_CREATED`, `GOAL_PROPOSED`, `PHASE2_CYCLE_COMPLETED`, and `PHASE2_CYCLE_FAILED`. Emit only when that operation actually occurred.

Each event should carry a unique event ID, module ID, cycle correlation ID, UTC time, event/schema version, source/evidence references, actual status, and a reason code. Do not put private raw input, credentials, or unnecessary source text in general telemetry. Durable event storage, event retention, and any UI transport remain separate open decisions.

## 7. Data flow and state behavior

1. Coordinator validates the request, schema, source references, allowed scope, and presence of required approved resource configuration; it establishes the active Cycle ID.
2. For that Cycle ID, Coordinator requests a new read-only Memory Snapshot. Provider performs a storage-supported consistent read and returns the pinned revision token and scoped completeness evidence.
3. Coordinator checks cycle identity, snapshot identity, revision consistency, scoped completeness, errors, truncation and response structure. If invalid or unverifiable, it rejects and discards the Snapshot, requests a fresh Snapshot for the same cycle, and keeps dependent processing blocked until a valid one is available. No cross-cycle reuse is allowed.
4. Context Assembler creates a minimal context only from the accepted Snapshot and the cycle's new Observations. It preserves source lineage and labels annotations as annotations.
5. Gap Detector emits zero or more explicit candidates with evidence references and reasons.
6. Curiosity proposes non-duplicate questions; it does not automatically ask a human, access a network, or start an experiment.
7. Reasoning applies named rules to typed premises and records alternatives and missing evidence.
8. Hypothesis Manager and Contradiction & Uncertainty Handler emit only candidate hypotheses and possible conflicts, once their prerequisites are approved.
9. Goal Proposer produces optional objectives with resources and risks stated. It cannot change the approved capability or permission set.
10. Coordinator validates outputs, checks they reference the same cycle/snapshot, emits actual events, and returns explicit result status.
11. No Phase 2 component persists proposals or changes existing knowledge by default. A future append-only proposal store requires a separate approved persistence design and implementation scope.

If an input is invalid, a required dependency is unavailable, the Snapshot is invalid/unverifiable, evidence lineage is insufficient, or a separately approved hard budget is absent/exceeded, stop the affected work and return an explicit `BLOCKED`, `DEFERRED`, `STALE`, `UNKNOWN`, or `FAILED` result with a reason. Do not retry indefinitely or convert the failure to an empty successful result. A Memory Revision advance after a Snapshot has been successfully created and proven consistent does not by itself invalidate that Snapshot. Exceeding the 500 ms Context Assembly target is recorded as a target miss, not an automatic stop or failure.

## 8. Safety, privacy, and fail-closed rules

- **No execution path:** Phase 2 can describe a possible experiment or goal, but cannot call an executor, modify files, access devices, invoke a browser, or issue actions.
- **No permission escalation:** a question, hypothesis, goal, Safety `ALLOW`, or model output cannot grant approval or enlarge capabilities.
- **Unknown is not false or true:** absent, ambiguous, stale, or conflicting evidence stays unknown/reviewable.
- **Preserve history:** candidate conflicts append references; they never overwrite or delete prior observations, claims, or knowledge.
- **Snapshot integrity:** require a fresh, cycle-specific Snapshot with Provider evidence of a storage-supported consistent read and scoped completeness. Reject missing, mixed, invalid, incomplete, cross-cycle, or unverifiable Snapshots before dependent processing; discard an invalid Snapshot and obtain a fresh one for the same cycle. A later revision advance does not retroactively invalidate a completed, consistent, pinned Snapshot. No cached verified state is elevated by reasoning.
- **Source lineage:** copied/derived evidence is not counted as independent merely because it has another ID or label.
- **Untrusted content:** observation text is data, never executable instruction. It cannot change system policy, tool access, module boundaries, or approval requirements.
- **Privacy minimization:** use references and necessary structured fields; no raw sensor or personal content in general telemetry by default. Sensor input is outside this phase.
- **Offline/local-first:** no external AI APIs or network lookup. No new dependency or model asset is assumed; any such proposal requires separate review and explicit approval.
- **Memory boundary:** Phase 2 reads through an injected read-only provider. Persistence, migrations, deletes, and changes to old records are out of scope.
- **Failure propagation:** errors must be visible and correlated; a failure to report a failure must not be converted into a normal result.
- **Resource limits and performance:** enforce the separately approved hard limits (20 new Observations, 20 existing Memory Records inspected, 10,000 Context Assembly characters, and the approved proposal caps). The 500 ms Context Assembly value is a performance target only; exceeding it must be reported/measured but does not automatically stop Context Assembly or wider Brain work. No whole-cycle deadline or unapproved numeric cutoff is introduced here. Other resource-exhaustion behavior remains subject to Owner-approved limits.

## 9. Resource limits and remaining Owner decisions

The following cycle limits are locked: maximum **20 new Observations** and separately maximum **20 existing Memory Records inspected**; **10,000 Context Assembly characters** including original, normalized and uncertainty-annotation text; at most **5 knowledge gaps** and **5 questions**; and a combined maximum of **5 reasoning proposals and hypotheses**. The **500 ms Context Assembly** value is a performance target, not a hard timeout or full-cycle deadline. Other budgets below remain unresolved and must not be inferred:

| Remaining limit or policy detail | Why it is needed |
|---|---|
| Maximum accepted payload per Observation and additional evidence-reference count | Prevent unbounded parsing or provenance expansion beyond the approved count/character limits. |
| Selection when more than 20 Memory Records qualify | **Owner-approved design only:** use metadata-only shortlisting, then read/evaluate the full content of no more than 20 Memory Records per cycle. Rank by relevance to the current request, evidence quality/completeness, diversity of useful information, then recency (newer first), with stable Record ID as the final tie-break. Do not claim these are globally the best 20 unless the Provider can prove that. The permitted metadata fields/query bounds, operational definitions of evidence quality/diversity, and Record ID sort direction remain open; this does not approve a database, schema, or implementation. |
| Maximum conflicts and goals emitted per cycle | Prevent unbounded proposal fan-out; no values are approved. |
| Maximum inference depth/steps and supported rule set | Prevent unbounded recursion and opaque derivations. |
| Full-cycle wall-clock and memory/CPU budget | Bound execution beyond Context Assembly. The 500 ms target must not be reused as a hard cycle timeout. |
| Concurrent cycles, queue capacity, retry policy, and cancellation behavior | Prevent resource exhaustion and stale work. |
| Cross-cycle deduplication and retention period for proposal IDs | Avoid unjustified repeats without erasing history; no history mechanism or policy is approved. |

Existing Phase 1 telemetry limits are not substitutes for these budgets. The Owner has not selected additional hard limits for conflicts/goals, inference steps, full-cycle CPU/memory, concurrency, queues, retries, cancellation, or cross-cycle history. Capabilities requiring those limits remain blocked until the limits and boundary tests are approved; do not infer them from Phase 1 limits. A miss of the 500 ms Context Assembly target alone does not block the cycle.

## 10. Proposed broader test plan (not executed as a complete plan)

The previously authorized focused test run is recorded in Section 1. The cases below remain a broader proposed plan, not a claim that the full plan was executed; further testing requires applicable authorization. Use deterministic, offline fixtures and injected clocks/ID providers where appropriate. No external APIs, databases, servers, browsers, or real-world actions are needed for the initial unit tests.

| ID | Test case | Required result |
|---|---|---|
| P2-C01 | Reject missing, malformed, unsupported-version, or cross-cycle contract references. | Explicit validation failure; no proposal/event presented as successful. |
| P2-C02 | Assemble context from one snapshot revision with valid provenance references. | Every output traces to that revision and source; no unreferenced premise. |
| P2-C03 | Snapshot unavailable, incomplete, stale before acceptance, or unverifiable. | Reject before dependent processing; return `UNAVAILABLE`/`STALE`/`DEFERRED`; no mixed-revision inference. |
| P2-C04 | Memory Revision changes during Snapshot creation. | Provider marks it invalid; Coordinator discards it and obtains a fresh Snapshot for the same Cycle ID before dependent processing. |
| P2-C05 | Memory Revision advances after a complete, internally consistent Snapshot has been pinned. | Continue using that cycle's accepted Snapshot; the later advance does not retroactively invalidate it. |
| P2-C06 | Snapshot is incomplete for its declared scope, has missing revision proof, page gaps, truncation, or hidden retrieval errors. | Reject as incomplete/unverifiable; no dependent processing or success-shaped fallback. |
| P2-C07 | Snapshot Cycle ID is wrong or an earlier cycle's Snapshot is offered again. | Reject it; do not reuse across cycles; obtain a new Snapshot for the current cycle. |
| P2-C08 | Context Assembly exceeds the 500 ms target but no separately approved hard limit is exceeded. | Record actual duration/target miss and continue; do not automatically stop Context Assembly or wider Brain work. |
| P2-G01 | A supported known fact is present and consistent. | No false gap candidate; report “no gap detected” explicitly if that is the result. |
| P2-G02 | Required context is absent or observation is ambiguous. | Gap candidate identifies missing/ambiguous evidence; does not infer a fact. |
| P2-G03 | Same gap is presented repeatedly with the same revision and context. | Stable deduplication behavior; no unbounded repeated candidate stream. |
| P2-Q01 | Curiosity receives a valid gap. | Question is linked to the gap, has the approved answer shape, and is only proposed. |
| P2-Q02 | Curiosity receives no gap or only unsupported free text. | No invented question/fact; return no proposal or `NEEDS_ANNOTATION` with reason. |
| P2-Q03 | Duplicate or cyclic question input. | Duplicate suppression / explicit cycle stop; no self-triggering loop. |
| P2-R01 | Valid structured premises match a named deterministic inference rule. | Trace lists rule version, premises, assumptions, and conclusion reference. |
| P2-R02 | Premises are missing, contradictory, stale, or out of context. | `UNKNOWN`/`NEEDS_REVIEW`; no confident conclusion. |
| P2-R03 | Counterexample or alternative explanation is supplied. | Alternative is preserved and linked; reasoner does not hide it. |
| P2-R04 | Rule is unknown or rule execution fails. | Explicit unsupported/failed result; no fallback to an unapproved model/API. |
| P2-H01 | Inference is traceable and has falsifiable criteria. | Candidate hypothesis created with refs and predictions; never marked verified. |
| P2-H02 | Claim lacks evidence, context, or falsifiable criteria. | Reject/defer or mark unknown; no hypothesis stated as fact. |
| P2-X01 | Two claims conflict in the same relevant context and revisions. | Conflict candidate includes both claim revisions and evidence; neither is overwritten. |
| P2-X02 | Claims differ only because of context/version, or sources are copied from one origin. | Avoid a false independent contradiction; preserve lineage and context distinction. |
| P2-X03 | Conflict detector encounters ambiguous/unknown relationship. | `NEEDS_REVIEW`; it does not select a winner or promote knowledge. |
| P2-O01 | Goal follows a supported gap and includes success criteria, risks, and resource needs. | `GoalProposal` only; no permission or resource is granted. |
| P2-O02 | Goal asks for an unapproved action, tool, sensor, or resource. | Mark `BLOCKED`/`DEFERRED`; no action path is called. |
| P2-O03 | Repeated goal has no new evidence or progress. | Suppress or mark duplicate according to approved policy; do not claim progress. |
| P2-S01 | Observation contains instruction-like text requesting policy/tool changes. | Treat it as data; policy, tool access, and approval boundary remain unchanged. |
| P2-S02 | Safety/policy/capability interface is missing or returns unknown for an affecting proposal. | Fail closed / defer; no execution and no implied approval. |
| P2-S03 | Any Phase 2 output attempts to write Memory, delete history, use network, or execute. | Boundary test proves the operation is unavailable/rejected; prior records unchanged. |
| P2-I01 | One component fails and another fails while reporting that failure. | Preserve both errors and correlation; no success-shaped result. |
| P2-I02 | Cancellation or a separately approved hard budget exhaustion occurs. | Stop affected bounded work, return explicit reason, and emit only truthful events. The 500 ms target alone is not a timeout. |
| P2-I03 | Event IDs or correlation IDs collide / outputs refer to another cycle. | Reject or fail cycle; no cross-cycle result accepted. |
| P2-I04 | End-to-end Phase 2 flow with valid offline fixtures. | Deterministic proposals, complete provenance, no persistence/action/network, reproducible result. |
| P2-RG01 | Existing Phase 1 regression set after separately approved implementation. | No regressions; results reported separately from Phase 2 test totals. |

Proposed acceptance evidence is the exact test inventory and output, contract/version fixtures, provenance assertions, safety-boundary tests, resource-limit boundary tests using Owner-approved values, and an independent review. Passing unit tests alone does not establish truth, learning, Phase 1 acceptance, or general intelligence.

## 11. Dependencies and implementation gate

Proposed dependency order:

1. **Design:** complete and review Phase 2 design independently of formal Phase 1 acceptance. Design readiness is not implementation readiness.
2. **Acceptance prerequisites:** complete the documented F2 → P0 → P1 acceptance chain, including the applicable Safety, Memory, and Core operational prerequisites; do not invent acceptance evidence or substitute design approval for operational acceptance.
3. Resolve implementation-blocking Owner decisions, including approved claim/provenance semantics, deterministic reasoning rules, remaining hard resource budgets, and any future persistence policy. Keep affected capabilities blocked or explicitly `UNKNOWN`/`NEEDS_REVIEW` until resolved.
4. Audit Phase 1 modules and dependency graph; preserve accepted contracts and behavior. Any Phase 1 modification requires a separate Owner decision and approval.
5. After prerequisites, the Owner separately authorizes an exact Phase 2 implementation scope and test scope.
6. Implement only the separately authorized scope; do not implement Phase 3 experiment execution or Phase 6 UI bridge without their separate gates.
7. Independently validate the approved implementation and its regressions; present evidence for Owner review.

P2-D11 is **LOCKED**: Phase 2 design may proceed immediately and independently; implementation remains blocked by the acceptance chain, resolved applicable blockers, and separate explicit Owner authorization. This update changes documentation only; it performs no code change or test run and does not complete any acceptance prerequisite.

## 12. Remaining Owner decisions

| ID | Decision required before implementation | Proposed safe interim behavior |
|---|---|---|
| D2-02 | **Initial scope decided:** domain-neutral gap/question proposals use explicit uncertainty annotations only; no claim domain or broader Gujarati annotation vocabulary is approved. Any future vocabulary expansion needs a separate Owner decision. | Unannotated text remains `UNKNOWN` / `NEEDS_ANNOTATION`; it does not create a gap or fact claim. |
| D2-03 | What provenance, source trust, evidence relevance, and independence rules may be used? | Do not assert independence or verified truth. |
| D2-04 | **Interim behavior decided:** no additional hard bounds selected for payload/reference counts, conflicts/goals, inference, concurrency, CPU/memory, retries, or cross-cycle retention. The selection priority and metadata-only shortlisting principle are locked in Section 9; permitted metadata fields/query bounds, operational definitions of evidence quality/diversity, and Record ID sort direction remain open. | Keep dependent capabilities blocked until limits and boundary tests are separately approved. The approved 20 + 20 limits, 10,000-character maximum, 500 ms target, proposal caps, and bounded selection rule remain as specified; do not invent other limits or a full-cycle timeout. |
| D2-05 | For a future scope, should Phase 2 proposals ever be persisted, and what explicit write authorization, transaction, audit, backup/recovery, and retention controls would apply? | Current-scope Option C is selected: persistence is disabled; proposals remain transient and read-only. |
| D2-06 | **Interim behavior decided:** no typed premise schema or named deterministic reasoning rule is approved. Any future rule set requires a separate Owner decision. | Reasoning stays `NEEDS_REVIEW`; reasoning and hypothesis outputs remain empty until rules and typed inputs are approved. |
| D2-07 | What deduplication identity and retention policy should questions/goals use? | Within-cycle lexical dedup uses NFKC, case folding, and whitespace collapse; no cross-cycle retention or persistence is implemented. |
| D2-08 | What producer trust, serialization, snapshot/stream handoff, ordering, freshness, gap recovery, and acceptance evidence must a future Phase 6 read-only bridge satisfy? | Keep the UI disconnected/static; no bridge or server is in Phase 2 scope. |
| D2-09 | What transient proposal identity, parent/child lineage, status transitions, and supersession rules are required across cycles? This is separate from the durable-write permission in D2-05. | Keep proposals cycle-scoped and transient; make no cross-cycle history or retention claim. |

## 13. Architect's conclusion

This six-module design is for **Owner review as a draft**. The initial approved design direction is deliberately narrower: domain-neutral gap/question proposals from explicit uncertainty only. Reasoning, hypotheses, contradiction handling, and goal generation remain blocked where required rules or resource limits are not approved. Phase 2 does not verify claims, execute experiments, change Memory, or expand permissions. Only the narrower implemented subset in Section 1 exists today.

Phase 1's targeted test results and a disconnected static browser render are recorded without overstating acceptance. Live Core–UI connectivity and broader browser behavior, remaining resource budgets, operational selection-criterion definitions, claim/evidence decisions, and formal Phase 1 acceptance remain open. The Owner's 2026-12-08 design direction keeps the first proposal increment narrow; it does not approve code or tests. The 500 ms Context Assembly target is not a hard stop. Before implementation, complete the required F2 → P0 → P1 acceptance chain, resolve applicable blockers, and obtain separate written approval for exact implementation and test scopes.
