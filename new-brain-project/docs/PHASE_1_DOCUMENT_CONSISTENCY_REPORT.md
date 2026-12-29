# Phase 1 Document Consistency Report

**STATUS: DRAFT — OWNER REVIEW REQUIRED**  
**Authority:** `PROJECT_LOCK_Gujarati_Master_v4.md` is the only Project Lock. It was read completely and left unchanged.

## 1. Finding summary

The project has substantial architecture and Phase 1 planning documents, but they are not a single approved, source-synchronized baseline. Core/UI specs and telemetry v3 are drafts. Some older documents describe the earlier implementation or historical results; they must not be used as proof of current `phase1_greenfield` behavior. Contract v3 accurately identifies the current Core/UI mismatch but remains a proposal. No document can authorize a conflicting Lock rule or fill in an Owner decision.

## 2. Relevant-document inventory

“Inspected” means read as relevant text in this audit, not independently validated as correct. All listed documents remain at their existing status; this audit does not approve or alter them.

| File/document | Actual status / inspected? | Dependencies or purpose | Consistency issue / unresolved item |
|---|---|---|---|
| `PROJECT_LOCK_Gujarati_Master_v4.md` | Supreme; fully read. | Project authority. | Current-scope Option C is now recorded: Memory Persistence remains DISABLED. A future persistent-write policy remains a separate Owner decision; no write authorization is implied. |
| `PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md` | Draft; inspected. | Combined Phase 1 scope and handoff. | Must reflect actual source roots/tests and unresolved start/approval gate. |
| `PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md` | Draft; inspected. | Seven Core module responsibilities and dependencies. | Lists intended behavior, not proof; tests for greenfield source absent. |
| `PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md` | Draft; inspected. | Static UI, read-only seam, status and Phase 6 integration boundary. | Source files exist but no UI tests/bridge; manifest and terminal contract decisions remain. |
| `COMPLETE_PHASE_1_BLUEPRINT.md` | Draft; inspected. | Phase 1 objective, modules, data, safety and tests. | Some text uses older filenames such as `safety.py`/`memory_store.py`; greenfield root now uses `safety_governor.py`/`memory_foundation.py`. |
| `MASTER_ARCHITECTURE_BLUEPRINT_PHASE_0_TO_7.md` | Draft; inspected. | Cross-phase architecture and evidence distinctions. | Historical status and proposed Phase 6 boundary require reconciliation with current files/Owner decisions. |
| `SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v2.md` | Draft; inspected in supporting review. | Earlier telemetry contract proposal. | Superseded as a proposal by v3 but not approved; duplicate policy disagreement exists. |
| `SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md` | Draft; inspected. | Proposed stream, snapshot, event and status contract. | Explicitly not implemented; notes correlation mismatch, no ledger, nonzero-snapshot UI rejection, trust/lifecycle decisions. |
| `ARCHITECTURE_DECISION_RECORDS_TELEMETRY_v1.md` | Draft; inspected. | D1–D7 recommendations. | Recommendations remain unapproved. |
| `TELEMETRY_STREAM_LIFECYCLE_DECISION_RECORD.md` | Draft; inspected in v3 consistency review. | Stream/epoch resource and restart policy. | No Owner-approved lifecycle or implementation. |
| `DUPLICATE_EVENT_POLICY_DECISION_RECORD.md` | Draft; inspected in v3 consistency review. | Duplicate event choices. | Conflicts with older `FINAL_CONTRACTS_AND_EVENTS.md` proposal that allows ignore/dedupe. |
| `CONTRACT_V3_INTERNAL_CONSISTENCY_REVIEW.md` | Draft; inspected. | Cross-check of v3 and ADRs. | Confirms unresolved source mismatch and no runtime validation. |
| `PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md` | Draft; inspected. | Lock and blueprint reconciliation. | Documents Lock write conflict and Core/UI mismatch; needs status update only after approval. |
| `STEP_3_5_AND_PHASE_1_MINIMAL_CORRECTION_REPORT.md` | Draft; inspected. | Prior C1/M1–M5 correction planning. | Historical FAIL and decision warnings; not proof changes or tests occurred. |
| `PHASE_1_STATIC_REVIEW_AND_TEST_CASE_PLAN.md` | Draft; inspected. | Static criteria and proposed TC cases. | Explicitly NOT EXECUTED; earlier audit is historical; compare current code and mark per-item status. |
| `ARCHITECTURE_CORRECTION_BLUEPRINT.md` | Draft; inspected. | H01–H07/M01–M09 correction proposals. | Proposed changes do not equal current source correction or authority. |
| `FINAL_CONTRACTS_AND_EVENTS.md` | Draft; inspected by referenced consistency reports. | Historical event semantics. | Duplicate policy differs from later rejection proposal; reconcile, do not silently choose. |
| `FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md` | Draft; inspected through supporting reports. | Human approval/trust model. | Trusted approval mechanism absent; `approval_verified` field mismatch remains. |
| `FINAL_DATABASE_EVOLUTION_PLAN.md` / `database/DATABASE_DESIGN.md` | Draft; inspected. | Proposed memory tables, transaction and evolution principles. | No database exists/was opened; backup/recovery, write policy and operational mechanics remain unverified. |
| `phase1_greenfield/database/schema.sql` | Proposed SQL text; inspected. | Fresh schema, provenance, observations, knowledge, events and audit. | Not executed; foreign keys must be enabled by future connection; not an approved migration or recovery proof. |
| `FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md` | Draft; inspected. | Test categories and acceptance requirements. | Historical passing counts do not prove current source; independent evidence absent. |
| `FINAL_DEVELOPMENT_ROADMAP.md` | Draft; inspected. | Phase dependencies and gates. | Must not treat historical reported tests as current; Phase 2 blocked pending acceptance. |
| `FINAL_RISK_REGISTER.md` | Draft; inspected. | Risks, Owner decisions and residual risk. | Risks are proposals/open; update with current greenfield findings only after approval. |
| `IMPLEMENTATION_STATUS.md` | Historical status; inspected. | Earlier implementation reports. | Refers to other source root/API and reported persistence/tests; cannot establish greenfield status. |
| `COMPLETE_MODULE_INVENTORY.md`, `FILE_MANIFEST.md` | Planning inventories; inspected as identified. | Intended file/module set. | Planning lists are not exact source/test evidence; paths and implemented status need reconciliation. |
| `3D_BRAIN_MODEL_AND_REGION_MAPPING_PROPOSAL_v1.md` | Draft; identified in project docs/history. | Proposed anatomy/UI mapping. | Design-only; no asset selection or approval. |
| `PROFESSIONAL_3D_BRAIN_VISUAL_BLUEPRINT_v1.md` | Draft; identified in project docs/history. | Detailed visual proposal. | Does not authorize implementation; Phase 6/model/provenance decisions remain. |
| `new-brain-project/tests/*.py` | Existing tests, read as needed. | Earlier `src/baby_brain` API. | Do not count as coverage for greenfield or copy as new tests. |
| Contract v1 | Not found as standalone project document. | Earlier conversation attachment, referenced by later consistency reports. | Treat as historical attachment only; do not assume project file/current approval. |
| `.claude/agents/brain-architect.agent.md`, `brain-developer.agent.md`, `brain-tester.agent.md` | Present; referenced by prior architecture docs. | Role and approval boundaries. | No separate UI agent instructions were located. |

