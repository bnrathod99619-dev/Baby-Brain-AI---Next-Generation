STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Complete Master Development Plan

## 1. Purpose and authority

This is the planning index and integrated Phase 0–7 blueprint for Baby Brain AI — Next Generation. It authorizes documentation planning only; it does not authorize implementation, test execution, database operations, package installation, server/network use, or device access.

**Final authority:** By the Human Owner's final confirmation, [`PROJECT_LOCK_Gujarati_Master_v4.md`](../../PROJECT_LOCK_Gujarati_Master_v4.md) is the sole and highest Project Lock for all architecture, development, testing, documentation and Phase 0–7 work. `PROJECT_LOCK.md` is intentionally absent: do not replace, rename, copy or create an alias for the v4 file. Older documents are subordinate wherever they differ. No lock file was changed. The lock's rules and the additional brain-inspired architecture requirements are planning constraints, not evidence that capabilities exist.

The specifically referenced legacy `Baby_Brain_AI_Complete_Development_Master_Plan.md` was not present in the discovered project Markdown files. This new document is the proposed integrated plan; it does not claim to be that file's history or an approved replacement.

## 2. Vision and design invariants

The target is an experimental, developmental artificial-brain system inspired by functional principles of human cognition—not a conventional chatbot and not a claim of biological equivalence, consciousness, sentience, or human-level intelligence.

Target learning loop:

`Experience → Perception → Attention → Memory ↔ Curiosity ↔ Reasoning → Hypothesis → Safety Check → Approved Experiment → Evidence → Verification → Learning → Self-Correction → Consolidation → Autonomous Learning Goals`

The loop is bounded and may revisit earlier stages when evidence, contradiction, uncertainty, or risk requires it. A plan is not execution; an observation or hypothesis is not verified knowledge; an execution result is not proof of truth.

Non-negotiable architecture invariants:

- Local-first Python + SQLite; no external AI API key or unapproved network dependency.
- Brain Core, Memory, Event/Telemetry, Body Interface, and 3D UI are separate boundaries. Core does not depend on a particular body or UI.
- No real-world action, risky experiment, production change, or permission escalation without the applicable explicit human approval.
- Preserve provenance, evidence, versions, and audit history. No silent deletion, overwrite, or promotion.
- Missing, stale, unsupported, or unknown information remains explicitly unknown; it must not be presented as success, truth, or activity.
- Every implemented module must emit traceable, timestamped events for its actual operations and state transitions. Unimplemented capabilities remain `NOT_IMPLEMENTED`.
- Owner-facing workflows should progressively support Gujarati-language accessibility without requiring Python literacy.
- 3D observability is designed from Phase 1; static design may precede the Core, but live activity requires real Core telemetry through a read-only boundary.
- A proposed file, module, table, metric, or phase is not implementation approval.

## 2.1 Research ZIP review and design inputs

The Owner-supplied **Foundational Research & Master Architecture** archive was inspected as research input. Its own research note classifies its capabilities and architecture as proposals, not proven results. It is subordinate to the Project Lock, current Owner decisions, and the zero-based project boundary.

The following ideas are incorporated as design principles, not claims of existing capability:

- **Developmental progression:** build and evaluate small, observable capabilities in dependency order; an experience or proposal is not verified knowledge.
- **Responsibility-based modularity:** define a module by its purpose, inputs, outputs, dependencies, failure/recovery behavior, and learning effect. Do not create one file per brain-inspired function unless the responsibility and dependency boundary justify it.
- **Separate curiosity from learning:** Curiosity proposes questions; evidence assessment, verification, and learning have separate responsibilities.
- **Memory stability with controlled change:** preserve provenance and prior versions; learning and correction produce reviewable proposals and never silently delete or overwrite history.
- **Error feedback:** compare predictions with actual evidence and expose discrepancies for review; a mismatch does not itself authorize automatic rule or policy changes.
- **Universal Core and optional adapters:** keep domain skills, UI, and Body-specific capabilities behind explicit interfaces. A capability or goal proposal does not grant permission to act.
- **Evidence-led evaluation:** use candidate evaluation families such as new-task learning, contradiction handling, correction, retention, transfer, and long-run stability. A metric or threshold is not adopted unless it is already in the Project Lock or separately approved.
- **Module design questions:** for every logical module, document its responsibility, inputs, outputs, dependencies, and failure/recovery behavior, including how evidence or feedback is handled. This is a design checklist, not a requirement for a separate source file per responsibility.
- **Source audit before changes:** for existing project code, record actual behavior, dependencies, evidence-backed implementation status, gaps, and whether to retain, update, or create. This applies to the current greenfield workspace; it does not authorize opening or reusing the legacy project.

