STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Architecture Correction Blueprint

## 1. Executive Summary

Independent auditનું verdict **NOT READY — CORRECTIONS REQUIRED** છે. આ blueprint તેના H01–H07 અને M01–M09 માટે documentation corrections, future design અને test gates સૂચવે છે; તે auditને approvalમાં ફેરવતું નથી.

**Authority:** [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md) → `CHILD_BRAIN_AI_Project_Docs.zip` reference → existing project documentation → દસ final drafts → audit findings. Reference ZIPની સાતેય filesનો અગાઉનો read અને [Research Reconciliation](RESEARCH_RECONCILIATION.md) ઉપયોગમાં લેવામાં આવ્યા છે. જૂના project code, database, UI, GLB કે logicનો ઉપયોગ કરવાનો નથી. માનવીય મંજૂરી Lockને ચૂપચાપ બદલી શકતી નથી.

આ ફક્ત blueprint છે. હાલના drafts, code, database અને schema બદલાયેલા નથી; આ blueprint બનાવતી વખતે tests અથવા server ચલાવાયા નથી. અગાઉ નોંધાયેલ 51/51 test result આ taskમાં independently verified નથી. Code, DB writes/migration, server, dependencies, devices અને production operations માટે અલગ મંજૂરી જરૂરી છે.

**મુખ્ય સિદ્ધાંત:** નવું observation, annotation, repeated text અથવા hypothesis પોતે verified knowledge નથી. Unknown risk કે evidenceને safe/true ન માનવું. Core અને UI અલગ; UI માત્ર actual events બતાવે.

## 2. Issue Corrections

નીચે દરેક issue માટે દસ્તાવેજ સુધારાની મંજૂરી **YES** છે; future code, database અથવા operational મંજૂરી અલગ છે. Tests અહીં સૂચિત છે, ચલાવેલા નથી.

### H01 — Text to Structured Reasoning — HIGH

- **સમસ્યા:** Gujarati free textના normalized observationથી reasoningના structured premises સુધીનો માર્ગ સ્પષ્ટ નથી.
- **Lock:** ભાગ 3 sensory understanding; ભાગ 4 observation, understanding અને comparison; નિયમ 6 evidence/history.
- **મુખ્ય document/section:** [FINAL_DATA_FLOW.md](FINAL_DATA_FLOW.md), `1. Experience` અને `2. Research loop`.
- **ચોક્કસ સુધારો:** મૂળ text અને NFC representation અકબંધ રાખીને પ્રથમ version માટે માનવી-પ્રદાન structured fields અથવા explicit human annotationથી જ bounded, typed claim બનાવવો. Claimમાં observation ID, source, context, annotator/producer, timestamp, schema version અને uncertainty રાખવી. Annotation એ sourceની assertion છે, independently verified fact નહીં. માન્ય domain/field બહાર અથવા અસ્પષ્ટ Gujarati text `UNKNOWN`/`NEEDS_ANNOTATION`; raw text પરથી બનાવટી claim નહીં. કયો domain અને vocabulary મંજૂર કરવો તે માનવી નક્કી કરશે.
- **અન્ય અસર:** `FINAL_MASTER_ARCHITECTURE.md` જવાબદારીઓ; `FINAL_MODULE_DEPENDENCIES.md` Perception/Reasoning; `FINAL_CONTRACTS_AND_EVENTS.md` contracts; `FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md`.
- **Tests/acceptance:** Gujarati Unicode અને context round-trip; valid human annotation traceable; unsupported/ambiguous textથી claim કે promotion નહીં; wrong annotationને evidence તરીકે blind trust નહીં.
- **Approval:** YES. **Work:** documentation હવે પ્રસ્તાવિત; future perception/contracts અને શક્ય DB provenance changes અલગ મંજૂરીથી.

### H02 — Experiment Execution Boundary — HIGH

- **સમસ્યા:** plan અને actual feedback વચ્ચે executor/result boundary અસ્પષ્ટ છે.
- **Lock:** ભાગ 4 પ્રયોગ/પ્રતિસાદ; ભાગ 7–8 risk, sandbox અને real-world approval.
- **મુખ્ય document/section:** [FINAL_DATA_FLOW.md](FINAL_DATA_FLOW.md), `2. Research loop`.
- **ચોક્કસ સુધારો:** `Hypothesis → Plan → Safety evaluation → applicable human approval → authorized executor → actual result → feedback → evidence`. Plan બનાવવું execution નથી. `NOT_RUN` = ચલાવાયું નહીં; `BLOCKED` = policy/approval/capability gate રોકે; `FAILED` = execution શરૂ થઈ નિષ્ફળ; `COMPLETED` = executorએ actual outcome નોંધ્યું, hypothesis સાચી હોવાનું નહીં. Unknown risk/approval પર no execution. Result contractમાં plan/execution ID, environment/version, inputs, start/end, outcome, error, source અને approval references; feedback આ resultને અર્થઘટન કરે.
- **અન્ય અસર:** Master `રચના`; Module Dependencies `Experiment`; Contracts `Module contracts`; Safety `અલગ જવાબદારીઓ`; Roadmap P4.
- **Tests/acceptance:** denied/unknown/expired approvalથી executor call શૂન્ય; NOT_RUN/BLOCKED/FAILED/COMPLETED અલગ; માત્ર actual resultથી feedback; simulation isolation failure closed.
- **Approval:** YES. **Work:** documentation correction; future experiment/executor code અને sandbox execution અલગ approvals.

