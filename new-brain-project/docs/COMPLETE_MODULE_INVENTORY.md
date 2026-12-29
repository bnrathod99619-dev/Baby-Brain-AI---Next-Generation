STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Complete Module Inventory

## Scope and status labels

This is a logical responsibility inventory, not a one-file-per-module mandate. Preserve the Lock's seven foundational responsibilities while allowing cohesive implementation files and shared contracts. Future files, tables, and events below are proposals, not authorization to create or alter them. The current coding footprint comes from [`IMPLEMENTATION_STATUS.md`](IMPLEMENTATION_STATUS.md); no code was inspected or tested for this documentation-only blueprint.

- **EXISTS — reported:** existing status/manifest reports the component/file, but this document does not independently verify runtime behavior.
- **PARTIAL — reported:** limited or standalone behavior is reported; integration/capability is incomplete.
- **NOT IMPLEMENTED — reported:** current status explicitly says behavior is not implemented.
- **PROPOSED:** target responsibility; implementation and file boundary await review/approval.

## Inventory

| ID / phase | Module and brain-inspired role | Responsibility; input → output | Dependencies / boundary | Current status and likely Python location |
|---|---|---|---|---|
| M00 / P1 | Shared contracts & event envelope | Validate immutable observations, provenance, decisions, IDs, timestamps, state, and versioned event payloads. | Innate, coordinator, memory, all modules; no UI/body dependency. | EXISTS — reported: `src/baby_brain/contracts.py`; event completeness beyond current contracts is not claimed. |
| M01 / P1 | Brain Coordinator / internal state | Bound one learning cycle, correlate results, report incomplete stages and errors. | Contracts and injected module interfaces/store; does not execute body actions or initialize production storage. | EXISTS — reported: `src/baby_brain/coordinator.py`; intake only, no complete cycle. |
| M02 / P1 | Innate Core | Supply immutable baseline rules and bounded autonomous action classifications. | Independent of learned memory; cannot weaken policy. | EXISTS — reported: `src/baby_brain/innate_core.py`; limited allowlist. |
| M03 / P1 | Safety Governor | Evaluate action, risk, policy, capability, isolation, and approval to return allow/deny/defer. | Innate rules, contracts, trusted approval verifier and capability manifest (future). Decision-only; never executor. | EXISTS — reported: `src/baby_brain/safety.py`; approval authentication and action execution absent. |
| M04 / P1 | Perception / sensory intake | Raw text or approved sensor input + source/context → normalized observation, quality, uncertainty. | Contracts and approved input adapter; consent before sensor capture. | PARTIAL — reported: `src/baby_brain/perception.py`; standalone text validation/NFC, no Coordinator integration or other sensor adapters. |
| M05 / P1 | Attention / salience | Observation + bounded read-only memory context → explainable processing priority/novelty. | Perception, memory snapshot, risk/salience signals; no safety override. | PARTIAL — reported: `src/baby_brain/attention.py`; exact-text novelty, standalone; not the Lock's uncalibrated N/E/U/D formula. |
| M06 / P1 | Memory System | Experience, observation, evidence, versioned knowledge, skills, adaptation and provenance persistence/retrieval. | Contracts, explicit store injection, approved write policy; no silent promotion/deletion. | PARTIAL — reported: `src/baby_brain/memory_store.py`; SQLite schema/storage reported, but learning/verifier behavior is not present. |
| M07 / P1 | Event and telemetry foundation | Actual module transitions → timestamped/correlated, versioned, traceable events and state snapshots. | Shared contracts and source modules; later read-only bridge. | PROPOSED beyond existing event contracts; full event coverage/durable stream not reported implemented. |
| M08 / P2 | Knowledge-gap detection | Memory comparison, uncertainty, failed prediction → traceable gap candidate. | Memory snapshots, attention, evidence/reasoning interfaces. | NOT IMPLEMENTED — reported; location to be decided. |
| M09 / P2 | Curiosity | Prioritized gap → bounded, deduplicated questions and learning-goal proposals. | Gap detection, memory, reasoning feedback, resources, Safety for any experiment proposal. | NOT IMPLEMENTED — reported; candidate `curiosity.py` only if approved and justified. |
| M10 / P2 | Reasoning and contextual understanding | Premises + context + evidence → bounded inference, alternatives, explanation, uncertainty. | Memory, contracts, hypothesis interface; cannot mutate production memory or execute actions. | NOT IMPLEMENTED — reported; candidate `reasoning.py` only after file audit/approval. |
| M11 / P2 | Hypothesis and contradiction detection | Claim + premises + predictions + new evidence → testable hypothesis or conflict/review signal. | Reasoning, evidence lineage, revision-aware memory interface. | NOT IMPLEMENTED — reported; may be a cohesive part of reasoning rather than a separate file. |
| M12 / P2, P5 | Learning goal foundation / planner | Gap + evidence + resources → bounded main/development/task goal proposal, status, progress evidence. | Curiosity, safety, resource limits, actual outcome evidence. A goal never grants permission. | NOT IMPLEMENTED — reported; schema/behavior are future proposals. |
| M13 / P3 | Experiment planner | Hypothesis → falsifiable, bounded, reproducible plan with environment and expected evidence. | Hypothesis, approved sandbox capability, Safety, approval contract. Planning is not execution. | NOT IMPLEMENTED — reported; candidate experiment planning module not authorized. |
| M14 / P3 | Experiment safety classification / sandbox gate | Plan + environment/capability → classification, required approval, isolation decision. | Innate policy, Safety, resource limits, trusted isolation evidence. Unknown risk blocks/defer. | NOT IMPLEMENTED — reported; no executor or verified sandbox. |
| M15 / P3 | Experiment executor and feedback | Approved plan → actual bounded result/error; result → feedback record. | Separate executor, current approval, safety recheck, approved sandbox; no physical action by default. | NOT IMPLEMENTED — reported. |
| M16 / P3 | Evidence collection and source evaluation | Result/source → provenance-linked evidence, quality/lineage/independence assessment. | Contracts, memory, evidence policy; unknown lineage is not independent. | NOT IMPLEMENTED — reported as engine behavior; storage records do not establish trust. |
| M17 / P3 | Verification and knowledge state management | Claim + current supporting/opposing evidence + revision → review decision/proposal. | Evidence, transactional all-path guards, approved criteria; no stale promotion. | NOT IMPLEMENTED — reported as an engine. Storage guards alone are not verification. |
| M18 / P4 | Learning and knowledge formation/revision | Verified result → versioned knowledge/skill update proposal, with provenance. | Verification, memory transaction boundary, policy and regression evidence. | NOT IMPLEMENTED — reported. |
| M19 / P4 | Error detection and self-correction | Expected/actual comparison → root-cause and correction proposal, sandbox/regression results. | Reasoning, version history, approved isolated testing, rollback. | NOT IMPLEMENTED — reported. |
| M20 / P4 | Retention / continual-learning evaluator | Frozen old-task baseline + post-learning evaluation → per-task/aggregate report. | Human-approved dataset, scoring, held-out split and strict `>95%` interpretation. | NOT IMPLEMENTED — reported; no benchmark result established. |
| M21 / P5 | Memory/dream consolidation | Protected memory snapshot → replay and consolidation proposals with source links. | Memory, backup, versioning, resource limits; no autonomous deletion. | NOT IMPLEMENTED — reported. |
| M22 / P5 | Body-independent Core boundary | Core request/decision → neutral capability-based interface; maintain operation without a body. | Contracts, Safety, explicit adapter interface; Core must not import device implementation. | PROPOSED; no Body interface reported implemented. |
| M23 / P5 | Body adapter / action feedback | Approved capability-bound request ↔ device-specific result, with consent and provenance. | Safety + trusted approval + per-body capability contract; physical actions require explicit approval. | NOT IMPLEMENTED — reported. |
| M24 / P1–P6 | Read-only telemetry bridge | Consistent snapshot + ordered actual events → bounded consumer stream and resynchronization. | Core event contracts; no writes or control path; bridge/server approval. | NOT IMPLEMENTED — reported. |
| M25 / P1, P6 | 3D Brain UI / Gujarati operator interface | Actual read-only telemetry → clear module state, history, errors, memory/learning views and safe operator input path. | Bridge, approved asset, UI-only state, separate command/approval channel. | NOT IMPLEMENTED — reported; old GLB/model must not be reused. |
| M26 / P1–P7 | Audit, diagnostics and error reporting | Explicit errors, operation/provenance links, approval decisions and recovery outcomes. | Contracts, storage, privacy/redaction policy; no broad swallowing or success-shaped fallback. | PARTIAL/PROPOSED; current persistence audit is reported, but full end-to-end audit is not. |

