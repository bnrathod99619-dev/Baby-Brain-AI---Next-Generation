# STEP 3.5 અને Phase 1 Minimal Correction — અનુસંધાન રિપોર્ટ

**સ્થિતિ: DRAFT — NOT APPROVED.** આ માત્ર સંશોધન સમીક્ષા અને આયોજન છે. કોડ સુધારવાની કે ટેસ્ટ ચલાવવાની મંજૂરી નથી.

## 1. નવી ZIPમાં STEP 3.5 મળ્યું

Ownerએ આપેલી નવી ફાઇલ:

`C:\Users\bnrat\Downloads\BABY BRAIN AI — FOUNDATIONAL RESEARCH & MASTER ARCHITECTURE (1).zip`

તેની અંદરની `BABYBRAINAIFOUNDATIONALRESEARCHMASTERARCHITEC.html`માં **પ્રકરણ 12.1: STEP 3.5 — Learning Consolidation & Knowledge Protection Architecture** સંપૂર્ણ પ્રકરણ તરીકે છે. તેના આઠેય વિભાગ વાંચવામાં આવ્યા છે.

પહેલાનો [Research Reconciliation Report](BABY_BRAIN_RESEARCH_COMPLETE_RECONCILIATION_REPORT.md) **બીજી, `(1)` વગરની ZIP** પર આધારિત હતો. તેમાં STEP 3.5નું સંપૂર્ણ પ્રકરણ નહોતું. તે સમયે આપેલો અહેવાલ તે ZIP માટે સાચો હતો; નવી ZIPના પુરાવાથી હવે STEP 3.5નું મૂળ પ્રકરણ ઉપલબ્ધ છે. પહેલાના રિપોર્ટની શરૂઆતમાં આ સ્પષ્ટતા ઉમેરી છે.

નવી ZIPમાં કુલ 17 મુખ્ય પ્રકરણ અને 160 ઉપવિભાગનાં headings છે. આ કાર્યમાં STEP 3.5નું આખું પ્રકરણ, પ્રકરણ 16નો Decision Log અને STEP 3.1 §18 વાંચ્યાં છે; **નવી ZIPના બાકીના તમામ પ્રકરણો આ વખતે સંપૂર્ણ વાંચ્યા હોવાનો દાવો નથી.** ZIP, HTML કે અન્ય external linksમાં કોઈ ફેરફાર કે external access થયો નથી.

## 2. STEP 3.5નો સરળ સાર

| વિભાગ | Researchમાં શું લખ્યું છે? | Project માટે અર્થ |
|---|---|---|
| 12.1 §1 | શાંત સમયે અનુભવ ફરી જોવો, પેટર્ન શોધવો, વિરોધાભાસ તપાસવો અને જ્ઞાન ગોઠવવું. | ભવિષ્યનું **આયોજન**; હાલ કાર્યરત Memory Consolidation નથી. |
| §2 | નકામી raw signal વિગતો ઘટાડવી, પરંતુ જ્ઞાનના મૂળ સ્ત્રોત, સમય, સંદર્ભ અને verification signature જાળવવાં. | કઈ વિગત noise છે અને કઈ raw experience છે તે મંજૂર policy વગર નક્કી કરવું નહીં. |
| §3 | જૂનું સ્થિર જ્ઞાન સુરક્ષિત રાખવું; નવા વિરોધાભાસથી જૂનો નિયમ સીધો ન ભૂંસવો. | વિરોધાભાસ, અપવાદ, review અને જૂના જ્ઞાનની સલામતી જરૂરી. |
| §4 | સુધારો સીધો overwrite કર્યા વગર જૂના version સાથે જોડાયેલ નવું version બનાવવું. | Version history અને કારણનો પુરાવો જરૂરી. |
| §5 | Consolidation પહેલાં backup, અલગ sandbox, regression audit, atomic commit અને rollback. | [Project Lock](../../PROJECT_LOCK_Gujarati_Master_v4.md) §§6.2 અને 8 મુજબ backup, safety અને લાગુ માનવીય મંજૂરી ફરજિયાત. Production restore આપમેળે મંજૂર નથી. |
| §6 | જૂના પ્રોજેક્ટની ફાઇલો સાથે ઐતિહાસિક mapping અને gaps. | તે જૂના code, database અથવા dataને નવા પ્રોજેક્ટમાં reuse કરવાની મંજૂરી નથી; ઐતિહાસિક “કાર્યરત” દાવો નવા sourceનો પુરાવો નથી. |
| §7 | Replay, storage size, provenance, જૂના જ્ઞાન, versioning અને rollback માટે છ સૂચિત કસોટીઓ. | આ ભાવિ test criteria છે; કોઈ કસોટી ચલાવવામાં આવી નથી. |
| §8 | Design દરમિયાન production code, database અને UIમાં ફેરફાર નહીં. | હાલ પણ આ રિપોર્ટથી implementation શરૂ કરવાની મંજૂરી મળતી નથી. |

