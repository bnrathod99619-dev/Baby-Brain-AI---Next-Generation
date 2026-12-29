STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 4 — Learning, Self-Correction & Continual Learning

## Objective and status

Convert sufficiently reviewed evidence into versioned knowledge/skill proposals, identify prediction errors, test corrections without damaging protected capability, and measure retention. Learning, self-correction and retention evaluation are reported `NOT IMPLEMENTED`; no promotion, rollback or benchmark result is approved by this blueprint.

## Modules and Python-file roles

| Module | Responsibility | Candidate Python role |
|---|---|---|
| Learning engine | Accepted verification review → knowledge/skill version proposal with provenance and limits. | `learning.py`; file boundary subject to audit. |
| Knowledge formation/revision | Create immutable version records; maintain status, evidence, exceptions and supersession. | Memory/learning interfaces; no direct unguarded write. |
| Error detector | Compare predicted and actual outcome, identify mismatch class and affected capability/version. | `error_detection.py` or reasoning-owned function. |
| Self-correction | Root-cause analysis and evidence-backed correction proposal. | `correction.py` or cohesive learning module. |
| Continual-learning evaluator | Compare frozen prior-task performance to post-learning performance and report uncertainty. | `retention_evaluator.py` or test tooling. |
| Rollback/recovery planner | Propose history-preserving version reversal/recovery with backup and audit. | Recovery design/service; not autonomous production restore. |

## Data, communication and flow

Inputs: Phase 3 reviewed verification result; exact claim/context/revision; evidence and provenance; prior immutable knowledge/skill versions; approved regression baseline.

Proposed structures: `LearningProposal` (source review, before/after version, evidence, reason, confidence/uncertainty, policy and status); `CorrectionProposal` (expected/actual, error type, root-cause evidence, affected versions, proposed change, sandbox result and regression refs); `RetentionReport` (dataset/version, task order, baseline/post scores, scoring direction, per-task/aggregate and worst task, uncertainty, leakage checks, evaluator/reviewer); `RollbackProposal` (target version, current revision/evidence check, reason, recovery plan and approval requirement).

Future table families: `knowledge_records`, immutable `knowledge_versions`, `skill_versions`, `corrections`, `retention_reports`, and append-only `audit_log`. All schema changes require separate review/approval.

Flow: approved verification → learning proposal → all-path transaction guard/revision recheck → new version with provenance → old-capability regression → accept/reject proposal under approved policy → error detection/correction loop → isolated test → history-preserving rollback proposal if needed. No learning module directly modifies policy/innate safety or silently overwrites knowledge.

## Safety, error handling and recovery

Keep old verified version and evidence intact; a new version cannot replace prior data. Uncertain evidence or unresolved review remains `NEEDS_REVIEW`/`UNKNOWN`. Before any production-relevant rollback or recovery, require separate approval, backup, reconciliation and audit continuity. A score cannot trigger deletion or change safety limits. Learning failure leaves prior state intact and returns explicit error. Regression failure blocks promotion/release; unknown baseline is `NOT EVALUABLE`, not a pass.

## Testing and acceptance

Focused cases: one experience cannot promote; version and audit atomicity; invalid transition rejection; correction premise/evidence trace; rollback preserves history; concurrent evidence invalidates stale proposal; failed transaction has no partial state; regression suite includes old capabilities; held-out split prevents leakage; higher-is-better retention uses positive baseline; lower-is-better error reported separately; zero/negative baseline is `NOT EVALUABLE`; exactly 95% does not meet the Lock's strict `>95%` target.

Acceptance evidence: each accepted version has review/provenance references; previous versions retrievable; correction is reproducible and regression-tested; retention outcome is produced under Human-Owner-approved benchmark and scoring rules. No test execution or performance claim occurs as part of this document.

Downstream: Phase 5 requires verified versioned knowledge, reviewed rollback/backup design, reliable task-retention evidence, and separate approval for consolidation and goal persistence.

## Human approval gates

Approval required for code, tests, persistent writes, benchmark dataset/scoring/pass criteria, schema/migration, policy changes, backup/restore, bulk changes and production activation. The `>95%` target is from the lock; dataset and operational measurement decisions remain open.
