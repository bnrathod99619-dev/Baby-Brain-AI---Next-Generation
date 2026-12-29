# Baby Brain AI — Next Generation

આ નવી રચના Experience Learning, Knowledge Verification અને Safety આધારિત Artificial Brain માટે તૈયાર કરવામાં આવી છે.

**Planning status:** All architecture and phase documents are `DRAFT / NOT APPROVED` and require Human Owner review. The documentation set is indexed in [`docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md`](docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md); the logical module inventory is in [`docs/COMPLETE_MODULE_INVENTORY.md`](docs/COMPLETE_MODULE_INVENTORY.md).

Phase 1 clean-room implementation planning is detailed in [`docs/PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md`](docs/PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md). It is a draft handoff only and does not authorize implementation.

## હાલની સ્થિતિ

- Foundation, immutable innate policy, fail-closed safety gate, typed observation coordinator અને explicit-path SQLite memory store અમલમાં છે.
- Learning/reasoning pipeline, sensor adapters, server અને UI હજી અમલમાં નથી.
- By final Human Owner decision, root-level `PROJECT_LOCK_Gujarati_Master_v4.md` is the sole and highest Project Lock. `PROJECT_LOCK.md` is intentionally absent; do not rename, copy, replace or create an alias. No old-project code, database, UI, or GLB asset is to be reused.
- Research ZIP માં એક HTML master document મળ્યો; તેમાં અલગ PDF અથવા module-document files નહોતાં.
- Runtime dependencies: કોઈ third-party package નહીં; Python standard library જ.

## હાલની Implementation

- `src/baby_brain/contracts.py`: immutable event, provenance, observation અને action contracts.
- `src/baby_brain/innate_core.py`: local low-risk autonomous allowlist.
- `src/baby_brain/safety.py`: policy decision; action execution નથી.
- `src/baby_brain/coordinator.py`: observation intake અને દરેક અધૂરા learning stageનું સ્પષ્ટ status.
- `src/baby_brain/memory_store.py`: schema, provenance, append-only audit, backup અને evidence-gated verified knowledge records.
- `tests/`: foundation, safety, coordinator અને SQLite માટેના `unittest` કેસ.

Tests ચલાવવા PowerShell માં:

```powershell
$env:PYTHONPATH = ".\src"
python -m unittest discover -s .\tests -v
```

## Mandatory Review Documents

1. `docs/PROJECT_VISION_AND_SAFETY.md`
2. `architecture/MASTER_ARCHITECTURE.md`
3. `architecture/MODULE_DEPENDENCIES.md`
4. `architecture/EVENT_AND_INTERFACE_CONTRACT.md`
5. `database/DATABASE_DESIGN.md`
6. `ui/3D_BRAIN_UI_DESIGN.md`
7. `roadmap/DEVELOPMENT_ROADMAP.md`
8. `testing/TESTING_PLAN.md`
9. `docs/FILE_MANIFEST.md`

## Approval Gate

Earlier project notes record approval to develop in the new workspace. That is not blanket approval for the current documentation-only task or for any specific phase, code change, test run, persistent database write/migration, dependency, server/network operation, UI change, sensor or device action. Each scope remains subject to the controlling lock and applicable explicit Human Owner approval.

ચાલુ અંતર, safety conflict અને implementation status માટે `docs/IMPLEMENTATION_STATUS.md`, `docs/RESEARCH_RECONCILIATION.md` અને `docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md` જુઓ.
