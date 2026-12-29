STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Master Architecture — Review Draft

Documentation correction: 2026-12-03. આ દસ્તાવેજ implementation, database write, migration, server કે installationની મંજૂરી નથી.

## સત્તા અને સ્ત્રોત

1. [PROJECT_LOCK_Gujarati_Master_v4.md](../../PROJECT_LOCK_Gujarati_Master_v4.md) સર્વોચ્ચ.
2. `CHILD_BRAIN_AI_Project_Docs.zip` પ્રોજેક્ટ reference છે; તેની જૂની સ્થિતિને હાલનું પરિણામ માનવું નહીં.
3. હાલના architecture, research, roadmap અને implementation દસ્તાવેજો supporting sources છે. અગાઉના માનવીય નિર્ણયો અને approval boundaries જાળવવા; માનવીની મંજૂરી Lockને નબળી કરી શકતી નથી.

Reference ZIPની સાતેય files વાંચવામાં આવી: `README.txt`, `MASTER_PROJECT_DOCUMENT.md`, `RESEARCH_NOTES.md`, `PROGRESS_REPORT.md`, `MEMORY_SYSTEM_DESIGN.md`, `BRAIN_ARCHITECTURE.md` અને `NEXT_STEPS.md`. તેમનાં setup અને progress નિવેદનો જૂના planning સમયનાં છે; બીજા projectમાંથી code, database, UI કે model લેવામાં આવ્યાં નથી. મતભેદો [RESEARCH_RECONCILIATION.md](RESEARCH_RECONCILIATION.md)માં નોંધ્યા છે.

## હેતુ અને હાલની સ્થિતિ

આ experimental developmental artificial-brain research system છે, chatbot અથવા જૈવિક મગજની સાબિત નકલ નહીં. Consciousness, sentience કે human-level intelligenceનો દાવો નથી. Python અને local SQLite પ્રાથમિક છે; external AI API key અથવા મુખ્ય Brain તરીકે pretrained model નહીં. Windows અને VS Code reference environment છે. GitHubનો ઉલ્લેખ reference decision છે, આપમેળે network access કે uploadની મંજૂરી નહીં.

Contracts, limited Innate Core/Safety, Coordinator ingestion અને basic SQLite persistence છે. Text Perception તથા exact-text Attention/Novelty standalone છે, Coordinator સાથે જોડાયેલાં નથી. Curiosity, reasoning, learning engines, body interface અને 3D UI implemented નથી. અગાઉના runમાં 51/51 tests પાસ થયા હતા; આ સંપૂર્ણ Brain કે intelligenceનો પુરાવો નથી.

## રચના

```text
માનવી / Body adapter → Perception → Attention → Working / Episodic Memory
                 ↓ structured input / માનવીય annotation
                                           ↓
                       Gap → Curiosity ↔ Reasoning → Hypotheses
                                           ↓
                 Experiment plan → Safety + applicable approval
                                           ↓
                    Authorized execution → actual result → feedback
                                           ↓
                            Evidence → Verification
                                           ↓
                         Versioned learning / correction proposal
                                           ↓
                       Consolidation, reflection, goals, transfer

Core events → અલગ read-only bridge → Gujarati 3D dashboard
```

આ પ્રસ્તાવિત dependency-based loop છે, અનિવાર્ય સીધી pipeline નહીં. [H02, M05] Safety, source provenance અને failure checks સમગ્ર પ્રવાહ પર લાગુ પડે. Core કોઈ ચોક્કસ Body કે UI વિના reasoning અને મંજૂર memory reads કરી શકે એવી target રચના છે; હાલ reasoning implemented નથી. Planનું પરિણામ executorના actual result વગર બનાવવું નહીં.

## જવાબદારીઓ અને સીમા

- **Perception/Attention [H01]:** raw input જાળવી normalized observation, quality, novelty અને explainable processing priority; score truth કે risk નથી. Gujarati free textમાંથી પ્રથમ પ્રસ્તાવિત scopeમાં માત્ર માનવીના typed structured fields/explicit annotationથી claim; unsupported text `UNKNOWN`/`NEEDS_ANNOTATION`. Annotation assertion છે, verified fact નહીં; domain/vocabulary **OPEN HUMAN DECISION — NOT APPROVED**.
- **Memory:** working context, episodic experiences, versioned knowledge, skills અને body-specific adaptations અલગ રાખવાં.
- **Curiosity/Reasoning/Hypothesis:** gap અને traceable alternatives સૂચવવાં; action કે verified knowledge સીધું બનાવવું નહીં.
- **Experiment/Verification/Learning [H02, H03, M07]:** plan, approved execution અને actual result અલગ; evidence/contradictionનું revision-aware assessment. Existing/new promotion entry points fail-closed કરવાની interim gate **પ્રસ્તાવિત, હાલ implemented નથી**. Physical action અને sandbox માટે લાગુ અલગ approval.
- **Correction/Consolidation/Reflection:** snapshot replay, evidence-linked versions, regression અને rollback; history delete નહીં.
- **Goals/Body [H04, M04]:** goal proposals capability અથવા permission વધારતા નથી; દરેક bodyની અલગ capabilities, consent અને limits. હાલ non-null `body_id` દરેક persistence path પર reject કરવાનો future gate પ્રસ્તાવિત છે, અમલમાં છે એવો દાવો નહીં.
- **UI:** વાસ્તવિક telemetry વાંચે; experience input અલગ validated command છે. UI સીધું database, policy કે device ચલાવતું નથી.