## 3. Source/document mismatches and conflicts

1. **Two code roots:** `new-brain-project/src/baby_brain/` and `new-brain-project/phase1_greenfield/src/baby_brain/` are different implementations with different APIs. The tests under `new-brain-project/tests/` target the former; the official greenfield audit targets the latter. Historical reports must identify the root/revision.
2. **Module filenames:** older blueprint text mentions `safety.py` and `memory_store.py`, while the greenfield package uses `safety_governor.py` and `memory_foundation.py`. This is a path/inventory drift, not an instruction to rename/reuse files.
3. **Memory claims:** earlier status/test docs describe active SQLite persistence; greenfield Memory is explicitly disabled and its schema is text-only. These statements apply to different implementations and cannot be blended.
4. **UI status:** historical status says UI/bridge is absent; current greenfield UI source/config exists, but is a static conceptual UI with a disconnected reader. Neither static source presence nor a historical “not implemented” label proves runtime rendering or live telemetry.
5. **Telemetry proposal vs source:** v3 proposes identity ledger, complete handoff and recovery; Core source lacks complete identity ledger; UI rejects any nonzero sequence snapshot. The proposal is not implemented.
6. **Correlation:** v3/correction reports identify Core `ModuleStatus` missing correlation while UI requires terminal correlation. Current source confirms this mismatch.
7. **Duplicate semantics:** old `FINAL_CONTRACTS_AND_EVENTS.md` describes ignoring/deduplicating identical IDs; later corrections/v3 recommend explicit duplicate rejection/resync. Owner choice remains open.
8. **Persistence authority:** The Owner selected Option C for the current scope and the Project Lock records Memory Persistence as DISABLED. No current-scope persistent writes or database operations are authorized. A future persistent-write policy remains a separate Owner decision.
9. **Testing claims:** prior report/docs cite counts or outcomes, but this audit did not find reproducible current-greenfield test artifacts. `PHASE_1_STATIC_REVIEW_AND_TEST_CASE_PLAN.md` expressly says tests are not executed.
10. **Accessibility issue history:** prior static report noted high-contrast media nesting. Current CSS places reduced-motion, forced-colors and increased-contrast blocks separately; static source appears corrected, but no browser test proves behavior.
11. **Phase boundary:** Phase 1 UI spec reserves full integration and advanced visualization for Phase 6. New visual proposals and v3 are design drafts, not authorization to move integration into Phase 1.

## 4. Recommended document reconciliation

After Owner approval, create one source-of-truth implementation status table that records root/path, official module ID, implementation status, evidence/limitations, matching test path, latest independently executed revision and approval. Mark historical sources and results as historical, keep the six new reports in draft until reviewed, reconcile duplicate and write-policy wording, and cross-link all requirements to the matrix. Do not rewrite or weaken Project Lock v4.

## 5. Consistency conclusion

**Not fully consistent and not implementation-ready.** The Lock authority is clear; supporting documents and actual source are not fully synchronized. No unresolved contradiction is resolved by this report. Owner decisions OD-01–OD-17 are tracked in [PHASE_1_OWNER_DECISIONS_REQUIRED.md](PHASE_1_OWNER_DECISIONS_REQUIRED.md). The ordered correction/dependency plan is in [PHASE_1_REMEDIATION_AND_CLOSURE_PLAN.md](PHASE_1_REMEDIATION_AND_CLOSURE_PLAN.md).
