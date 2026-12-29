STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Development Roadmap — Review Draft

પ્રત્યેક phase અલગ human approval પછી જ. Core અને UI સમાંતર; નીચેની proposed filesના નામ implementation વખતે duplication audit પછી નક્કી થશે.

આ દસ્તાવેજનો P0–P8 અને U0–U1 ક્રમ detailed implementation workstreams છે; તે વપરાશકર્તાએ માગેલા top-level Phase 0–7 સાથે એક-થી-એક સમાન નથી. Top-level goals અને complete phase exits માટે [`COMPLETE_MASTER_DEVELOPMENT_PLAN.md`](COMPLETE_MASTER_DEVELOPMENT_PLAN.md) તથા [`COMPLETE_PHASE_0_BLUEPRINT.md`](COMPLETE_PHASE_0_BLUEPRINT.md) થી [`COMPLETE_PHASE_7_BLUEPRINT.md`](COMPLETE_PHASE_7_BLUEPRINT.md) જુઓ. અહીંનું `Phase 0 — Architecture Approval: COMPLETE` અગાઉના roadmapનો નોંધાયેલ status છે; તે આ blueprint set અથવા કોઈ નવી implementation માટે હાલની Human Owner approval ગણાતું નથી.

## તમામ phases માટે સામાન્ય gate

Focused unit/integration/error/safety tests, પછી અગાઉના reported 51/51 baseline tests સહિત regression; આ વખતે tests ચલાવ્યા નથી; tests skip/delete/weaken નહીં. Temporary SQLite અને isolated fixtures માત્ર approved test scopeમાં. Failed/untested capabilityને success નહીં. Code, database migration, production use, server અને installation માટે અલગ લાગુ approvals. DB schema બદલાય તો backup, temporary-copy integrity/restore tests અને production માટે નવી મંજૂરી.

**Phase 2 design અને implementation અલગ છે:** Phase 2 design દસ્તાવેજીકરણ formal Phase 1 acceptanceથી સ્વતંત્ર રીતે આગળ વધી શકે છે. Phase 2 implementation માટે documented F2 → P0 → P1 acceptance chain પૂર્ણ હોવી, લાગુ પડતા implementation-blocking decisions ઉકેલાયેલા હોવા અને ચોક્કસ implementation scope માટે Human Ownerની અલગ સ્પષ્ટ મંજૂરી જરૂરી છે. Integration પહેલાં Phase 1 contracts/behavior સાથે compatibility તપાસવી; Phase 1માં કોઈ ફેરફાર માટે અલગ Owner નિર્ણય અને મંજૂરી જરૂરી છે. આ design gate પોતે code, tests અથવા implementationને મંજૂરી આપતો નથી.

## Foundational sequence [R04]

આ દરેક stage **proposed / not approved** છે. દરેક લાગુ stage પર focused evidence, અગાઉ reported 51/51 baseline સહિત regression અને Human Owner acceptance review; tests ચલાવવાની પણ અલગ મંજૂરી. Documentation-only stagesમાં code-test result ઘડવો નહીં. Temporary sandbox database અને production અલગ.

1. **D0 — Documentation approval:** corrected design અને unresolved decisionsનું Human Owner review; આ document પોતે approval નથી.
2. **D1 — Safety policy/approval boundary review:** immutable safety, write authority, threat model, body provenance તથા trust boundariesનું human review. Unresolved policy પર dependent work blocked.
3. **F0 — Foundational guard design:** all-path promotion fail-closed, atomic contradiction/revision, non-null `body_id` guard અને approval boundary design; no code/database change.
4. **F1 — Guard implementation:** F0 reviewed design પછી **અલગ explicit implementation approval** અને approved scopeમાં જ foundational guard બનાવવાની future stage; guard P0ના કામ તરીકે નહીં, P0 પહેલાં બનાવવાનો છે. F2નું મંજૂર verification P0ની prerequisite છે. Schema/migration અથવા production activation માટે અલગ approval.
5. **F2 — Sandbox verification:** અલગ approved isolated sandboxમાં F1 guards, race/failure, all-path body rejection અને approval boundaryના applicable focused/regression tests; results તથા Human Owner acceptance પછી જ આગળ.
6. **P0 — Integration:** F2 પછી Perception, Attention અને Memory/Coordinator integration; phase માટે અલગ approval. Atomic evidence/review guardનું validation F2માં prerequisite, additional provenance functionality P1માં.
7. **P2–P5 — Learning:** P0/P1 અને દરેક phaseની dependencies/approval પછી Curiosity, Reasoning, Experiment અને Learning.
8. **U0 — Parallel UI:** શરૂઆતથી D0 સાથે UI documentation/design સમાંતર; isolated static shell implementation માત્ર D1/F0 safety boundary review અને અલગ asset/tool/code approval પછી. Mock/static visualsને actual activity ન બતાવવી; live U1 માટે F2, actual event contract અને અલગ bridge/server approval.
9. દરેક stage પછી સંબંધિત regression/acceptance review; failure, unapproved gate અથવા missing evidence પર dependent stage blocked.