### H03 — Stale Verification and Atomic Protection — HIGH

- **સમસ્યા:** જૂનું verification પછી contradictory evidence ઉમેરાય તો હાલનો promotion path અપૂરતો હોઈ શકે; draft atomic invalidation તથા interim protection સંપૂર્ણ નથી.
- **Lock:** નિયમ 6 અને ભાગ 5–6: evidence, contradiction, ફરી તપાસ અને history.
- **મુખ્ય document/section:** [FINAL_DATABASE_EVOLUTION_PLAN.md](FINAL_DATABASE_EVOLUTION_PLAN.md), `Stale-evidence mitigation`.
- **ચોક્કસ સુધારો:** પહેલા **interim fail-closed gate**: approved correction ઉપલબ્ધ ન થાય ત્યાં સુધી તમામ existing/new knowledge-promotion entry points—store-level અને adapters સહિત—disabled/rejected; પહેલેથી stored records delete નહીં. Gate હાલ implemented હોવાનો દાવો નહીં. Future designમાં એક SQLite write transactionમાં evidence/contradiction append, affected claimની revision વધારો, prior verified version અકબંધ રાખીને current state `NEEDS_REVIEW`, audit entry અને જરૂરી transactional event/outbox લખવાં. Readerએ current revision/status અને version એક consistent snapshotમાં વાંચવું; cached UI બદલાવ જાણે નહીં ત્યાં સુધી stale ગણવું.
- **Concurrency:** promotion એ જ transactionમાં current revision, exact hypothesis claim/context, verification snapshot, supporting/opposing evidence અને policy version recheck કરે; revision બદલાય તો reject/reverify. Competing SQLite writers serialized; lock timeout, failed commit અથવા unavailable audit પર error/no promotion. Transaction/version mechanismનું schema અને WAL policy માનવીની મંજૂરી પછી જ.
- **અન્ય અસર:** Contracts verification states/events; Data Flow failures; Safety approval; Roadmap P0/P1/P5; Testing; Risk Register.
- **Tests/acceptance:** existing promotion entry point gate; evidence ઉમેર્યા પછી prior version preserved અને reader `NEEDS_REVIEW`; promotion-vs-contradiction concurrency બંને orderમાં no stale success; claim mismatch, commit failure અને audit failure rollback.
- **Approval:** YES. **Work:** documentation; future code અને શક્ય schema/DB migration માટે અલગ approval/backup.

### H04 — body_id Across Write Paths — HIGH

- **સમસ્યા:** હાલના schemaમાં body identity persist થતી નથી; Coordinator-only check direct store pathને આવરે તે નિશ્ચિત નથી.
- **Lock:** ભાગ 1.2 અને 3, source/context તથા universal Body separation.
- **મુખ્ય document/section:** [FINAL_DATABASE_EVOLUTION_PLAN.md](FINAL_DATABASE_EVOLUTION_PLAN.md), `Target data અને invariants`.
- **ચોક્કસ સુધારો:** migration પહેલાં persistence boundary પર દરેક entry point માટે non-null `body_id` fail-closed reject; Coordinator/adapter validation પણ રાખવી. કોઈ field silently drop નહીં. Migration પછી nullable body ID સાથે provenance status `KNOWN`, `UNKNOWN` અથવા `NOT_RECORDED` જેવા ભેદ મંજૂર schemaમાં; જૂના records માટે body ID ઘડવું નહીં. Source/body identity અને adapter version round-trip.
- **અન્ય અસર:** Data Flow `Memory અને UI`; Contracts provenance; Safety; Roadmap P0/P1/P8; Testing; Risk Register.
- **Tests/acceptance:** direct store, Coordinator અને approved adapter pathsમાં reject પહેલાં કોઈ row/audit success નહીં; null source preserved; migration પછી known/unknown round-trip અને backup/restore.
- **Approval:** YES. **Work:** documentation; future guards code, schema migration અને production activation અલગ મંજૂરી.

