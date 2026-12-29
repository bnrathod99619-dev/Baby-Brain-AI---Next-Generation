# Development Roadmap — Legacy 0–13 Workstream Breakdown

> **Current status and numbering (2026-12-08):** This file preserves an older 0–13 workstream breakdown. Its phase numbers are not the current top-level project phases and do not map one-to-one to them. In particular, the “Phase 2 — Innate Core and Safety” below is not the current “Phase 2 — Intelligence Foundation.”
>
> All work remains subordinate to the [authoritative Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md). Use the [canonical Phase 0–7 plan](../docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md) for current phase scope, the [detailed gated roadmap](../docs/FINAL_DEVELOPMENT_ROADMAP.md) for prerequisites, and [implementation status](../docs/IMPLEMENTATION_STATUS.md) for reported evidence. Current Phase 2 design is limited to the approved proposal-only scope in the [Phase 2 design draft](../docs/PHASE_2_ARCHITECTURE_TECHNICAL_DESIGN_DRAFT.md). Further Phase 2 implementation remains blocked until the F2 → P0 → P1 acceptance chain, applicable blocker decisions, and separate exact-scope Owner authorization are complete.
>
> The historical status lines below are retained for context; they are not current acceptance evidence or implementation authorization.

User એ નવા project માં code development મંજૂર કર્યું છે; actual device, network, production action અને safety-policy ફેરફાર માટે અલગ approval gate યથાવત્ છે.

## Phase 0 — Architecture Approval

- documents review;
- inconsistencies resolve;
- project folder approval;
- lock and safety docs freeze;
- implementation approval gate.

Exit: development permission received; architecture gaps documented.

Status: COMPLETE.

## Phase 1 — Foundation Skeleton

- minimal package layout and typed immutable contracts;
- stdlib-only dependency baseline;
- unit-test harness;
- no external API.

Exit: contracts and safe defaults pass focused tests. Configuration and logging remain pending.

Status: IMPLEMENTED; tests passing.

## Phase 2 — Innate Core and Safety

- immutable autonomous allowlist;
- allow/deny/defer decisions;
- fail-closed handling for unknown risk, action, sandbox and physical requests.

Exit: safety decision matrix passes; no action executor.

Status: IMPLEMENTED; tests passing. Trusted approval workflow remains NOT IMPLEMENTED.

## Phase 3 — Brain Coordinator

- typed observation intake;
- correlated event envelope;
- unimplemented stages reported without simulated activity.

Exit: coordinator tests pass.

Status: IMPLEMENTED; tests passing; stops after observation intake.

## Phase 4 — SQLite Memory Foundation

- explicit initialization and versioned schema;
- provenance and episodic observation records;
- evidence, verification history, knowledge versions;
- backup and integrity checks;
- no automatic project database creation.

Exit: memory transactions, evidence gate and backup tests pass.

Status: IMPLEMENTED; tests passing; no project database file created.

## Phase 5 — Observation and Attention

- sensor abstraction;
- text adapter first;
- normalized observations;
- attention and risk signals;
- duplicate suppression.

Exit: grounded telemetry and repeated warning tests pass.

## Phase 6 — Curiosity and Hypothesis

- knowledge-gap detection;
- question deduplication;
- falsifiable hypothesis representation;
- proposal only; no experiment execution.

Exit: gaps and hypotheses trace back to source observations.

## Phase 7 — Reasoning and Experiment

- deterministic reasoning and contradiction detection;
- sandbox protocol and risk assessment;
- no physical or external-system execution.

Exit: experiment plans are gated; unsafe/unassessed plans defer.

## Phase 8 — Verification and Learning

- independent evidence and knowledge promotion;
- error-correction proposals;
- versioned updates and regression controls.

Exit: one experience cannot promote verified knowledge.

## Phase 9 — Consolidation and Self-Reflection

- replay-based proposal generation;
- retention reporting;
- no automatic deletion of memory.

Exit: evidence and rollback history remain intact.

## Phase 10 — Goals and Planning

- goal hierarchy and priority;
- bounded resources and non-repeating progress;
- safety review before action.

Exit: goals are proposals; actions remain separately gated.

## Phase 11 — Body Interface and Brain Integration

- body capability contract;
- action feedback and adapter boundaries;
- full learning-cycle integration;
- local telemetry contract.

Exit: deny-by-default and human approval tests pass; no live hardware without separate permission.

## Phase 12 — 3D UI

- read-only telemetry bridge;
- approved brain model/regions;
- real-state views;
- stale/error behavior and accessibility.

Exit: UI does not mutate Core or fabricate state.

## Phase 13 — Testing and Benchmarking

- module, integration, safety and database suites;
- retention and long-run tests;
- benchmark baseline and artifact evidence;
- regression/recovery review.

Exit: measured results; no capability claimed without test evidence.
