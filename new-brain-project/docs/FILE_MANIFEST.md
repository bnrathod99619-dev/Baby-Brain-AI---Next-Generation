# File Manifest

## New Project Root

| Path | Responsibility |
|---|---|
| `README.md` | project state and documentation index |
| `docs/PROJECT_VISION_AND_SAFETY.md` | vision, hard safety constraints and approval boundaries |
| `docs/FILE_MANIFEST.md` | intended files and responsibilities |
| `architecture/MASTER_ARCHITECTURE.md` | module responsibilities and learning cycle |
| `architecture/EVENT_AND_INTERFACE_CONTRACT.md` | event envelope and module communication contract |
| `architecture/MODULE_DEPENDENCIES.md` | dependency graph and failure boundaries |
| `database/DATABASE_DESIGN.md` | SQLite logical design and transaction policy |
| `ui/3D_BRAIN_UI_DESIGN.md` | real-state 3D UI architecture |
| `roadmap/DEVELOPMENT_ROADMAP.md` | implementation sequence and exits |
| `testing/TESTING_PLAN.md` | test and evidence strategy |
| `decisions/DECISION_LOG.md` | future decision/date/approval history |
| `docs/IMPLEMENTATION_STATUS.md` | delivered modules, dependencies and pending work |
| `docs/RESEARCH_RECONCILIATION.md` | research-source coverage and policy conflicts |
| `docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md` | integrated Phase 0–7 plan, deliverable crosswalk and open decisions |
| `docs/COMPLETE_MODULE_INVENTORY.md` | module roles, boundaries, status and proposed data structures |
| `docs/COMPLETE_PHASE_0_BLUEPRINT.md` – `docs/COMPLETE_PHASE_7_BLUEPRINT.md` | phase-by-phase planning blueprints; proposals only |
| `docs/PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md` | clean-room Phase 1 module, database, UI and Developer handoff specification |
| `pyproject.toml` | package metadata; standard-library-only runtime |
| `src/baby_brain/__init__.py` | package identity |
| `src/baby_brain/contracts.py` | immutable shared data/event contracts |
| `src/baby_brain/innate_core.py` | non-learned autonomous action allowlist |
| `src/baby_brain/safety.py` | fail-closed decision gate; does not execute actions |
| `src/baby_brain/coordinator.py` | observation intake and explicit incomplete-stage reporting |
| `src/baby_brain/memory_store.py` | explicitly initialized SQLite schema, provenance, evidence, versions, backup and validation |
| `src/baby_brain/perception.py` | standalone text perception; not integrated with Coordinator |
| `src/baby_brain/attention.py` | standalone attention and exact-text novelty; not integrated with Coordinator |
| `tests/test_contracts.py` | contract validation and immutable payload tests |
| `tests/test_safety.py` | autonomous allowlist and deny/defer tests |
| `tests/test_coordinator.py` | observation flow and unimplemented-stage tests |
| `tests/test_memory_store.py` | schema integrity, provenance, evidence thresholds, audit immutability and backup |
| `tests/test_perception.py` | standalone text perception tests |
| `tests/test_attention.py` | standalone attention and novelty tests |

Perception અને attention માટે ઉપરના ચાર file pathsનું અસ્તિત્વ ચકાસેલું છે. તેમની standalone સ્થિતિ [Implementation Status](IMPLEMENTATION_STATUS.md)માં નોંધાયેલી છે; file existence પોતે test success અથવા Coordinator integrationનો પુરાવો નથી.

## Future Implementation Files

Implementation filenames should be added only after approval and only if responsibility cannot fit existing modules. Suggested future packages:

```text
src/
  core/
  memory/
  perception/
  attention/
  curiosity/
  reasoning/
  verification/
  learning/
  consolidation/
  planning/
  safety/
  body/
  events/
  telemetry/
tests/
migrations/
ui/
scripts/
```

આ future package names સૂચનો છે; તેમનું અસ્તિત્વ અથવા implementation મંજૂર/પૂર્ણ હોવાનું દર્શાવતા નથી. ખાસ કરીને સૂચિત `perception/` અને `attention/` packages ઉપર દર્શાવેલી હાલની standalone filesથી અલગ છે; Coordinator integration હજી બાકી છે.

હાલની standalone text perception અને attention સિવાય અન્ય sensor/perception adapters, curiosity, hypothesis/reasoning, experiments, full verification/learning, contradiction/error correction, consolidation, reflection, goals, body adapters અને 3D UI [Implementation Status](IMPLEMENTATION_STATUS.md) મુજબ `NOT IMPLEMENTED` છે. આ સૂચનો future implementation માટે મંજૂરી નથી.

Requested `COMPLETE_*` deliverables are cross-referenced to existing `FINAL_*` review drafts when their purpose is already covered. Do not create parallel copies solely to match a filename; see [Complete Master Development Plan](COMPLETE_MASTER_DEVELOPMENT_PLAN.md) for the deliverable map and status.