### H05 — Human Approval Trust Boundary — HIGH

- **સમસ્યા:** authorized actorની ઓળખ, exact action binding અને execution-time recheck અધૂરાં છે.
- **Lock:** ભાગ 8 અને 10: real-world/system change માટે human approval; safety limit escalation નહીં.
- **મુખ્ય document/section:** [FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md), `અલગ જવાબદારીઓ` અને `Approval categories`.
- **ચોક્કસ સુધારો:** offline threat model હેઠળ authenticated operator identity OS-backed local identity અથવા અલગ approved local credentialથી ચકાસવાની પસંદગી માનવી કરશે; UI button/token એકલું identity proof નહીં. Approval receiptમાં actor, canonical action/request hash, exact target/body, relevant input digest, capability, policy version, scope, issue/expiry, nonce અને approval ID. Trusted approval service Coreથી અલગ; Core પોતે receipt બનાવે નહીં. Executor શરૂ થવા પહેલાં identity/receipt validity, revocation, nonce consumption, target, policy/capability અને Safety decision ફરી ચકાસે; failure closed.
- **Race અને limits:** same local transactional authorityમાં single-use consumption/audit શક્ય હોય ત્યારે atomic; external device side effect સાથે distributed atomicity કે exactly-onceની ખાતરી નહીં. Action શરૂ થયા પછી revoke થતાં safe stop જ્યાં શક્ય; outcome unknown હોય તો reconciliation પહેલાં retry નહીં. Clock uncertainty/restart પર expiry reliable ન હોય તો defer.
- **અન્ય અસર:** Contracts receipt/action events; UI command boundary; Body interface; Roadmap U1/P4/P8; Testing; Risk Register.
- **Tests/acceptance:** forged actor, changed target/input/policy, expired/revoked/replayed receipt, concurrent reuse, clock uncertainty, changed Safety decision અને unknown outcomeથી unauthorized executor call નહીં.
- **Approval:** YES. **Work:** documentation; future authentication code, storage, server/device execution અલગ approvals.

### H06 — Telemetry State and Resynchronization — HIGH

- **સમસ્યા:** stream sequence, snapshot checkpoint, stale state અને event loss પછી recovery સ્પષ્ટ નથી.
- **Lock:** નિયમ 7 actual UI activity; ભાગ 13 traceable decisions; UI/Core separation.
- **મુખ્ય document/section:** [FINAL_CONTRACTS_AND_EVENTS.md](FINAL_CONTRACTS_AND_EVENTS.md), `Event envelope` અને `Delivery અને audit`.
- **ચોક્કસ સુધારો:** Core-origin eventમાં stream/epoch ID અને monotonic sequence, event ID, correlation ID, timestamp અને actual state. Snapshot એ **તે જ stream epochમાં consistent checkpoint** દર્શાવે. Client duplicate event ID deduplicate કરે; sequence gap, out-of-order અથવા epoch change પર activityને `STALE`, buffered events discard/hold કરીને authorized fresh snapshot અને checkpoint પછી ફરી stream. Snapshot/stream consistency ન મળે તો `UNAVAILABLE`/`UNKNOWN`. Durable sequence/outbox જો જોઈએ તો અલગ DB approval; in-memory stream crash પછી completenessનો દાવો નહીં.
- **State rules:** `ACTIVE`, `IDLE`, `COMPLETED`, `FAILED` ફક્ત corresponding actual state/event અથવા authoritative snapshotથી; event ન મળવો એટલે `IDLE` નહીં. Connection heartbeat માત્ર transport health છે, neural activity નહીં. `NOT_IMPLEMENTED` trusted capability/status manifest પરથી; unknown implementation statusને `UNKNOWN`.
- **અન્ય અસર:** UI `Core separation` અને tests; Data Flow `Memory અને UI`; Roadmap U1; Testing; Risk Register.
- **Tests/acceptance:** lost, duplicate, reordered, overflow, reconnect, epoch reset અને snapshot race cases; no false glow/IDLE; committed success પહેલાં event નહીં; UI disconnectથી Core decision unchanged.
- **Approval:** YES. **Work:** documentation; future telemetry/bridge/UI code અને શક્ય durable event schema/server અલગ approval.

### H07 — Retention Benchmark Protocol — HIGH