**વિજ્ઞાન અને ક્ષમતાની મર્યાદા:** Human-brain sleep analogy પ્રેરણા છે, જૈવિક સમાનતા કે સિસ્ટમ ખરેખર શીખે છે તેનો પુરાવો નથી. Researchનાં “100%” તથા “instant rollback” જેવા દાવા ચકાસેલા પરિણામ નથી. જૂની ક્ષમતા જાળવણી માટે Lockનો **95%થી વધુ** લક્ષ્યાંક પરીક્ષણ વગર સફળ ગણવો નહીં.

## 3. Project Lock અને હાલની Architecture સાથે મેળ

- **મેળ:** Lock §§1.3, 5 અને 6.2 તથા [Master Blueprint §§D–G](MASTER_ARCHITECTURE_BLUEPRINT_PHASE_0_TO_7.md) પહેલેથી અનુભવ અને જ્ઞાન અલગ રાખવા, પુરાવા, version history, backup અને જૂના જ્ઞાનના રક્ષણની દિશા આપે છે. STEP 3.5 હવે આ દિશા માટે વધુ ચોક્કસ research source પૂરો પાડે છે.
- **Phase 1 સ્થિતિ:** [Memory Foundation](../phase1_greenfield/src/baby_brain/memory_foundation.py)માં persistence `DISABLED` છે. Consolidation, replay, database writes કે production restore હાલ શરૂ કરવાનાં નથી.
- **જૂની સમસ્યા D11નો બદલાયેલ ભાગ:** STEP 3.5નું પ્રકરણ શોધવાનું કામ હવે પૂર્ણ છે. તેની દરેક શરતને કેવી રીતે મંજૂર architecture સાથે જોડવી, privacy અને deletion સાથે કેવી રીતે મેળ બેસાડવો, તથા પછી ક્યારે અમલ કરવો — એ અલગ નિર્ણય/મંજૂરીનો વિષય છે. STEP 3.5 મળવું સમગ્ર architecture approval નથી.
- **Retention બાબતે ધ્યાન:** STEP 3.5 §2 કેટલીક raw signal વિગતો દૂર કરવાનું કહે છે. નવી ZIPના Decision Logમાં Decision 5 raw historical experiencesને delete નહીં કરીને archive કરવાનું કહે છે. અગાઉની ZIPનાં §§9.13 અને 13.17માં પણ મૂળ અનુભવ જાળવવાની ભાષા છે. આ બંને વચ્ચે noise અને સાચા અનુભવની ચોક્કસ સીમા દસ્તાવેજમાંથી નિર્વિવાદ નથી. **HUMAN DECISION REQUIRED:** privacy, lawful deletion, archive, backup અને કઈ માહિતી ક્યારેય દૂર ન કરવી તેની લાગુ policyની સ્પષ્ટતા; ત્યાં સુધી pruning અથવા database operation નહીં.
- **Database:** નવી ZIPનો Decision 4 શરૂઆતમાં એક SQLite databaseમાં અનુભવ અને જ્ઞાન માટે અલગ tables નોંધે છે; Research STEP 3.1 §18 અલગ databases કહે છે. આ દસ્તાવેજી વિરોધ નોંધવો જરૂરી છે. Decision Logમાં નોંધાયેલ નિર્ણયને ઐતિહાસિક research proposalથી અલગ ઓળખવો; કઈ તબક્કા/goal-memory પર તે લાગુ પડે અને દસ્તાવેજો કેવી રીતે સુસંગત કરવાં તે **HUMAN DECISION REQUIRED**. કોઈ database બનાવવો, ખોલવો કે બદલવો નહીં.
- **Decision 6:** નવી ZIPમાં શરૂઆતના permanent changes, database updates અને experiment execution માટે explicit approvalની કડક policy નોંધાયેલી છે. તે કોઈ કામગીરી માટે આપોઆપ મંજૂરી નથી; Lockથી નબળી શરત લાગુ કરવી નહીં.
- **Decision 7:** નવી ZIPમાં local read-only bridge, Phase 1 conceptual model, Phase 6 asset policy, disconnect/historical labels તથા tab freshness નોંધાયાં છે. Ownerના હાલના સંદેશે ખાસ કરીને **60 seconds અથવા suspended tab ફરી ખૂલે ત્યારે STALE; નવા માન્ય પુરાવાથી જ ફરી ACTIVE** કહે છે. આથી કોઈ bridge/server બનાવવાની કે ચલાવવાની મંજૂરી મળતી નથી. Bridgeનો phase અને વિગત અલગથી મંજૂર કરવી પડશે; હાલ default reader disconnected છે.