કોઈ existing promotion path પર interim gate implemented હોવાનો દાવો નથી. Ownerએ 2026-12-07ના current scope માટે Option C પસંદ કર્યો: Memory Persistence disabled; future persistent-write policy અલગ નિર્ણય છે. Non-null `body_id` all-path guard અને authenticated approval boundary હાલ implemented હોવાનો દાવો નથી. No stage is automatically approved.

### Phase 2 પહેલાં gate readiness — 2026-12-07

Ownerએ implementation gate પહેલાં અપવાદને બદલે **પહેલાં prerequisites પર કામ** પસંદ કર્યું. નીચે દસ્તાવેજી readiness છે, stage completion કે test result નહીં.

| પગલું | શું જરૂરી છે | હાલની સ્થિતિ અને આગળનું કામ |
|---|---|---|
| D0 / D1 | Lock-aligned documentation અને Safety/approval boundaryનું Owner review. | Phase 0 checklistમાં આગળની દસ્તાવેજી સમીક્ષા માટે સ્વીકૃતિ નોંધાયેલી છે, આખા design અથવા implementationની નહીં. [Phase 0 checklist](COMPLETE_PHASE_0_BLUEPRINT.md), [Safety architecture](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) અને ખુલ્લા નિર્ણયો Owner સાથે review કરવા. |
| F0 — guard design | Promotionના બધા entry points fail closed; claim revision, વિરોધી પુરાવો અને history protection; persistence boundary પર `body_id` loss અટકાવવું; approval trust boundary નિર્ધારિત કરવી. | [Correction blueprint H03–H05](ARCHITECTURE_CORRECTION_BLUEPRINT.md)માં પ્રસ્તાવ છે, મંજૂર સંપૂર્ણ design કે implemented guardનો પુરાવો નથી. Store/adapter સહિત paths અને exact scope સમીક્ષા કરવી; source trust, evidence criteria અને approval identityના ખુલ્લા નિર્ણયો નોંધવા. |
| F1 — guard implementation | Reviewed F0 design અને ચોક્કસ implementation માટે અલગ Owner મંજૂરી. | પૂર્ણ હોવાનો પુરાવો અહીં નથી. Existing/new promotion અને write paths સુરક્ષિત છે એવું અનુમાન નહીં કરવું. |
| F2 — sandbox verification | F1 પછી અલગ મંજૂર isolated sandboxમાં applicable failure/race/guard અને regression tests; પરિણામોની Owner સ્વીકૃતિ. | પૂર્ણ કે accepted હોવાનો પુરાવો અહીં નથી. Test execution અને કોઈ temporary database operation માટે અલગ લાગુ મંજૂરી જરૂરી; current Option Cથી persistence ચાલુ થતી નથી. [Proposed acceptance cases](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md). |
| P0 → P1 — integration / provenance | F2 acceptance પછી સંબંધિત scopeની મંજૂરી, integration અને evidence/provenance checks તથા દરેક stageની acceptance. | પૂર્ણ હોવાનો પુરાવો અહીં નથી. આ roadmapના P0/P1 workstreams છે, top-level Phase 0/1ના સમાનાર્થી નથી. |
| Phase 2 implementation | F2 → P0 → P1 acceptance, લાગુ blockersનું નિરાકરણ, Phase 1 compatibility check અને ચોક્કસ code/test scopeની અલગ મંજૂરી. | હજી blocked. 500 ms target અને સ્વતંત્ર 20 + 20 limitsના source mismatch સુધારવા માટે પણ આ gate અથવા Ownerનો સ્પષ્ટ અપવાદ જરૂરી છે; mismatchનો દસ્તાવેજી ઉલ્લેખ pass કે fix નથી. |