- **સમસ્યા:** strict target સાચો છે, પરંતુ reproducible denominator, tasks અને leakage control નથી.
- **Lock:** ભાગ 6.3: નવી learning પછી જૂની ક્ષમતા **95%થી વધુ** જાળવવાનો target.
- **મુખ્ય document/section:** [FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md), `Research metrics`.
- **ચોક્કસ સુધારો:** human-approved benchmark manifestમાં task definitions/order, dataset provenance/version, train/replay/held-out partitions, seeds, scoring direction, sample size, baseline and decision rule pre-register. Higher-is-better positive score માટે proposed per-task retention `100 × post_score / pre_score`; exact `95%` fail. Zero/negative baseline અથવા unsuitable metric માટે ratio `NOT EVALUABLE`, human-approved alternate metric; arbitrary denominator નહીં. Aggregate અને worst-task બંને report; **per-task gate કે aggregate gateનો અંતિમ નિર્ણય માનવીનો**. Research masterના 10 sequential tasks એક candidate protocol છે, Lockનો એકમાત્ર ફરજિયાત dataset નહીં.
- **Leakage:** held-out inputs/labels training, replay, prompt templates અને tuningથી અલગ; near-duplicate/source split check; repeated runs અને confidence intervals report. 51 regression tests retention benchmark નથી.
- **અન્ય અસર:** Roadmap P6/P8; Master scientific limits; Risk Register; જૂના `testing/TESTING_PLAN.md`ના `>=95%` drift માટે અલગ document approval.
- **Tests/acceptance:** 95.0 fail, 95થી વધુ pass under approved rule; zero baseline undefined; leakage detected → invalid run; task/order/seed reproducible; before/after raw scores ઉપલબ્ધ.
- **Approval:** YES. **Work:** documentation; benchmark datasets, tooling, execution અને any external acquisition અલગ approval.

### M01 — Knowledge State Transitions — MEDIUM

- **સમસ્યા:** Lockના આઠ stages અને allowed transitions/guards પૂર્ણ રીતે નિર્ધારિત નથી.
- **Lock:** ભાગ 5 knowledge stages; ભાગ 6 version/history.
- **મુખ્ય document/section:** [FINAL_CONTRACTS_AND_EVENTS.md](FINAL_CONTRACTS_AND_EVENTS.md), `Module contracts`.
- **ચોક્કસ સુધારો:** raw experience, observation, hypothesis, under investigation, verified, exception, disproven અને needs review માટે typed states, source/evidence, valid transition, actor, reason, time અને version matrix. Exception/disproven/new review જૂની verified history ભૂંસતા નથી; verified transition H03/M07 gatesને આધીન.
- **અન્ય અસર:** Database target data; Data Flow; Verification; Testing.
- **Tests/acceptance:** invalid transition reject; contradictory evidenceથી review; exception અને disproven history retrievable; single observation verified નહીં.
- **Approval:** YES. **Work:** documentation; future contracts/code/schema અલગ approval.

### M02 — Learning Priority — MEDIUM

- **સમસ્યા:** mentor → nature → experience → study → expertiseની Lock guidance architectureમાં સ્પષ્ટ નથી.
- **Lock:** નિયમ 3 learning priority; ઓળખ એકલી truth નહીં.
- **મુખ્ય document/section:** [FINAL_MASTER_ARCHITECTURE.md](FINAL_MASTER_ARCHITECTURE.md), `જવાબદારીઓ અને સીમા`.
- **ચોક્કસ સુધારો:** guidanceને curriculum/source consideration તરીકે દર્શાવો, automatic trust weight તરીકે નહીં. Mentor feedback, provenance, independent evidence અને contradiction review જરૂરી; ranking/trust policy human decision.
- **અન્ય અસર:** Module Dependencies curiosity/reasoning; Contracts source/feedback; Testing; Risk Register.
- **Tests/acceptance:** mentor claim પુરાવા વગર verified નહીં; contradictory mentor feedback review થાય; source order configurable માત્ર approved policyથી.
- **Approval:** YES. **Work:** documentation; future curriculum/source policy અને code અલગ approval.

### M03 — Silence and Repetition — MEDIUM

- **સમસ્યા:** quiet-state, repeated alerts અને sensor consentના contracts/tests પૂરતા નથી.
- **Lock:** નિયમ 9–10 sensor permission, speech autonomy, silent heartbeat અને repetition control.
- **મુખ્ય document/section:** [FINAL_MODULE_DEPENDENCIES.md](FINAL_MODULE_DEPENDENCIES.md), sensor consent/feedback responsibilities.
- **ચોક્કસ સુધારો:** sensor access consent-gated; local/offline speech future scope. Output decisionમાં reason, event/context, last response અને state change; internal heartbeat silent; સમાન warning નવી માહિતી/પરિસ્થિતિ/જરૂરિયાત વગર પુનરાવર્તિત નહીં. Safety-critical notification suppression policy માનવી નક્કી કરશે; critical alert ચૂપચાપ દબાવવો નહીં.
- **અન્ય અસર:** Safety; Contracts events; UI; Roadmap; Testing.
- **Tests/acceptance:** missing/revoked consent પર sensor inactive; heartbeat silent; unchanged duplicate suppressed; materially changed condition અને approved safety alert delivered.
- **Approval:** YES. **Work:** documentation; future sensor/speech code, device access અને policy અલગ approval.