આ રિપોર્ટ researchને દસ્તાવેજી વિશ્લેષણમાં લાગુ કરે છે; Master Blueprint અથવા Project Lockમાં કોઈ ફેરફાર કરતો નથી અને કોઈ નવી architecture મંજૂર કરતો નથી.

## 4. Phase 1 — છ મુદ્દાની Minimal Correction રૂપરેખા

પૂર્વ independent static auditનો નિર્ણય હજી **FAIL** છે. નીચે Ownerએ આપેલા scopeનું આયોજન છે, થયેલો સુધારો નથી.

| મુદ્દો | ભાવિ સુધારાનો હેતુ | સૂચિત હાલની UI ફાઇલો | અલગ મંજૂરી પછી ચકાસવાનો માપદંડ |
|---|---|---|---|
| **C1** | સાતેય અધિકૃત implemented Core IDs સાચા, અનન્ય અને સંપૂર્ણ હોય; ખાલી, અધૂરા કે ખોટા setsથી live readiness નહીં. | [contracts.ts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts), [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts) | ખાલી, missing, duplicate, ખોટી implemented સ્થિતિ તથા અનધિકૃત extra ID reject થાય. Planned entriesને `NOT_IMPLEMENTED` તરીકે કેવી રીતે સામેલ કરવી તે નીચેની નોંધ મુજબ નક્કી કરવું. |
| **M1** | એક correlation પૂરી થાય તો બીજી સાચા પુરાવા સાથે ચાલુ હોય તેને છુપાવવી નહીં. | [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts) | A પૂર્ણ/નિષ્ફળ થાય છતાં Bનો valid અને fresh પુરાવો હોય તો Bની સ્થિતિ સુરક્ષિત રહે. માત્ર “બધાં પૂરા” હોવાથી `COMPLETED` ગઢવું નહીં; failure, stale અને ગુમ પુરાવાનું સચોટ પરિણામ રાખવું. |
| **M2** | Snapshot પહેલાં તથા પછીના duplicate event IDs ઓળખી fail closed કરવું. | [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts), [contracts.ts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts) | સમાન ID નવી sequence સાથે ફરી આવે તો reject; stream/epoch બદલાય, gap હોય કે પૂરતો જૂનો પુરાવો ન હોય તો live/સફળતાનો ખોટો દાવો નહીં. |
| **M3** | `forced-colors` અને `prefers-contrast`ને reduced-motionથી સ્વતંત્ર બનાવવાં. | [brain.css](../phase1_greenfield/ui/brain-ui/src/styles/brain.css) | Reduced-motion ચાલુ અને બંધ — બંને સ્થિતિમાં સંબંધિત contrast preference લાગુ પડે. Browser test અલગ મંજૂરી પછી. |
| **M4** | `COMPLETED` અને `FAILED` માટે માન્ય timestamp તથા સંબંધિત event/correlation પુરાવો જરૂરી રાખવો. | [contracts.ts](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts); જરૂર જણાય તો માત્ર મંજૂર UI scope | પુરાવો ગેરહાજર/અમાન્ય હોય તો terminal stateને સાચી તરીકે ન બતાવવી. Core contract સાથે સાચી સુસંગતતા જરૂરી. |
| **M5** | છેલ્લો માન્ય પુરાવો 60 seconds જૂનો થાય અથવા suspended tab ફરી ખૂલે ત્યારે `ACTIVE → STALE`; નવા માન્ય પુરાવા પછી જ ફરી `ACTIVE`. Silent live banner અને disconnectની સ્થિતિ પણ સાચી બતાવવી. | [app.ts](../phase1_greenfield/ui/brain-ui/src/app.ts) | 60-second સીમા, silence, suspend/resume, નવો પુરાવો અને disconnect અલગથી તપાસવાં; Core અને UI clocks એકસરખા માનવા નહીં. |

