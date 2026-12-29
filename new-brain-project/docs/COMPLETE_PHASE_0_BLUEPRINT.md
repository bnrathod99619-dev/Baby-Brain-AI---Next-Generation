STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Phase 0 — Developer Preparation & Master Blueprint

## Objective and status

Establish one lock-aligned, reviewable architecture and development control set before implementation. This phase is documentation and decision preparation only. The blueprint is drafted; Phase 0 is not approved/closed because Human Owner decisions and acceptance remain.

## Modules and responsibilities

| Planning module | Responsibility |
|---|---|
| Authority / lock review | Apply the Human Owner's final ruling: `PROJECT_LOCK_Gujarati_Master_v4.md` is the sole and highest lock; do not rename, copy or create a `PROJECT_LOCK.md` alias. |
| Document inventory and status | Identify existing, partial, missing, conflicting, stale, and implementation-status documents; cross-reference rather than duplicate. |
| Architecture and module inventory | Define Core, Memory, Safety, Body, Events/Telemetry, and UI boundaries and avoid duplicate responsibilities. |
| Dependency / data-flow review | Establish interface ownership, direction, bounded feedback loops, data lifecycle and failure paths. |
| Safety / approval review | Record policy boundaries and every operation needing separate approval. |
| Human Decision Register | Record options, impact, dependencies, owner, status and approval evidence; never infer approval. |
| Phase blueprint set | Define Phase 0–7 inputs, work, tests, exits and downstream dependencies. |
| 3D observability foundation plan | Define real event contract and UI/Core separation early; no full UI build in this phase. |
| Agent responsibility boundary | Keep Architect (design), Developer (approved implementation), Tester (independent validation) and Human Owner (approval) responsibilities distinct. |

## Files, data structures and communication

- Planning files: `docs/COMPLETE_MASTER_DEVELOPMENT_PLAN.md`, `docs/COMPLETE_MODULE_INVENTORY.md`, and `docs/COMPLETE_PHASE_0_BLUEPRINT.md` through `docs/COMPLETE_PHASE_7_BLUEPRINT.md`.
- Existing architecture, data flow, contracts, database, safety, UI, testing, roadmap and risk review drafts are canonical by cross-reference in the master plan; do not make duplicate `COMPLETE_*` copies.
- Decision record (proposed fields): `decision_id`, topic, conflict/options, lock reference, impact, dependency, owner, status (`OPEN`, `DECIDED`, `BLOCKED`), date, rationale, approval reference, and review history.
- Document status record: path, purpose, status (`READY`, `PARTIALLY READY`, `MISSING`, `HUMAN DECISION REQUIRED`, `BLOCKED`), evidence basis, open gap, owner and linked phase.
- No application database table or schema change is part of Phase 0. No module runtime messages are emitted.

## Inputs, processing, outputs and dependencies

Inputs: sole controlling v4 lock; existing planning and implementation-status documents; user-stated scope and additional architecture rules.

Process: inventory → authority check → requirements extraction → module/file/data/event maps → conflict and gap review → phase plans → consistency check → Human Owner review.

Outputs: linked draft document set, module inventory, phase plans, risk/decision register crosswalk and a traceable unresolved-issue list. No proposed capability is labelled implemented.

Dependencies: lock alignment precedes all phase acceptance; open decisions block only the dependent design/implementation, not honest documentation of the remaining plan. Phase 1 requires Human Owner acceptance and separate implementation/test/database scope approvals.

## Safety, errors and recovery

- Read and edit planning documents only; do not modify the lock, Python, JSON, databases, UI, server, dependencies or model assets.
- If a supporting document conflicts with the v4 lock, follow the lock, record the conflicting document and proposed correction, and obtain Human Owner review where a new policy decision is needed. Never let an older file become co-equal authority.
- Do not create, rename, replace, copy or alias the lock as `PROJECT_LOCK.md`.
- If a document is absent, mark it `MISSING`; do not claim that a referenced but unavailable file was reviewed.
- Preserve existing files/history; do not delete, overwrite unrelated files or rename the controlling lock.
- Report incomplete review, unknown implementation status and unresolved dependencies explicitly.

## Verification, acceptance and proof