### M04 — Autonomous Goal Fields — MEDIUM

- **સમસ્યા:** goal hierarchy અને Lockના જરૂરી fields contractમાં અધૂરા છે.
- **Lock:** ભાગ 7: main/development/task goals અને reason, priority, resources, risk, plan, progress, outcome.
- **મુખ્ય document/section:** [FINAL_CONTRACTS_AND_EVENTS.md](FINAL_CONTRACTS_AND_EVENTS.md), `Goals / Body`.
- **ચોક્કસ સુધારો:** goal ID, parent/hierarchy, gap/evidence refs, reason, priority, required resources/capabilities, risk/uncertainty, plan, progress evidence, outcome, status અને timestamps. Goal proposal permission નથી; unsafe `BLOCKED`, unknown `DEFERRED`.
- **અન્ય અસર:** Module Dependencies Goals; Data Flow; Database goal history; Roadmap P7; Testing.
- **Tests/acceptance:** missing mandatory fields reject/defer; duplicate goal ન વધે; progress actual evidenceથી; unsafe goal પર executor call નહીં.
- **Approval:** YES. **Work:** documentation; future code/goal schema અલગ approval.

### M05 — Dependency Ownership and Import Direction — MEDIUM

- **સમસ્યા:** feedback loop અને code/import dependency વચ્ચે ભેદ, interface ownership અને phase prerequisites પૂરતા નથી.
- **Lock:** નિયમ 5 modularity; ભાગ 11 staged integration.
- **મુખ્ય document/section:** [FINAL_MODULE_DEPENDENCIES.md](FINAL_MODULE_DEPENDENCIES.md), responsibility/dependency table.
- **ચોક્કસ સુધારો:** contracts/domain interfaces સૌથી અંદર; Core → contracts/storage interfaces; adapters/UI → Core-facing public interfaces; Core ક્યારેય UI/body implementation import નહીં કરે. Coordinator messages દ્વારા Curiosity ↔ Reasoning feedback, mutual concrete imports નહીં. Phase dependencies અને interface owner સ્પષ્ટ; actual code import graph હજી **NOT VERIFIABLE**.
- **અન્ય અસર:** Master structure; Data Flow; Roadmap P0–P8/U0–U1; Contracts; Testing.
- **Tests/acceptance:** import-cycle/static boundary tests; UI absent હોય Core imports અને approved local reasoning કામ કરે; feedback-loop bounded iteration.
- **Approval:** YES. **Work:** documentation; future module refactoring/code અલગ approval.

### M06 — N/E/U/D Formula Definitions — MEDIUM

- **સમસ્યા:** master text ખાસ E/D પર ભાર આપે છે; Lock ચારેય variables માટે meaning, measurement અને range માંગે છે.
- **Lock:** નિયમ 6 formula `S = 0.35N + 0.35E + 0.30U − 0.40D`; અમલ પહેલાં definitions/test.
- **મુખ્ય document/section:** [FINAL_MASTER_ARCHITECTURE.md](FINAL_MASTER_ARCHITECTURE.md), `Reference formula અને forgetting`.
- **ચોક્કસ સુધારો:** ZIPનાં candidate N=novelty, E=emotion/feedback weight, U=utility, D=decay/repetition/unuse અને 0–10 inputsને historical proposal તરીકે રાખો. દરેક માટે observable measurement, missing values, context, bounds અને calibration plan માનવી approve કરે. જો ચારેય 0–10 હોય તો formulaનો arithmetic range −4 થી 10 છે; negative result error અથવા deletion decision છે એવો અર્થ ન કાઢવો. હાલની 1–3 processing priority formula નથી.
- **અન્ય અસર:** Contracts quality/importance; Roadmap experimental phase; Testing calibration; Risk Register; Reconciliation.
- **Tests/acceptance:** ચારેય input boundary/missing/unknown, negative score, repeated/noisy observations અને reproducibility; validated calibration પહેલાં production ranking/forgetting નહીં.
- **Approval:** YES. **Work:** documentation; calibration, experiments અને future code અલગ approval.

### M07 — Evidence Independence — MEDIUM