### અમલ પહેલાં ઉકેલવાની ચોક્કસ મર્યાદાઓ

1. **C1 — સાત implemented અને planned entries અલગ છે.** [Core manifest](../phase1_greenfield/src/baby_brain/event_telemetry.py)માં સાત implemented ઉપરાંત સાત `NOT_IMPLEMENTED` entries છે. “યાદીમાં માત્ર સાત જ IDs” એવી અંધ ચકાસણી હાલના Core manifestને ખોટી રીતે reject કરી શકે. સાત implemented IDs પૂર્ણ હોવા સાથે planned entriesની મંજૂર ચોક્કસ રજૂઆત અને unknown extras વિશે **HUMAN DECISION REQUIRED**; સાત implemented modulesનો મૂળ નિર્ણય ફરી પૂછાતો નથી.
2. **M1/M2 — Snapshotમાં સંપૂર્ણ history નથી.** હાલનું [Core snapshot contract](../phase1_greenfield/src/baby_brain/contracts.py) અને [UI snapshot contract](../phase1_greenfield/ui/brain-ui/src/telemetry/contracts.ts)માં streamનાં પહેલાનાં બધા event IDs કે તમામ ચાલુ correlationsની યાદી નથી. Snapshot સાથે સંપૂર્ણ history પહેલેથી આવે છે એવું માનવું ખોટું છે. ફક્ત નવા UI types લખવાથી Core પુરાવો ઊભો થતો નથી. ઉપલબ્ધ મંજૂર readerમાંથી પૂર્ણ અને વિશ્વસનીય handoff સાબિત ન થાય તો UIએ `UNKNOWN`/`STALE` અથવા disconnected જેવા મંજૂર safe stateમાં રહેવું જોઈએ; આખા stream માટે duplicate detection કે બધા correlationsની સાચી સ્થિતિની બિનશરતી ખાતરીનો દાવો નહીં. **HUMAN DECISION REQUIRED:** UI-only scopeમાં સ્વીકાર્ય fail-closed વર્તન અને પુરાવાનું contract; Core બદલવાની મંજૂરી આ રિપોર્ટ આપતો નથી.
3. **M4 — Core snapshot statusમાં `correlation_id` નથી.** [Core ModuleStatus](../phase1_greenfield/src/baby_brain/contracts.py)માં timestamp અને evidence source છે, પણ correlation field નથી; અલગ `CoreEvent`માં correlation છે. તેથી માત્ર UI contractમાં correlation ફરજિયાત મૂકવાથી વર્તમાન snapshot reject થઈ શકે. સંબંધિત eventમાંથી વિશ્વસનીય જોડાણ સ્થાપિત ન થાય તો terminal status અપ્રમાણિત રાખવો; **HUMAN DECISION REQUIRED:** મંજૂર evidence linkage અથવા safe fallback. Core બદલી શકાતો નથી.
4. **M5 — Tabની સ્થિતિ:** Ownerએ resumed suspended tabને STALE કરવાનો નિયમ આપ્યો છે. Browserમાં સામાન્ય hidden tab અને ખરેખર suspended/frozen tab હંમેશાં એકસરખાં હોતા નથી. Detection, evidence arrival, clock અને disconnectથી જૂનો ઇતિહાસ `HISTORICAL` તરીકે બતાવવાની વિગતો safe રીતે નક્કી કરવી પડશે. 60 secondsનો મંજૂર નિર્ણય ફરીથી ખોલવાનો નથી.