Required checks: all requested deliverables map to exactly one canonical document; Phase 0–7 each have a blueprint; each phase identifies modules, Python-file role, data/table groups, communication, flow, safety, recovery, tests, acceptance, proof, downstream dependencies and approval gates; every unresolved conflict is linked to a decision; Architect/Developer/Tester responsibilities remain distinct; no code-operation authorization is inferred.

Phase 0 evidence: completed document crosswalk, explicit v4 sole-lock reference, consistent status headers, agent responsibility boundaries, open-decision register, and Human Owner's written acceptance of the plan. This blueprint alone is not proof of acceptance or implementation.

Downstream: Phase 1 depends on Phase 0 review and separate, explicit approvals for its implementation and any test/database operation. Human approval of documentation does not itself approve implementation.

## Human Owner Review Checklist — સરળ ગુજરાતી

આ યાદી વાંચીને દરેક મુદ્દા સામે નિશાની કરો. કોઈ મુદ્દો સમજાતો ન હોય તો તેને મંજૂર ગણશો નહીં; “સ્પષ્ટતા જોઈએ” લખો.

### A. પ્રોજેક્ટનો હેતુ અને હાલની સ્થિતિ

- [ yes] હું સમજું છું કે Baby Brain AIનો હેતુ અનુભવમાંથી શીખવાની, પ્રશ્નો સૂચવવાની, પુરાવા તપાસવાની અને જૂના જ્ઞાનને સાચવવાની સંશોધન-આધારિત સિસ્ટમ બનાવવાનો છે.
- [yes ] હું સમજું છું કે હાલની યોજના કાર્યરત સંપૂર્ણ Brain નથી અને માનવ જેવી બુદ્ધિનો પુરાવો નથી.
- [yes ] હું સમજું છું કે Phase 0થી 7ની યોજના હજી `DRAFT / NOT APPROVED` છે.
- [yes ] હું સમજું છું કે હાલના Phase 1 ટેસ્ટના અહેવાલો હોવા છતાં સમગ્ર Core–UI જોડાણ સ્વીકારાયેલું નથી; Memory persistence બંધ છે અને live UI bridge જોડાયેલો નથી.

### B. મુખ્ય સુરક્ષા અને મંજૂરી

- [yes ] `PROJECT_LOCK_Gujarati_Master_v4.md` જ એકમાત્ર અને સર્વોચ્ચ Project Lock રહેશે.
- [ yes] જૂના પ્રોજેક્ટનો code, database, JSON, UI અથવા model નકલ કરીને કે migration કરીને વાપરવાનો નથી.
- [yes ] આ Phase 0 દસ્તાવેજી મંજૂરીથી code, tests, database, package, server, network, device અથવા UI અમલીકરણની મંજૂરી મળતી નથી.
- [yes ] અમલીકરણ, test ચલાવવું, Memoryમાં લખવું અને model/asset ઉમેરવું—દરેક માટે જરૂરી અલગ સ્પષ્ટ મંજૂરી લેવામાં આવશે.

### C. Phase 2ના બંધાયેલ નિયમો

- [ yes] દરેક Curiosity Cycle માટે એ જ cycle માટે નવો Memory Snapshot જોઈએ; બીજાં cycleનો Snapshot ફરી વાપરવાનો નથી.
- [yes ] Snapshot બનતી વખતે Memory Revision બદલાય તો Snapshot અમાન્ય ગણવો, કાઢી નાખવો અને માન્ય નવો Snapshot મળે ત્યાં સુધી આગળનું processing રોકવું.
- [yes ] Snapshot સફળતાપૂર્વક એક revision પર સંપૂર્ણ અને consistent બન્યા પછી Memoryમાં થતો પાછળનો ફેરફાર તેને આપમેળે અમાન્ય બનાવતો નથી.
- [yes ] Memory Provider revision consistencyનો પુરાવો આપે; Brain Coordinator cycle ઓળખ, Snapshot ચકાસણી અને આગળનું processing અટકાવવાની જવાબદારી રાખે.
- [yes ] દર cycleમાં વધુમાં વધુ 20 નવા Observations અને અલગથી 20 હાલના Memory Records તપાસી શકાય; આ બંને મર્યાદા ભેગી કરીને 20 ગણવાની નથી.
- [yes ] Curiosity અને Reasoningના પરિણામો દરખાસ્ત રહેશે; દરખાસ્ત પોતાની રીતે Memoryમાં લખી શકશે નહીં કે કોઈ કામ ચલાવવાની મંજૂરી આપી શકશે નહીં.

