STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 5 — Consolidation, Autonomous Goals & Body Independence

## Objective and status

Organize long-term knowledge through non-destructive consolidation proposals, derive bounded learning goals from evidence-backed gaps, and maintain a universal Brain Core with optional body adapters. Consolidation, autonomous goal behavior and Body interface are reported `NOT IMPLEMENTED`.

## Modules and Python-file roles

| Module | Responsibility | Candidate Python role |
|---|---|---|
| Memory consolidation | Replay a protected snapshot and propose relations, summaries or organization changes. | `consolidation.py`; never delete source records. |
| Dream-like review | Offline/background re-analysis with clear limits and provenance; metaphor is not a consciousness claim. | May be a scheduled mode of consolidation, not necessarily another file. |
| Long-term knowledge organization | Maintain versioned relations, skill/context applicability and exceptions. | Memory-owned interface plus approved schema. |
| Autonomous learning goals | Propose goal hierarchy from validated gaps, uncertainty and task outcomes. | `goals.py`/planner only if responsibility warrants. |
| Curiosity learning cycles | Select bounded questions and avoid repeated no-progress loops. | Coordinator + Curiosity contracts; no autonomous action. |
| Body-independent Core | Ensure reasoning/memory contracts do not import a specific body or UI. | Core interfaces/contracts; refactor only after audit. |
| Body adapter boundary | Describe capabilities, sensor/action limits, consent and feedback per adapter. | `body_adapter.py`/per-device adapter after explicit approval. |
| Safe interaction boundary | Require current Safety and scope-bound human approval for real-world actions. | Safety/approval service boundary; fail closed. |

## Data and communication

Inputs: verified/versioned knowledge and skills, immutable experiences, current contradiction/review state, resource limits, capability manifest and prior goal progress evidence.

Proposed structures: `ConsolidationRun` (snapshot/checkpoint, scope, algorithm/config version, proposals, source refs, errors and resource use); `Goal` (ID/parent, gap/evidence, rationale, priority, resources, risk, plan, progress evidence, outcome and status); `BodyCapability` (body/adapter/version, sensors/actions, limits, consent, environment and status); `ActionRequest`/`ActionFeedback` with exact target, policy, approval, decision and actual outcome.

Candidate tables: `consolidation_runs`, `relations`, `goals`, `bodies`, `body_capabilities`, `adaptations`, `action_requests`, `action_decisions`, `action_feedback`; schema and persistence require approval.

Flow: protected memory snapshot → bounded replay → consolidation proposals → verification/version checks → goal proposal → resource/safety assessment → (separately approved) body request → Safety + human approval → adapter execution only if authorized → actual feedback → evidence-linked progress. Core operates without any Body; Body-specific adaptation never silently changes base knowledge.

## Safety, errors and recovery

No automatic forgetting, deletion, bulk rewrite or production restore. Backup and safety checks precede any separately approved operation. Goal creation grants no execution permission. Missing body identity/capability/consent is `UNKNOWN` and blocks action; body-specific source and adapter version must not be fabricated. Core continues independently if adapter/UI is disconnected. Consolidation failure leaves the protected snapshot unchanged; partial outcomes are proposals marked incomplete, not successful consolidation.

## Testing and acceptance

Focused cases: replay against immutable snapshot; deterministic reproducibility where required; provenance retained through relation/summary; failed run no mutation; old verified knowledge protected; goal fields and hierarchy validated; duplicate/no-progress goals bounded; unsafe goal makes zero executor calls; missing or changed capability blocks action; body feedback linked to exact request; Core operation without body; memory transfer does not override context/exception.

Acceptance: non-destructive history, evidence-linked goals, bounded resources, no body/UI dependency in Core contracts, and explicit approved policy for any body operation. Demonstrate using approved isolated tests and artifacts, not a live device unless separately authorized.

Downstream: Phase 6 needs stable module states, event contract and a trusted capability manifest; Phase 7 needs approved consolidation, goal, body and recovery test suites.

## Human approval gates

Separate approval for background processing, goal persistence, database changes, body adapter/file creation, sensors, local speech, any device/network/server and physical action. Source retention/forgetting and real-world action policy decisions remain open.