## 5. Guardrails અને સ્વતંત્ર ચકાસણી

- આ યોજના માત્ર હાલની Phase 1 UI/Telemetryની દર્શાવેલી files સુધી મર્યાદિત છે. નવું module, Phase 2–7 code, live bridge અથવા legacy reuse નહીં.
- Python Brain Core અને SQLite databaseમાં ફેરફાર નહીં. Memory persistence `DISABLED` અને Attention routing `UNKNOWN` જ રહેશે.
- Core 60-second monotonic expiry, 50 event IDs પ્રતિ stream અને 10 incomplete concurrent telemetry cyclesની મર્યાદા/explicit fail-closed નિયમ બદલવાના નથી.
- **કોડ સુધારાની સ્પષ્ટ મંજૂરી અને test executionની સ્પષ્ટ મંજૂરી અલગ છે.** Unit, contract, integration, static-analysis tools, build, server, browser, database, dependency અને external access માટે પણ જરૂરી scope પ્રમાણે અલગ મંજૂરી જોઈએ; એક મંજૂરીથી બધી મળતી નથી.
- ભાવિ Tester Developerથી સ્વતંત્ર હોય; પોતાની cases અને expected results નક્કી કરે; Developerના PASS દાવાને એકમાત્ર પુરાવો ન માને; દરેક FAIL/WARNINGનો પુરાવો અને મર્યાદા નોંધે. ઉપરના test criteria હમણાં ચલાવવાના નથી.

## 6. હાલનો નિર્ણય

**STEP 3.5 પ્રકરણ મળ્યું અને દસ્તાવેજી સમીક્ષામાં સામેલ કર્યું.** છ મુદ્દાનો Minimal Correction Plan તૈયાર છે, પણ ઉપરના પુરાવા/contractની મર્યાદાઓ ઉકેલ્યા વગર તેને સંપૂર્ણ શક્ય ઉકેલ કે સુધારેલું પરિણામ ગણવું નહીં.

આ રિપોર્ટ અને અગાઉના રિપોર્ટની ઉપરની સ્પષ્ટતા સિવાય કોઈ હાલની project file બદલાઈ નથી. કોઈ source code, Project Lock, Master Blueprint, ZIP અથવા database બદલાયો નથી. કોઈ test, build, server, browser, database operation, dependency installation કે external API ચલાવવામાં આવ્યું નથી.

**STATUS: RESEARCH REVIEW AND MINIMAL CORRECTION PLAN PREPARED — NO DEVELOPMENT OR TEST EXECUTION AUTHORIZED.**