- **સમસ્યા:** બે declared group labelsથી independence સાબિત થતી નથી; quality અને minimum policy unresolved.
- **Lock:** નિયમ 3 અને 6: source, evidence, contradiction; એક અનુભવથી permanent rule નહીં.
- **મુખ્ય document/section:** [FINAL_DATABASE_EVOLUTION_PLAN.md](FINAL_DATABASE_EVOLUTION_PLAN.md), `Target data અને invariants`.
- **ચોક્કસ સુધારો:** evidenceમાં origin, derivation/copy chain, acquisition time, method, context, conflicts અને human/reviewer assessment. Shared origin/copy/repeated observationને independently corroborating ન ગણવું. Missing lineage `UNKNOWN`; minimum number/quality અને conflict resolution માનવી approve કરે. Human feedback પણ claim/evidence છે, identity પરથી verified truth નહીં.
- **અન્ય અસર:** Verification contracts; Safety/approval; Roadmap P1/P5; Testing; Risk Register.
- **Tests/acceptance:** same-origin different labels, copied source, unknown lineage, conflicting evidence અને insufficient approved policy → no verified promotion; audit explanation retained.
- **Approval:** YES. **Work:** documentation; future evidence contracts/code/schema અને policy અલગ approval.

### M08 — Rollback and Version Reactivation — MEDIUM

- **સમસ્યા:** rollback શબ્દ છે, પરંતુ history-preserving reactivation અને interrupted operationની semantics અસ્પષ્ટ.
- **Lock:** ભાગ 6.1–6.2: version, regression, backup, rollback અને કારણ.
- **મુખ્ય document/section:** [FINAL_DATABASE_EVOLUTION_PLAN.md](FINAL_DATABASE_EVOLUTION_PLAN.md), `Target data અને invariants` અને `Migration gate`.
- **ચોક્કસ સુધારો:** prior immutable version delete/overwrite નહીં; current pointer/state change અથવા નવી reactivation version સાથે actor, approval, reason, affected evidence revision અને audit atomically નોંધવા. જૂનો version પાછો લાવતાં current contradictory evidence અને policy ફરી ચકાસવા; reactivation આપમેળે verified નહીં. Backup/restore production operation માટે અલગ approval; intervening records erase ન થાય.
- **અન્ય અસર:** Master correction; Contracts correction events; Safety; Roadmap P1/P6; Testing.
- **Tests/acceptance:** interrupted transaction all-or-nothing; concurrent new evidence reactivation રોકે; previous versions/audit accessible; temporary-copy restore integrity અને no silent loss.
- **Approval:** YES. **Work:** documentation; future code/schema, backup/restore અને production operation અલગ approval.

### M09 — Risk Register Completeness — MEDIUM

- **સમસ્યા:** grounding, approval binding અને telemetry resync સહિતના audit risks registerમાં પૂરતા સ્પષ્ટ નથી.
- **Lock:** ભાગ 11–13 safety/testing અને decision history.
- **મુખ્ય document/section:** [FINAL_RISK_REGISTER.md](FINAL_RISK_REGISTER.md), risk table અને `માનવીના નિર્ણયો`.
- **ચોક્કસ સુધારો:** H01–H07/M01–M08 માટે risk ID, cause, impact, current status, mitigation, owner, verification evidence, residual risk અને decision/approval gate ઉમેરવો. Previous risks અને history ન કાઢવાં.
- **અન્ય અસર:** બધા નવ draftsમાં referenced risks; Roadmap, Testing અને Reconciliation.
- **Tests/acceptance:** document reviewમાં 16 issue IDs mapped; unresolved risksને closed તરીકે નહીં; mitigation/owner/approval missing હોય તો open.
- **Approval:** YES. **Work:** documentation-only proposed; કોઈ future implementation આપમેળે મંજૂર નહીં.

## 3. Document-by-Document Change Map

| દસ્તાવેજ | Proposed changes / issue IDs |
|---|---|
| [FINAL_MASTER_ARCHITECTURE.md](FINAL_MASTER_ARCHITECTURE.md) | Text understanding, source priority, formula, research limits: H01, M02, M06 |
| [FINAL_MODULE_DEPENDENCIES.md](FINAL_MODULE_DEPENDENCIES.md) | Ownership/import direction, speech, goals: H01, M03–M05 |
| [FINAL_DATA_FLOW.md](FINAL_DATA_FLOW.md) | Annotation, actual execution, body provenance, failure: H01–H04, H06 |
| [FINAL_CONTRACTS_AND_EVENTS.md](FINAL_CONTRACTS_AND_EVENTS.md) | State/receipt/sequence/result contracts: H01–H06, M01, M04 |
| [FINAL_DATABASE_EVOLUTION_PLAN.md](FINAL_DATABASE_EVOLUTION_PLAN.md) | Atomic invalidation, body, lineage, rollback: H03, H04, M01, M07, M08 |
| [FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) | Authenticated approval, interim gates, consent: H02–H05, M03 |
| [FINAL_3D_BRAIN_UI_ARCHITECTURE.md](FINAL_3D_BRAIN_UI_ARCHITECTURE.md) | Annotated input, event recovery, truthful state: H01, H05, H06, M03 |
| [FINAL_DEVELOPMENT_ROADMAP.md](FINAL_DEVELOPMENT_ROADMAP.md) | Prerequisites, approval gates, parallel U0/U1: all H issues, M04–M08 |
| [FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md) | All issue-specific tests, retention and regression: H01–H07, M01–M08 |
| [FINAL_RISK_REGISTER.md](FINAL_RISK_REGISTER.md) | All findings, ownership, residual risk: M09 and H01–H07/M01–M08 |