The archive also contains an Owner Decision Log dated 2026-12-04. It records the following decisions:

| Archive decision | How this plan handles it |
|---|---|
| Clean-room greenfield; no legacy code/database reuse; Core/UI read-only boundary. | Consistent with the Project Lock; retain as a mandatory project invariant. |
| Phase 1 static review/test-case preparation and no unauthorized code, database, or test execution. | Treat as historical scope. Later current-project status records separate Owner-approved implementation and test activity; the archive entry is not blanket current authorization. |
| Core/UI freshness and bounded telemetry rules, including a 60-second ACTIVE expiry. | Align with current Phase 1 status and UI design where consistent; do not treat a timer as proof of Core activity or confuse UI freshness with Phase 2 snapshot revision validity. |
| One local SQLite design with separate Experience and Knowledge table groups. | Retain as a database design direction only. Persistence is disabled in current Phase 1; schema creation, migration, and writes still need their applicable approval. |
| Preserve raw historical Experience records and archive rather than delete. | Retain the no-silent-deletion/history-preservation invariant. Any archival write or schema behavior remains subject to database approval. |
| Explicit Human Owner permission before persistent changes, code changes, database updates, or experiment execution. | Retain; it is consistent with the project approval boundaries. |
| 100% offline UI; localhost-only read-only bridge; code-based conceptual geometry in Phase 1; Phase 6 model limited to CC0/public-domain or locally created assets; UI becomes STALE after 60 seconds or tab resume, and disconnected history is labeled historical. | The archive asserts these as Owner-locked. Current UI drafts still list some bridge, model, renderer, and freshness choices as open. Record this as a documentary conflict for canonical decision-register reconciliation; it does not authorize implementation. |

This table records what the supplied archive says; it does not amend the Project Lock or settle conflicts with newer Owner decisions. The current [Decision Log](../decisions/DECISION_LOG.md) does not yet mirror all these entries. Reconcile approval evidence and status there before dependent implementation.

The archive contains legacy file/database references, fixed knowledge-status ladders, numeric priority/confidence schemes, queue thresholds, automatic rollback language, and blanket regression percentages. These are **not adopted**: they are not automatically compatible with the Lock, may refer to a different project, and require separate evidence and Owner decisions. No legacy code, database, JSON, UI, or model asset is copied or migrated.

The archive’s five-layer model is used only as a responsibility grouping: perception; attention/curiosity; learning/memory; reasoning/verification/self-correction; and a safety-gated Body interface. It does not replace the approved seven Phase 1 Core responsibilities or the six Phase 2 cognitive modules, and it does not authorize extra modules or files.

The existing [Professional 3D Brain Visual Blueprint](PROFESSIONAL_3D_BRAIN_VISUAL_BLUEPRINT_v1.md) is treated as a draft design input. Its useful boundary is retained: anatomy, conceptual module anchors, approved contracts, and actual event evidence must look distinct; static/disconnected modes must not imply activity; every live state needs traceable evidence; and an accessible 2D view remains available. Its model, labels, renderer, colors, performance budgets, and live contract remain subject to the decision-log reconciliation and Owner review.

## 3. Deliverable map and readiness

The requested `COMPLETE_*` deliverables are not duplicated when an existing review document already serves that purpose. The paths below are the canonical planning locations for this draft.

