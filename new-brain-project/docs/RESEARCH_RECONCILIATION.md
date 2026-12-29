# Research Reconciliation

**Status: consistency audit, 2026-12-03; decisions and final architecture remain NOT APPROVED.** Project Lock v4 is highest authority.

## Sources inspected

- `PROJECT_LOCK_Gujarati_Master_v4.md`.
- `CHILD_BRAIN_AI_Project_Docs.zip`: `README.txt`, `MASTER_PROJECT_DOCUMENT.md`, `RESEARCH_NOTES.md`, `PROGRESS_REPORT.md`, `MEMORY_SYSTEM_DESIGN.md`, `BRAIN_ARCHITECTURE.md` and `NEXT_STEPS.md`. These were read as project reference documents, not copied into the project.
- `BABY BRAIN AI — FOUNDATIONAL RESEARCH & MASTER ARCHITECTURE.zip`: one HTML research document, no separate PDF in that archive. Its proposals require experimental validation.
- The new project's relevant architecture, database, event, roadmap, status, UI and testing documents.

The CHILD reference pack describes an initial planning stage and an earlier proposed first milestone. Its historical progress statements are not current implementation evidence. Its instruction to copy a documentation folder or inspect an older `PROJECT_MEMORY.md` is not authorization to reuse old project files.

## Superseded reconciliation statements

The previous version of this document said that no knowledge promotion existed and that Coordinator ingestion did not include memory persistence, perception or attention. Those statements describe an earlier increment and are **outdated**, not silently discarded: current Coordinator persists observations; guarded knowledge creation exists at the storage layer; text perception and exact-text attention exist as standalone modules. None of those facts establishes a complete verification engine or integrated learning cycle.

## Conflicts, context and decisions

| Topic | Reference or supporting source | Lock / current treatment |
|---|---|---|
| Importance formula | CHILD pack proposes N=novelty, E=emotion/feedback, U=utility, D=decay/repetition/unuse, with inputs 0–10. | The same formula is retained as research reference; operational meanings, measurement and ranges require definition and testing before implementation. Existing 1–3 processing priority is not this formula. |
| Controlled forgetting | CHILD pack suggests reducing importance/status and reserves permanent deletion for review. | No silent deletion, overwriting or score-only loss of trusted knowledge. Backup and safety checks precede consolidation/forgetting; deletion needs separate approval. |
| First milestone | CHILD pack proposes input, importance score, SQLite persistence and restart inspection. | Historical proposal only; persistence exists in current Coordinator, while importance formula and UI are not implemented. Follow approved incremental roadmap and write gates. |
| Persistent writes | Lock Part 10 requires approval; its later section describes bounded routine learning. | Unresolved scope: explicit approval for persistent writes until the human decides a compatible policy. Temporary test databases remain separate. |
| Physical experiments | Research proposes controlled experiments. | Physical or real-world action requires explicit human approval; no executor is implemented. |
| Pretrained model / APIs | CHILD pack says no pretrained model as main Brain and no paid API initially. | Preserve that reference decision; Lock requires offline-first Core without external AI API keys. No network use is automatically authorized. |
| GitHub | CHILD pack names GitHub as version control. | Does not authorize an external connection, upload or sharing; separate permission is required. |
| UI timing | Older roadmap places UI in a late phase. | User requires parallel development; actual events only, with Core/UI separation. |
| Retention | Earlier supporting testing plan said `>=95%`; that threshold is **SUPERSEDED**, not silently removed. | Lock says **>95%**; the older plan now records the correction. Benchmark dataset, score transformation and final pass rule remain **OPEN — HUMAN DECISION REQUIRED**; no benchmark result is claimed. |

## Current implementation and remaining risks

Coordinator ingestion persists observations before reporting acceptance; its direct path does not currently preserve `body_id`. Text perception and exact-text attention/novelty are implemented standalone, not integrated into Coordinator. SQLite supports guarded knowledge creation, but the verification/learning engines are not implemented: declared independence labels are not authenticated, later contradictory evidence may leave an older verification usable, and claim matching needs a stronger guard.

Safety Governor is decision-only; human approval and real-world execution are not implemented. No UI, GLB or full learning loop has been implemented. The previous regression run reported 51/51 passing tests; it was not rerun for this documentation audit.

The ten `FINAL_*.md` documents in this folder are **DRAFT / NOT APPROVED** and authorize no implementation, migration, database operation, server execution or installation.

## Re-audit reconciliation [R01–R05]

The corrected drafts propose atomic contradiction → `NEEDS_REVIEW`, checkpoint-to-stream handoff, direction-aware retention metrics, separately gated guard-before-integration stages, and reconciled/audited backup restore. These are documentation proposals, not verified or implemented protections. Older event-envelope details are historical/incomplete; see [event contract](../architecture/EVENT_AND_INTERFACE_CONTRACT.md) and [final contracts](FINAL_CONTRACTS_AND_EVENTS.md). Production-write policy, benchmark method and recovery/replay mechanisms remain **OPEN — HUMAN DECISION REQUIRED**; approvals for implementation, tests and operations are separate.