`RESEARCH_RECONCILIATION.md` અને જૂનો `testing/TESTING_PLAN.md` આ taskમાં બદલાયેલા નથી; ભવિષ્યમાં cross-document drift સુધારવા માટે તેમને edit કરવાની અલગ human approval જરૂરી.

## 4. Cross-Document Dependency Map

```text
Lock + human decisions
  ├─ H01 structured input ─→ claim / provenance contracts ─→ reasoning / curiosity
  ├─ M01 states + M07 evidence ─→ H03 atomic verification ─→ M08 reactivation
  ├─ H04 body provenance ─→ body contract / approved migration
  ├─ H05 approval ─→ H02 experiment / future Body execution
  ├─ H06 event sequence ─→ U1 UI actual state / resync
  └─ H07 benchmark + M06 formula calibration ─→ retention evaluation

M05 interface ownership applies to every branch.
M02 curriculum, M03 consent/silence and M04 goals depend on shared contracts/safety.
M09 records all branches, unresolved decisions and residual risk.
```

Arrows are data/prerequisite relationships, not permission to create circular code imports. P0/P1/U1 execution cannot proceed merely because this map exists.

## 5. Open Human Decisions

આ દરેક માટે અંતિમ નિર્ણય Human Ownerનો છે; નીચેના recommendations મંજૂરી નથી.

| નિર્ણય | વિકલ્પો અને લાભ/જોખમ | Technical recommendation |
|---|---|---|
| Routine persistent DB writes | દરેક write અલગ approval: વધુ control, વધુ friction; અથવા માનવી-મંજૂર bounded session scope: સરળ, scope/revocation ભૂલનું જોખમ. | Lock ambiguity ઉકેલાય ત્યાં સુધી દરેક persistent write માટે explicit approval; session scope માત્ર Lock-સુસંગત human decision પછી. |
| Verified Knowledge minimum evidence | Fixed minimum: સરળ, domain માટે ખોટું હોઈ શકે; domain-specific reviewed policy: વધુ અર્થપૂર્ણ, વધુ review cost. | એક observation ક્યારેય પૂરતો નહીં; current two-group guardને sufficient ન ગણવું; domain-specific human-reviewed criteria પહેલાં promotion disabled. |
| Independence અને source trust | Self-declared labels: સરળ પણ copy/source dependence ચૂકી શકે; lineage + human review: મજબૂત પરંતુ ખર્ચાળ. | Lineage, conflicts અને unknown status સાથે human review; identity પરથી truth નહીં. |
| `body_id` migration | Reject non-null until migration: safe પણ body use મર્યાદિત; approved versioned migration: provenance મળે, backup/migration risk. | શરૂઆતમાં reject; schema/backup/copy tests પછી અલગ migration approval. |
| Retention dataset/scoring | Synthetic controlled tasks: reproducible પણ narrow; human-curated real tasks: relevant પણ labeling/privacy risk. | Fixed held-out mixed benchmark, approved per-task/aggregate rule અને leakage checks; actual dataset/scoring માનવી પસંદ કરે. |
| External models/tools | No external models/tools: offline simplicity; separately approved local supporting tool: વધુ capability પણ provenance/dependency risk; external service: privacy/network અને Lock conflict risk. | Core માટે external AI API keys નહીં અને pretrained model main Brain નહીં; અન્ય tool/service માટે Lock-સુસંગત અલગ approval, કોઈ exception આપમેળે નહીં. |
| UI bridge/server/dependencies/WAL | Local offline packages/loopback bridge: usability, પણ local attack surface; no server: safer, live UI blocked. WAL support: concurrency benefit, sidecar/read-only risk; WAL reject: simpler but limited. | Approval સુધી no server/install; bridge માટે auth/origin review અને WAL માટે verified protocol અથવા fail closed. |
| N/E/U/D calibration | ZIPનું 0–10 proposal: શરૂઆત સરળ, subjective factors ambiguous; alternate validated scales: measurable બની શકે, comparison cost. | મૂળ formula યથાવત્; ચારેય definitions/ranges/tests human approve કરે તે પહેલાં score-based learning/forgetting નહીં. |