## Logical communication and dependency rules

- Use immutable, schema-versioned contracts; avoid direct mutable cross-module objects.
- Coordinator owns the cycle and the Curiosity ↔ Reasoning bounded feedback loop; those modules do not import each other concretely.
- Memory stores records; it does not independently decide truth. Verification evaluates claims; Learning proposes versioned changes.
- Safety decides but does not execute. Body adapters execute only the separately approved operation and report actual outcome.
- Telemetry is one-way/read-only from Core to UI. UI input, approval, and Core events are distinct channels.
- Every transition/event includes applicable event ID, module, correlation/cycle ID, UTC timestamp, schema/policy/version, provenance references, state and reason; private raw sensor text is not copied into general telemetry by default.
- Unknown event status, missing sequence, stale snapshot, unsupported claim, failed audit, or storage error is explicit and fail-closed where safety or truth is affected.

## Data structures and future table families

Existing status reports a SQLite store for source/provenance, episodes/observations, evidence, verification, knowledge versions, and audit. Exact current schema is not independently inspected here. Future logical groups in [`../database/DATABASE_DESIGN.md`](../database/DATABASE_DESIGN.md) include: `sources`, `episodes`, `observations`, `knowledge_records`, `knowledge_versions`, `knowledge_exceptions`, `evidence`, `relations`, `hypotheses`, `experiments`, `experiment_results`, `goals`, `questions`, `skills`, `skill_versions`, `bodies`, `body_capabilities`, `adaptations`, `action_requests`, `action_decisions`, `action_feedback`, `corrections`, `consolidation_runs`, `reflection_reports`, `audit_log`, `approval_records`, and `policy_versions`. These are logical proposals and may be consolidated or split after schema review; no migration is approved.

## Review checklist for adding a module

Before any module or file is approved: establish a unique functional role; current/future status; typed input/output; owner of contract and persistence; imports allowed/prohibited; failure and recovery behavior; safety/approval boundary; memory/evidence impact; actual-event telemetry; UI status semantics; focused unit/integration/regression tests; and evidence-backed acceptance. Audit existing files first; a responsibility name does not require a separate Python file.