### D. 500 ms સમય-લક્ષ્ય

- [x] Ownerનો હાલનો નિર્ણય: 500 ms ફક્ત Context Assembly માટેનું performance target છે—આખા Curiosity Cycle અથવા Brainના વિચારવાની પ્રક્રિયાની સમયમર્યાદા નથી.
- [x] 500 ms વટે એટલે Context Assembly કે Brainનું કામ આપમેળે બંધ ન કરવું. વાસ્તવિક elapsed time અને target વટાવ્યાની નોંધ રાખવી.
- [x] આ target એકલું cycleને `BLOCKED`/`FAILED` કરવાનું કારણ નથી. અન્ય અલગથી મંજૂર safety અને hard resource limits લાગુ રહેશે.

આ નિર્ણય checklistમાં અગાઉ કરેલી કોઈ વિરોધાભાસી નિશાની કરતાં નવો અને સ્પષ્ટ Owner નિર્ણય છે.

### E. 3D UI અંગે ZIPના નિર્ણયોની પુષ્ટિ

ZIPની અંદરના Owner Decision Logમાં નીચેના નિયમો મંજૂર હોવાનું લખ્યું છે, જ્યારે હાલના UI દસ્તાવેજોમાં કેટલાક મુદ્દા હજી ખુલ્લા છે. દરેક પંક્તિમાં એક વિકલ્પ પસંદ કરો:

| મુદ્દો | ZIPમાં નોંધાયેલ નિર્ણય | પુષ્ટિ | ખુલ્લું રાખો | સુધારો / મારી સૂચના |
|---|---|---|---|---|
| UI અને bridge | UI 100% offline; bridge માત્ર `127.0.0.1` પર અને read-only. | [yes ] | [ yes] | __________________ |
| 3D model | Phase 1માં code-based conceptual model; Phase 6માં CC0/Public Domain અથવા પોતે બનાવેલો model. | [ ] | [ ] | __________________ |
| UI freshness | 60 સેકન્ડ સુધી નવો પુરાવો ન મળે અથવા tab ફરી શરૂ થાય તો `STALE`; જોડાણ ન હોય તો જૂનો data `HISTORICAL`. | [ ] | [ ] | __________________ |

નોંધ: આ નિર્ણયો પુષ્ટિ કરવાથી પણ server, code, model, package, browser અથવા UI શરૂ/બદલવાની મંજૂરી મળતી નથી. એ માટે અલગ મંજૂરી જરૂરી છે.

### F. Phase 2 અમલીકરણનો દરવાજો

- [ ] હું સમજું છું કે Phase 2નું **design** આગળ વધી શકે છે, પણ Phase 2નું **implementation** હજી અટકેલું છે.
- [ yes] Phase 2 implementation પહેલાં F2 → P0 → P1ની સ્વીકાર પ્રક્રિયા પૂરી થવી, લાગુ પડતા blocker નિર્ણયો ઉકેલાવા અને મારી અલગ સ્પષ્ટ implementation મંજૂરી મળવી જરૂરી છે.

### G. Phase 0 અંગે મારો નિર્ણય

એક વિકલ્પ પસંદ કરો:

- [yes ] **દસ્તાવેજી યોજના માટે મંજૂર:** Phase 0 Master Planને આગળની દસ્તાવેજી સમીક્ષા માટે સ્વીકારું છું. આથી code અથવા અમલીકરણની મંજૂરી મળતી નથી.
- [ ] **સુધારો જોઈએ:** નીચેના મુદ્દા સુધાર્યા પછી ફરી બતાવો.
- [ ] **હજી મંજૂર નથી:** હાલ કોઈ આગળનું અમલીકરણ શરૂ ન કરવું.

સુધારા / પ્રશ્નો: ______________________________________________________

Ownerની સહી/નામ: _bhsvesh rathod_________________________  તારીખ: _____06-12-2026_____________

**મહત્વપૂર્ણ:** આ checklist ભરવાથી કે Phase 0 દસ્તાવેજ મંજૂર કરવાથી Phase 1/2 code, test, database, package, server, UI, model અથવા releaseની મંજૂરી મળતી નથી. દરેક માટે અલગ સ્પષ્ટ મંજૂરી જરૂરી છે.