| Requested deliverable | Canonical document | Status |
|---|---|---|
| `COMPLETE_MASTER_DEVELOPMENT_PLAN.md` | This document | Drafted; approval required |
| `COMPLETE_MASTER_ARCHITECTURE.md` | [`FINAL_MASTER_ARCHITECTURE.md`](FINAL_MASTER_ARCHITECTURE.md) | Partially ready; decisions and implementation gaps remain |
| `COMPLETE_MODULE_INVENTORY.md` | [`COMPLETE_MODULE_INVENTORY.md`](COMPLETE_MODULE_INVENTORY.md) | Drafted; names and file split are proposals |
| `COMPLETE_MODULE_DEPENDENCY_MAP.md` | [`FINAL_MODULE_DEPENDENCIES.md`](FINAL_MODULE_DEPENDENCIES.md) | Partially ready; actual import graph not verified |
| `COMPLETE_DATA_FLOW_ARCHITECTURE.md` | [`FINAL_DATA_FLOW.md`](FINAL_DATA_FLOW.md) | Partially ready; target flow, not implemented end-to-end |
| `COMPLETE_EVENT_AND_COMMUNICATION_CONTRACTS.md` | [`FINAL_CONTRACTS_AND_EVENTS.md`](FINAL_CONTRACTS_AND_EVENTS.md) | Partially ready; event/stream mechanisms are proposals |
| `COMPLETE_DATABASE_ARCHITECTURE.md` | [`FINAL_DATABASE_EVOLUTION_PLAN.md`](FINAL_DATABASE_EVOLUTION_PLAN.md) and [`../database/DATABASE_DESIGN.md`](../database/DATABASE_DESIGN.md) | Partially ready; migration/write decisions open |
| `COMPLETE_SAFETY_AND_APPROVAL_ARCHITECTURE.md` | [`FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md`](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) | Partially ready; trusted approval service absent |
| `COMPLETE_3D_BRAIN_UI_ARCHITECTURE.md` | [`FINAL_3D_BRAIN_UI_ARCHITECTURE.md`](FINAL_3D_BRAIN_UI_ARCHITECTURE.md) plus [`PROFESSIONAL_3D_BRAIN_VISUAL_BLUEPRINT_v1.md`](PROFESSIONAL_3D_BRAIN_VISUAL_BLUEPRINT_v1.md) | Draft design inputs; model/bridge/renderer and decision-log reconciliation remain open |
| `COMPLETE_PHASE_0_BLUEPRINT.md` | [`COMPLETE_PHASE_0_BLUEPRINT.md`](COMPLETE_PHASE_0_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_1_BLUEPRINT.md` | [`COMPLETE_PHASE_1_BLUEPRINT.md`](COMPLETE_PHASE_1_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_2_BLUEPRINT.md` | [`PHASE_2_ARCHITECTURE_TECHNICAL_DESIGN_DRAFT.md`](PHASE_2_ARCHITECTURE_TECHNICAL_DESIGN_DRAFT.md) | Canonical Phase 2 design draft; `COMPLETE_PHASE_2_BLUEPRINT.md` currently contains a Phase 1 Core–UI integration trace and is not a Phase 2 blueprint |
| `COMPLETE_PHASE_3_BLUEPRINT.md` | [`COMPLETE_PHASE_3_BLUEPRINT.md`](COMPLETE_PHASE_3_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_4_BLUEPRINT.md` | [`COMPLETE_PHASE_4_BLUEPRINT.md`](COMPLETE_PHASE_4_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_5_BLUEPRINT.md` | [`COMPLETE_PHASE_5_BLUEPRINT.md`](COMPLETE_PHASE_5_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_6_BLUEPRINT.md` | [`COMPLETE_PHASE_6_BLUEPRINT.md`](COMPLETE_PHASE_6_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_PHASE_7_BLUEPRINT.md` | [`COMPLETE_PHASE_7_BLUEPRINT.md`](COMPLETE_PHASE_7_BLUEPRINT.md) | Drafted; human approval required |
| `COMPLETE_TESTING_AND_EVALUATION_FRAMEWORK.md` | [`FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md`](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md) and [`../testing/TESTING_PLAN.md`](../testing/TESTING_PLAN.md) | Partially ready; dataset and pass rules open |
| `COMPLETE_DEVELOPMENT_ROADMAP.md` | [`FINAL_DEVELOPMENT_ROADMAP.md`](FINAL_DEVELOPMENT_ROADMAP.md) and [`../roadmap/DEVELOPMENT_ROADMAP.md`](../roadmap/DEVELOPMENT_ROADMAP.md) | Partially ready; approval gates remain |
| `COMPLETE_RISK_AND_HUMAN_DECISION_REGISTER.md` | [`FINAL_RISK_REGISTER.md`](FINAL_RISK_REGISTER.md) and [`RESEARCH_RECONCILIATION.md`](RESEARCH_RECONCILIATION.md) | Partially ready; all open decisions remain open |

`READY` in this plan means sufficient as a reviewed planning artifact for the next human review, not approved for implementation. `PARTIALLY READY` means substantive design exists but a named gap, unverified claim, or human decision remains. `MISSING` means no adequate planning artifact was found. `BLOCKED` means dependent implementation/release work must not proceed. No capability is declared implemented by a blueprint.

## 4. Phase sequence

| Phase | Goal | Prerequisites / exit dependency |
|---|---|---|
| 0 — Developer preparation & master blueprint | Audit the sole Lock and project documents; record actual status/gaps; define responsibilities, contracts, data boundaries, safety, dependencies, phase exits, test plans, and Owner decisions. Documentation only. | Human Owner review/acceptance of the blueprint and separate approvals for implementation, tests, and operations. No code or project-data changes. |
| 1 — Brain foundation | Establish versioned contracts, Innate Core, decision-only Safety Governor, Perception, Attention, Coordinator, Memory boundary, and truthful in-process events. In parallel, prepare an approved static conceptual UI shell with a read-only seam; no fake activity or live bridge. | Phase 0 approval and scoped approvals. Reported Phase 1 test results are not integration acceptance; Memory persistence is disabled and the UI remains disconnected unless verified otherwise. |
| 2 — Intelligence foundation | Specify the Knowledge Gap Detector, Curiosity Engine, Reasoning Engine, Contradiction & Uncertainty Handler, Hypothesis Manager, Goal Candidate Generator, Coordinator, read-only snapshot interface, and context assembly. Outputs remain proposals. | **Design may proceed independently. Implementation is blocked until the documented F2 → P0 → P1 acceptance chain is complete, applicable blocking decisions are resolved, and the Owner separately authorizes an exact scope. Before integration, pass the Phase 1 compatibility check in §6; any required Phase 1 change needs separate Owner authorization.** |
| 3 — Experiment, evidence & verification | Define falsifiable experiment plans, source lineage, evidence capture, claim/context matching, opposing-evidence review, and guarded verification transitions. Keep planning separate from execution. | Phase 2 acceptance and approved safety, source-trust, isolation, approval, and atomic review contracts. No executor or real-world action without separate authorization. |
| 4 — Learning, self-correction & continual learning | Produce versioned learning/correction proposals from reviewed evidence; detect prediction/outcome mismatches; preserve prior versions and evaluate retention using an Owner-approved protocol. | Phase 3 verification, guarded transitions, backup/recovery design, and approved benchmark method. No automatic policy or safety-rule changes. |
| 5 — Consolidation, goals & body independence | Propose non-destructive memory organization, bounded learning goals, and Body capability/adapter contracts. Keep Core independent of UI and Body; goal proposals grant no execution authority. | Phase 4 evidence and versioning, approved resource/retention rules, and separate persistence, body, sensor, and action decisions. |
| 6 — Full 3D UI & system integration | Integrate the Phase 1 UI foundation with validated read-only telemetry; review snapshot/stream handoff, identity, order, freshness, gaps, resynchronization, privacy, accessibility, and model provenance. Display anatomy, conceptual anchors, contracts, and event evidence distinctly. | First reconcile the archive's asserted 100% offline, `127.0.0.1`-only read-only bridge, and CC0/public-domain/original Phase 6 model-source rules with the current UI drafts. Then require an approved event contract, producer trust, and separate code/dependency/browser/server/test approvals. No UI command may bypass Safety or write Memory. |
| 7 — System validation, safety & release readiness | Independently validate contracts, integrations, safety boundaries, memory integrity/recovery, learning/retention, offline behavior, UI evidence, and performance; record residual risks and acceptance evidence. | All prior applicable phase gates, approved test/benchmark scope, complete evidence, independent Tester report, and separate Human Owner release decision. Any mandatory failure or missing evidence blocks release. |

The Brain Core and 3D UI Foundation proceed as separate, parallel Phase 1 workstreams. The UI can render its static conceptual shell independently of Core; live activity is shown only from actual read-only telemetry. Phase 6 completes full integration and advanced visualization. This does not authorize fabricated activity or bypass the relevant Human Owner approvals. Each phase blueprint defines its own module boundaries, data, flow, safety, failure behavior, tests, acceptance evidence, downstream dependencies, and approval gate.

## 5. Cross-cutting module flow

1. Human or separately approved body input enters a consent/provenance-aware intake boundary.
2. Perception preserves source content/reference and reports normalization, quality, and uncertainty.
3. Attention ranks bounded processing priority; it does not decide truth or override safety.
4. Memory stores experiences and candidate knowledge with source, context, evidence, and version history under the approved write policy.
5. Curiosity and reasoning exchange bounded question/hypothesis proposals through coordinator-owned contracts, not mutually dependent implementation imports.
6. Experiment planning is distinct from execution. Safety and applicable human approval precede any executor.
7. Actual outcomes become evidence; verification assesses supporting and opposing evidence, source lineage, claim/context, and current revision.
8. Learning, correction, consolidation, and goal systems propose versioned changes; authorized persistence is guarded and audited.
9. A separate read-only telemetry bridge exposes actual state to the UI. Human input/approval uses a distinct validated command path.

The loop must be bounded by explicit iteration, time, resource, and retry limits approved before implementation. Missing values or failed dependencies produce explicit errors, `UNKNOWN`, `BLOCKED`, `STALE`, or `UNAVAILABLE`, not fabricated defaults.

### Phase 2 locked cycle and memory rules

- Every Curiosity Cycle obtains a new Memory Snapshot created specifically for that cycle. A snapshot from another cycle is never reused.
- The Memory Provider establishes authoritative consistency through a storage-supported consistent read and supplies a trustworthy revision token. The Brain Coordinator binds the response to the cycle, validates it, rejects invalid or unverifiable evidence, and gates dependent processing.
- A Memory Revision change during snapshot creation makes the snapshot invalid; discard it and obtain a fresh snapshot before dependent processing. If the replacement cannot be verified, stop with an explicit failure, unavailable, or blocked result.
- A complete, internally consistent snapshot pinned to a specific revision is not retroactively invalidated by a later revision advance.
- Curiosity selection may use metadata-only shortlisting, but may read/evaluate the full content of no more than 20 existing Memory Records per cycle. When more qualify, use this Owner-approved design-only priority order: relevance to the current request, evidence quality/completeness, diversity of useful information, then recency (newer first), with stable Record ID as the final tie-break. No numeric weights are used. Do not claim the globally best 20 unless the Provider can prove it. Permitted metadata fields/query bounds, operational definitions of evidence quality/diversity, and Record ID sort direction remain open; no database, schema, or implementation is approved. The separate maximum of 20 new Observations per cycle is unchanged.
- Curiosity is reactive or self-initiated within the same engine. Self-initiated cycles run only when explicitly invoked with a valid cycle snapshot; there is no continuous background curiosity.
- Curiosity emits at most 5 questions per cycle. Within-cycle lexical deduplication uses Unicode NFKC normalization, case folding, and whitespace collapse. No semantic or cross-cycle deduplication is claimed without an approved history mechanism.
- Context Assembly is limited to 10,000 characters, including original content, normalized content, and uncertainty annotations. The 500 ms value is a Context Assembly **performance target only**, not a hard cutoff or whole-cycle deadline. Exceeding it must not automatically stop Context Assembly or wider Brain work; record the actual duration and target miss.
- At most 5 knowledge gaps may be emitted. Reasoning proposals and hypotheses share a combined maximum of 5. No numeric weights, implicit retries, or additional resource ceilings are inferred.

Snapshot completeness means completeness within the explicitly declared request/selection scope at the pinned revision, not the entire Memory store. The Owner-approved design uses one monotonic Memory Revision advanced atomically with every committed Memory mutation; the Provider reads the declared scope in one SQLite read transaction and requires the starting, pinned, and final fresh-read revisions to match. The final revision read is the completion boundary; a later advance does not retroactively invalidate the Snapshot. Every page must use the same pinned revision and have continuous coverage without truncation, gaps, or hidden retrieval errors; if an authoritative count exists for the same scope and revision, the returned count must match it. The Coordinator validates cycle identity and completeness evidence before dependent work; a `complete` flag or timestamp alone is insufficient, and unverifiable Snapshots are rejected. Selection is bounded by the separate Owner-approved rule above. Schema, write policy, journal/concurrency configuration, database operations, and implementation require separate approval.

These are design and acceptance constraints. The current Phase 2 source does not establish a working Memory Provider or creation-time revision proof; its observation count is combined and its Context Assembly currently has a hard 500 ms cutoff. Those behaviors do not match the Owner's clarified independent limits and target-only rule. No claim of implementation is made here.

## 6. Shared development and evidence gates

- **Architect Agent:** owns architecture, blueprints, module design, dependencies, and documenting unresolved decisions. It does not implement code or claim independent test results.
- **Developer Agent:** implements only a Human-Owner-approved blueprint and explicitly approved scope. It must not change the Project Lock or infer permission for files, data, tests, dependencies, servers, networks or devices.
- **Tester Agent:** independently tests/validates the approved implementation and reports failures and evidence. Testing scope and execution require applicable approval; Developer results do not replace independent validation.
- **Human Owner:** approves phase scope, unresolved policy decisions, implementation/test/operations gates, and final acceptance. No agent can self-approve or weaken the Project Lock.
- **Documentation gate:** Human Owner reviews the lock alignment, phase plans, dependencies, open-decision register, and draft status.
- **Implementation gate:** each phase needs separate, explicit scope approval. This plan itself is not that approval.
- **Phase 1 compatibility and acceptance gate:** Before Phase 2 integration, compare the approved Phase 1 contracts and existing behavior against the proposed integration, and record compatibility findings and affected risks. Phase 1 contracts and behavior remain protected. If a Phase 1 change is necessary, document its reason and impact and obtain separate explicit Human Owner approval before making that change. Report these as three separate outcomes with their own evidence: (1) applicable approved Phase 1 tests/regression tests pass, (2) integration verification passes, and (3) the Human Owner accepts the applicable Phase 1/integration scope. A test pass is not integration verification or Owner acceptance; integration verification is not Owner acceptance.
- **Database gate:** routine writes, initialization, migration, restore, production data, WAL, and deletion each follow the applicable lock and separate approval; use isolated temporary data only under approved test scope.
- **Safety gate:** Safety failure, unknown risk, unknown body capability, untrusted or stale approval, or missing isolation prevents execution.
- **Test gate:** use only approved test scope; preserve prior tests, show exact evidence, and never describe skipped/unrun tests as passed.
- **Release gate:** Human Owner reviews actual test artifacts, residual risks, open decisions, and rollback/recovery evidence. A measured pass does not imply consciousness or general intelligence.

Shared invariants for every phase: no external AI API keys; no unapproved network/dependency; no real-world autonomous action; no unverified knowledge presented as verified; no silent history loss; no fake telemetry; Core usable without UI/Body; Gujarati-accessible explanations and owner workflows added progressively.

## 7. Human Decision Register

The lock designation is resolved and is not an open decision. The following architecture/policy entries remain `OPEN — HUMAN DECISION REQUIRED`; this plan recommends no silent defaults:

1. Define when bounded routine SQLite writes are permitted versus explicit approval for each persistent write.
2. Approve evidence quality, minimum support, source trust, independence/lineage, and claim-matching criteria.
3. Decide whether and when `body_id` schema migration is allowed; until then, preserve or reject non-null IDs at every persistence boundary.
4. Select authenticated approver identity/roles, receipt integrity, revocation, expiry, replay prevention, and trusted local approval mechanism.
5. Define sandbox isolation, resource/time limits, and which digital experiments require approval.
6. Approve benchmark datasets, task order, scoring direction, leakage controls, aggregate/per-task gate, and interpretation of the strict `>95%` retention target.
7. Define the operational meaning, range, missing-value handling, and calibration of `N/E/U/D` in the memory importance formula.
8. Decide event durability, sequence/replay retention, UI telemetry freshness policy, and telemetry transport. Do not reinterpret the locked Phase 2 snapshot revision rules as UI stream rules.
9. Decide SQLite journal/WAL and concurrency policy, backup/restore procedure, audit continuity, and production recovery conditions.
10. Approve Gujarati claim annotation domains/vocabulary, sensor consent model, local speech scope, and critical-alert repetition/suppression policy.
11. Reconcile the archive's dated Owner Decision Log, which records an offline/read-only UI boundary, local-only bridge, Phase 1 conceptual model, Phase 6 model-source restriction, and UI freshness rules, with current UI drafts that still mark parts of these decisions open. Record the controlling decision and evidence in the canonical register before implementation; this does not authorize implementation.
12. Define body capability and real-world action authorization policies; no physical action is in scope without explicit approval.

Decision status vocabulary must distinguish `OPEN`, `PROPOSED`, `OWNER-APPROVED / LOCKED`, and `BLOCKED`. Approval evidence and review history must be recorded; no Architect, Developer, or Tester may approve an Owner decision.

**Resolved design decisions — Owner-approved / LOCKED on 2026-12-06:** the SQLite Memory Snapshot revision-consistency and scoped-completeness evidence rules, and the metadata-only shortlisting principle and priority order for selecting at most 20 existing Memory Records per cycle, are approved as design rules only. Permitted metadata fields/query bounds, evidence-quality/diversity definitions, and Record ID sort direction remain open. This does not authorize database creation, writes, schema changes, a journal/WAL choice, or code implementation.

## 8. Consistency and status summary

- **READY FOR HUMAN REVIEW (drafted, not approved):** the Phase 0–7 blueprints, module inventory and this integrated plan. “Ready” means the requested planning sections are present for review; it does not mean approved, implementation-ready without decisions, or implemented.
- **PARTIALLY READY:** the existing master architecture, dependency map, data flow, event/communication contracts, database architecture, safety/approval architecture, 3D UI architecture, testing framework, development roadmap and risk/decision register. Their design is substantive, but human decisions, evidence, integration details or implementation verification remain.
- **MISSING:** the previously referenced `Baby_Brain_AI_Complete_Development_Master_Plan.md` was not found; this integrated plan is newly drafted and does not claim to replace that file's history. `PROJECT_LOCK.md` is intentionally absent by final Human Owner decision and is not a missing deliverable; the v4 file is the sole lock, with no alias or copy.
- **HUMAN DECISION REQUIRED:** every numbered item in Section 7's open-decision list remains open; no choice is implied by these drafts.
- **BLOCKED:** Phase 2 implementation pending the documented F2 → P0 → P1 acceptance chain (including applicable Safety, Memory, and Core operational prerequisites), applicable blocking-decision resolution, and separate explicit Owner authorization. Phase 2 design may proceed independently. All other implementation, migrations, tests, installations, server/network/device use and release remain subject to their own gates.
- Phase 0–7 planning documents: present in this draft set; `DRAFT / NOT APPROVED`.
- Existing architecture, data flow, event, database, safety, UI, testing, roadmap, and risk drafts: substantive but partial; see the deliverable map.
- The latest Phase 1 status report records 29/29 Python and 5/5 UI targeted tests as passing, but states that Phase 1 is not integration-verified or Owner-accepted, Memory persistence is disabled, and the Core/UI bridge is not connected. These are reported historical results, not independently re-tested here. The same document's older Increment 0.1 section describes earlier SQLite/storage work; do not treat that historical entry as proof that the current Memory Provider is available.
- The Phase 2 design document reports a limited foundation as partially implemented; this is not implementation of all six Phase 2 modules, a working Memory Provider, or satisfaction of the current implementation gate. The complete Curiosity Engine, general reasoning/hypothesis handling, experiment execution, verification engine, learning, self-correction, consolidation, autonomous goals, Body interface, UI, and live telemetry bridge remain unimplemented or not verified according to the existing status evidence.
- Human decisions: unresolved as listed above and in [`FINAL_RISK_REGISTER.md`](FINAL_RISK_REGISTER.md).
- Development/release: `BLOCKED` pending Human Owner review, decisions, and phase-specific implementation/test/operations approvals.

Cross-document design is coherent as a proposed target to the extent described in the existing drafts, but not fully approved and not verified against source code or live behavior. The Project Lock designation is resolved; all remaining policy decisions stay open and no conflicting document may override the v4 lock.
