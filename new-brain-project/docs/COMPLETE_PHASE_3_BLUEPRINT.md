STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 3 — Experiment, Evidence & Verification

## Objective and status

Define testable, bounded experiment plans; require applicable Safety and human approval before execution; capture actual outcomes and source lineage; assess supporting and opposing evidence; and manage explicit knowledge review states. Experiment executor and full verification engine are reported `NOT IMPLEMENTED`. Storage-level guards are not proof of independent evidence or scientific truth.

## Modules and Python-file roles

| Module | Responsibility | Candidate Python role |
|---|---|---|
| Experiment planner | Hypothesis → falsifiable plan, predicted outcomes, variables, environment/version and stop criteria. | `experiment_planner.py` or cohesive `experiments.py`. |
| Experiment risk classifier | Classify digital/sandbox/real-world impact and require applicable approval/isolation. | Safety-owned policy/interface; never a separate uncontrolled bypass. |
| Controlled executor | Execute only in approved, verified isolated environment; return actual result/error. | `experiment_executor.py`, if separately approved. |
| Evidence collector | Preserve actual result, source lineage, acquisition method, context, time and uncertainty. | `evidence.py` or memory-owned interface. |
| Source trust / independence evaluator | Assess origin, copy lineage, conflicts, quality and approved independence criteria. | Future verification service; labels alone are insufficient. |
| Claim matching | Bind evidence to exact claim, context and version, preventing mismatched promotion. | Verification contract/guard. |
| Verification / knowledge state manager | Evaluate current evidence, record review and propose allowed state transition. | `verification.py`, after all-path guards are designed and approved. |

## Data, flow and state

Proposed structures: `ExperimentPlan` (plan ID, hypothesis revision, method, environment/version, inputs, risks, stop conditions, approval requirements); `ExperimentResult` (execution ID if assigned, actual start/end, outcome/error, environment, source/plan links, approval receipt reference); `EvidenceRecord` (immutable evidence ID, origin/derivation lineage, acquisition/context, claim/version refs, quality/relevance assessment, reviewer and uncertainty); `VerificationReview` (current claim/context/revision, supporting/opposing evidence snapshot, policy version, outcome, reason, actor and audit ref).

Future table families: `experiments`, `experiment_results`, `evidence`, `knowledge_versions`, `knowledge_exceptions`, `verification_reviews`, `approval_records`, `audit_log`. Exact schema and transaction behavior need review and migration approval.

Flow: hypothesis → plan → risk/Safety → isolation check → applicable approval → authorized executor → actual result → evidence collection → claim/context/revision match → review of supporting and opposing evidence → verified proposal or `NEEDS_REVIEW`/`INCONCLUSIVE`/`DISPROVEN` decision under approved criteria. `NOT_RUN`, `BLOCKED`, `FAILED`, and `COMPLETED` are distinct; `COMPLETED` describes an actual result, not truth.

## Safety, errors and recovery

No executor call before all applicable gates; unknown or unavailable Safety, approval, capability or isolation blocks/defer. Physical/real-world actions require explicit human approval. A sandbox label is not proof of isolation. No network or external AI API by default. A single experience, repeated/copy-derived sources, two self-declared group labels, or a missing contradiction check is not sufficient proof.

Promotion must re-check exact claim/context, latest revision, all committed supporting/opposing evidence, source lineage, relevance, quality, policy and any required approval in one serialization/transaction boundary. Contradictory evidence or documented insufficiency causes an atomic review state and audit while preserving previous immutable versions. If these guards are unavailable, affected promotions/read/use fail closed. Commit/audit failure returns explicit error and no success-shaped outcome. External side effects cannot be assumed atomic or exactly-once; uncertain executor outcomes require reconciliation before retry.

## Testing and acceptance

Focused tests: plan vs execution distinction; no executor call for `NOT_RUN`/`BLOCKED`; risk/approval/isolation failure; timeout and partial/uncertain outcome; provenance and copied-source lineage; claim/context mismatch; supporting/opposing evidence; late contradiction and insufficiency; both evidence-before-promotion and promotion-before-evidence orderings; concurrent/stale revision; failed commit/audit leaves no partial state; only approved transition matrix accepted; old version history remains available.

Acceptance: unauthorized executor calls = zero in the approved test set; no single experience promoted; actual results trace to plan/environment/approval; review decision uses current revision and evidence; errors never masquerade as success. These are future acceptance requirements, not results.

Downstream: Phase 4 requires approved evidence policy, revision-aware verified-state reads, atomic promotion/review guards, backup/recovery evidence and an approved test protocol. Phase 5 uses verified/versioned records only.

## Human approval gates

Explicit approvals required for experiment executor, sandbox tooling/isolation, test execution, evidence policy, verification criteria, DB writes/migration and any physical or externally affecting experiment. Minimum evidence, source trust and independence remain Human Decisions.