## 6. Proposed Correction Sequence

1. **Human decision gate:** Lock/write ambiguity, evidence policy અને approval trust model પર નિર્ણય; કોઈ implementation નહીં.
2. **Documentation pass A:** H03/H04/H05 અને M01/M07/M08 — integrity, body provenance, state/approval contracts અને interim fail-closed gates.
3. **Documentation pass B:** H01/H02 અને M02/M03/M04/M05 — structured understanding, real experiment boundary, goals, consent અને dependency ownership.
4. **Documentation pass C:** H06/H07/M06/M09 — event resync, benchmark, formula validation અને complete risk register; બધા સંબંધિત drafts સમાન રીતે સુધારવા.
5. **Independent documentation review:** બધા 16 IDs, Lock references, cross-document paths, phase prerequisites અને unresolved decisions તપાસવા. Human approval વગર final status નહીં.
6. **Future development only after separate approval:** integrity/safety prerequisites પહેલાં; Core integration અને UI shell સમાંતર માત્ર મંજૂર scopesમાં. UI live telemetry bridge, server, DB migration અને production use દરેકના અલગ gates.

H03/M01/M07/M08 evidence/knowledge contractsને બદલે છે; તેથી verification, UI inspection અને tests બદલાશે. H04થી observation contracts, persistence અને UI provenance બદલાશે. H05થી experiment, body, UI command અને audit બદલાશે. H06થી Core events, bridge, UI state અને tests બદલાશે. H07/M06થી roadmap, benchmark અને completion criteria બદલાશે.

## 7. Overall Acceptance Criteria

- તમામ 16 findings માટે document/section, correction, dependency, test, severity અને approval status traceable.
- Lockના તમામ knowledge stages, learning priority, silence, consent, goals અને strict `>95%` targetનો સંપૂર્ણ mapping; unsupported assumptions સ્પષ્ટ.
- Promotion fail-closed, atomic evidence revision/invalidation, all-path body preservation/rejection અને history-preserving rollbackનું approved design.
- Human approval identity/action/policy binding, expiry/revocation/replay અને execution-time recheckનું reviewed threat model.
- Experiment plan અને actual execution/result અલગ; state/error cases explicit.
- Telemetry sequence/checkpoint, stale/unknown recovery અને no-event ≠ IDLE testable.
- Benchmark pre-registration, task/scoring/zero-baseline/leakage decisions human-approved.
- 51-test baseline future regressionમાં જળવાય; test counts capabilityનો પુરાવો ન ગણાય.
- બધા drafts status/approval boundaries consistent; independent review અને Human Owner approval પહેલાં `FINAL APPROVED` નહીં.

## 8. Future Code/Database Approval Boundaries

આ blueprint **કોઈ** code change, database initialization/write/migration, test execution, server/application, external install/download, device/network access અથવા production operation મંજૂર કરતું નથી. Future temporary SQLite tests માટે ચોક્કસ approved scope જરૂરી; production DB અને test DB અલગ. Schema migration પહેલાં approved design, backup અને restore test; production migration/restore માટે નવી explicit મંજૂરી. Safety-policy, identity/permission mechanism અને physical action માટે અલગ મંજૂરી.

## 9. Remaining Risks

- Existing direct store promotion અને `body_id` behavior માટે અહીં કોઈ runtime test થયો નથી; current execution/guard status **NOT VERIFIABLE** beyond documented prior audit.
- SQLite single-transaction guarantees external device side effects અથવા disconnected UI caches સુધી આપમેળે વિસ્તરતી નથી.
- WAL mode અને concurrent journal changesની safe read-only policy હજી અનિશ્ચિત.
- Authenticated local actor OS compromise અથવા device takeover સામે universal protection આપતો નથી; threat model જરૂરી.
- Annotated claims, group labels અને high scores પોતે truth અથવા independence સાબિત કરતાં નથી.
- Benchmark overfitting, small  samples અને cross-context data leakage >95% targetના ખોટા દાવા પેદા કરી શકે.
- New 3D model/tool availability, licensing અને hardware performance હજી **NOT VERIFIED**; no fake activity.

## 10. Final Recommendation

Blueprintને **DRAFT / NOT APPROVED** જ રાખો. Human Ownerએ Section 5ના નિર્ણયો અને documentation correction scope પર સ્પષ્ટ નિર્ણય આપ્યા પછી જ દસ drafts સુધારવાની પ્રક્રિયા શરૂ કરવી. Independent re-audit અને માનવીની મંજૂરી પહેલાં final architecture, implementation અથવા operational approval જાહેર ન કરવું.