મૂળ હેતુ જાળવવાનો અર્થ: અનુભવ અને પુરાવાથી શીખવાની લાંબા ગાળાની દિશા રાખવી, પણ observationને verified knowledge ન ગણવું, જૂનો ઇતિહાસ ન ભૂંસવો અને safety/approvalને bypass ન કરવું. આ નોંધ code, tests, database, network, sensor અથવા UI operationsને મંજૂરી આપતી નથી.

| Phase / objective | Modules, dependencies અને proposed files | DB અને focused tests | Completion / ખાસ safety gate |
|---|---|---|---|
| P0: observation integration [H01, H04] | perception, attention, coordinator, contracts, memory; F2 પછી; existing files | schema નહીં; approved temp DB, duplicate, rollback, guard regression, unknown text | commit પછી accepted; F1 guard જળવાયો; phase approval |
| U0: UI shell સમાંતર [M03, M05] | design D0 સાથે; shell D1/F0 review તથા separate approval પછી | DB નહીં; rotation/zoom/Gujarati/accessibility | static effects activityથી અલગ; asset/tool/phase approval |
| P1: evidence/provenance [H03, M01, M07, M08] | memory, contracts, verification guards; F2 અને P0 જ્યાં integration જરૂરી | schema design initially; stale evidence, claim mismatch, concurrency, backup/restore | atomic recheck, history and lineage; migration અને production approval અલગ |
| U1: real telemetry [H05, H06, R02] | Core events, proposed bridge અને UI client; U0, F2, P0, approved stream/snapshot and trust contracts | approved read-only inspection; handoff race/gap/replay/auth tests | actual event/checkpoint only; server/dependency approval અલગ |
| P2: curiosity | proposed `curiosity.py`; P0/P1 | gap/question records જ્યાં schema મંજૂર; duplicate tests | questions traceable; execution નહીં |
| P3: reasoning/hypothesis [H01, M02] | proposed `reasoning.py`; P2, approved bounded claim vocabulary | claims/proposals; conflict, unknown, alternatives tests | premises/reasons traceable; mentor identity proof નહીં; promotion નહીં |
| P4: experiments [H02, H05] | proposed `experiments.py`; P3, safety/isolation, approval/executor contracts | test-only plans/results; timeout/deny/replay/isolation tests | plan/result અલગ; gate પહેલાં execution નહીં; real action માટે explicit approval |
| P5: verification/learning | proposed `verification.py`, `learning.py`; P1/P3/P4 | atomic evidence links; single-source/stale/contradiction tests | unsupported promotion blocked in approved test set |
| P6: correction/consolidation [H07, M06, M08] | proposed `consolidation.py`, learning/history; P5, approved benchmark/formula decisions | backup/version tests; replay and retention | history retained; Lock target >95% measured, not presumed |
| P7: goals/planning [M04] | proposed `goals.py`; P2–P6 | goal history; unsafe/duplicate/progress tests | hierarchy/required fields complete; goal proposal grants no permission |
| P8: Body/long-run | proposed `body.py`, approved adapter; P7 | body provenance after migration approval; capability/transfer tests | no-body Core works; physical action separately approved |

UI model/tool dependencies may be unavailable; installation or live browser/server validation without permission remains blocked. Pretrained model is not the main Brain; external AI API keys are not required.

## Unresolved gates

Future routine database-write policy; verified minimum evidence; evidence independence/source trust; `body_id` migration; retention dataset/scoring; future external models/tools; UI bridge/server/dependencies/WAL; N/E/U/D calibration: દરેક **OPEN HUMAN DECISION — NOT APPROVED**. Current-scope Memory Persistence disabled છે. Human Ownerનો નિર્ણય અને દરેક affected phase, code, test, database operation, dependency, server, network/device તથા production action માટે લાગુ અલગ approval જરૂરી. Related issue-specific acceptance [testing framework](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md)માં; [risk register](FINAL_RISK_REGISTER.md)માં unresolved status.