પ્રસ્તાવિત integrity [R01, R05]: નવી contradiction અને `NEEDS_REVIEW` એક transactionમાં; reviewed outcome પહેલાં જૂનું verified version જળવાય. Version rollback નવી state છે; જૂના backupથી production overwrite નહીં અને restore પહેલાં reconciliation તથા અલગ human approval. વિગતો [database plan](FINAL_DATABASE_EVOLUTION_PLAN.md)માં; આ controls અમલમાં છે એવો દાવો નહીં.

[C01, H03, M01] નવી તપાસમાં અગાઉના verified claimને આધાર અપૂરતો જણાય તો પણ assessment, revision, `NEEDS_REVIEW` અને audit atomic; નવી evidence હોય તો append-only. Review pending અથવા current status અસ્પષ્ટ હોય ત્યારે અગાઉની verified versionને current truth તરીકે module/UI ન વાપરે; `NEEDS_REVIEW`/`UNKNOWN` અથવા વિશ્વસનીય gate ન હોય તો affected verified reads/uses રોકવાં. Evidenceની relevance, provenance, quality અને context પણ તપાસવાં; માત્ર નવો પુરાવો ન મળવો ખોટા હોવાનો પુરાવો નથી. Current revision અને evidence ફરી તપાસ્યા વગર promotion નહીં. Minimum evidence તથા source trust/independence **OPEN HUMAN DECISION — NOT APPROVED**; [transition guards](FINAL_CONTRACTS_AND_EVENTS.md) proposed છે, implementation કે database write approval નથી.

## Reference formula અને forgetting

ZIP `S = 0.35N + 0.35E + 0.30U − 0.40D` માટે N=novelty, E=emotion/feedback, U=utility અને D=decay/repetition/unuse તથા inputs 0–10 સૂચવે છે. [M06] ચારેય N/E/U/Dની operational meaning, observable measurement, context, missing values, bounds અને calibration implementation પહેલાં સ્પષ્ટ, માનવી દ્વારા મંજૂર અને tested હોવી જરૂરી. જો ચારેય 0–10 હોય તો arithmetic range −4 થી 10 છે; negative value આપમેળે error કે deletion નથી. હાલની 1–3 attention priority એ formula નથી. Calibration **OPEN HUMAN DECISION — NOT APPROVED**; મંજૂર validation પહેલાં આ formula આધારિત production ranking/forgetting નહીં.

Controlled forgettingને non-destructive prioritization તરીકે જ પ્રસ્તાવિત કરવું; મૂળ records, evidence અથવા verified knowledge એક scoreથી erase/downgrade નહીં. Consolidation/forgetting પહેલાં backup અને safety checks; deletion માટે અલગ approval.

## Learning guidance, consent અને retention [M02, M03, H07]

Lockની શરૂઆતની guidance: માતા/વિશ્વાસપાત્ર માર્ગદર્શક → પ્રકૃતિ → દુનિયાના અનુભવો → અભ્યાસ → expertise. તે curriculum/source consideration છે; વ્યક્તિની ઓળખ પરથી claim સાચો કે evidence સ્વતંત્ર માનવો નહીં. Trust ranking **OPEN HUMAN DECISION — NOT APPROVED**.

Sensor consent વગર capture નહીં; internal heartbeat silent. બદલાયેલી માહિતી, પરિસ્થિતિ કે જરૂરિયાત વગર સમાન output/ચેતવણીનું પુનરાવર્તન નહીં. Critical alert suppression policy **OPEN HUMAN DECISION — NOT APPROVED**; critical alert ચૂપચાપ દબાવવો નહીં.

Retention માટે Lockનું target **>95%** છે; [R03] higher-is-better ratio અને lower-is-better error regression અલગ છે; zero/negative baseline `NOT EVALUABLE`. Benchmark dataset, scoring, per-task/aggregate gate અને leakage protocol **OPEN HUMAN DECISION — NOT APPROVED**. અગાઉ reported 51/51 regression result retentionનો પુરાવો નથી. વિગત [testing framework](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md)માં.

## વૈજ્ઞાનિક આધાર અને મર્યાદા

| સંશોધન | વ્યવહારુ સંકેત | અહીં શું હજી અનિશ્ચિત છે |
|---|---|---|
| [Pathak et al., 2017](https://arxiv.org/abs/1705.05363), curiosity-driven exploration | Prediction failure પરથી તપાસના ઉમેદવાર | Game-agent પરિણામ આ text-based Brainમાં લાગુ પડે તેની ખાતરી નથી. |
| [Settles, 2009](https://minds.wisc.edu/items/37538f44-36ae-413e-8967-e6c831e17a8e), active learning | ઉપયોગી પ્રશ્નો પસંદ કરી માનવી પાસે feedback લેવું | Questions, bias અને label reliability માટે અલગ evaluation જરૂરી. |
| [Kirkpatrick et al., 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5380101/), continual learning | જૂના tasksનું retention માપવું | Neural-network EWC હાલના SQLite આધારિત Coreમાં અમલમાં નથી. |
| [Poli et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9194910/), novelty અને learning progress | Noise અને ઉપયોગી learning progress અલગ માપવાનો પ્રયોગ | Human findings માનવ જેવી જિજ્ઞાસા અથવા consciousness સાબિત કરતી નથી. |

## આગળનો ક્રમ

[R04] Documentation અને safety review → guard design → અલગ મંજૂરીથી guard implementation → approved sandbox verification → standalone modulesનું Coordinator integration → આગળનાં learning modules. UI design શરૂઆતથી સમાંતર; live activity માત્ર actual events અને [checkpoint handoff](FINAL_CONTRACTS_AND_EVENTS.md) [R02]થી. દરેક phase પછી લાગુ regression અને માનવીની મંજૂરી. [વિગતવાર roadmap](FINAL_DEVELOPMENT_ROADMAP.md), [risk register](FINAL_RISK_REGISTER.md) અને [approval architecture](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) જુઓ.
