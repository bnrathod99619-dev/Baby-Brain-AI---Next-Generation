STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Contracts and Events — Review Draft

નીચેના contracts લક્ષ્ય design છે; હાલના દરેક module પાસે આવા events નથી.

## Event envelope

`event_id`, `event_type`, `schema_version`, UTC timestamp, `source_module`, `correlation_id`, optional `observation_id`, `body_id`, provenance reference, actual status, reason અને validated minimal payload. Unknown values `null` સાથે reason; raw private text default telemetryમાં નહીં.

Events immutable; IDs unique; version compatibility અને old/new fixture tests જરૂરી. [H06, R02] Core-origin `stream_id`, `epoch_id` અને તે scopeમાં committed events માટે contiguous `sequence`; snapshotમાં તે જ stream/epochનો consistent `checkpoint_sequence`. ફક્ત monotonic ordering gap detection માટે પૂરતું નથી. Clock time એકલું ordering/concurrency proof નથી. Durable sequence/outbox અને WAL **OPEN HUMAN DECISION — NOT APPROVED**; in-memory stream crash પછી completenessનો દાવો નહીં.

## Module contracts

| Module | Input → output | Event family |
|---|---|---|
| Perception / attention | input + provenance → observation, quality, novelty | processed, attention evaluated |
| Curiosity / reasoning | evidence/gap → question, inference | question/inference proposed |
| Hypothesis / experiment | claim → predictions, plan, outcome | hypothesis/experiment proposed/completed |
| Verification / learning | evidence revision → decision/proposal | verification decided, knowledge proposed/promoted |
| Correction / consolidation | mismatch/snapshot → proposal | correction/consolidation proposed |
| Goals / Body | gap/request → plan, decision, feedback | goal proposed, action denied/deferred/completed |
| Safety | action + policy → allow/deny/defer | safety decision |

દરેક outputમાં source/context, evidence references, version અને failure reason લાગુ પડે ત્યાં જરૂરી. Output તરીકે proposal હોય તો completed execution કે verified truth દર્શાવવી નહીં.

## Typed contracts [H01, H02, M04]

- **Claim:** bounded domain/schema, observation ID, original source reference, context, human annotator/producer, timestamp અને uncertainty. Unsupported text `UNKNOWN`/`NEEDS_ANNOTATION`; annotation fact verification નથી. Domain/vocabulary **OPEN HUMAN DECISION — NOT APPROVED**.
- **Experiment plan/result:** `plan_id`, `execution_id` જ્યાં ફાળવાયો હોય, environment/version, input, start/end જ્યાં લાગુ, actual outcome/error, provenance અને approval references. `NOT_RUN`, `BLOCKED`, `FAILED`, `COMPLETED` અલગ; not-run/blocked માટે actual result કે execution timestamps ઘડવા નહીં. `COMPLETED` truth નથી.
- **Goal:** goal ID, parent/hierarchy (main → development → task), gap/evidence refs, reason, priority, resources/capabilities, risk/uncertainty, plan, progress evidence, outcome, status અને timestamps. Unsafe `BLOCKED`, unknown `DEFERRED`; goal permission નથી.

## Knowledge transitions [C01, H03, M01, M07, M08] — proposed

નીચે દરેક rowમાં trigger, જરૂરી evidence અને validation guard આપ્યાં છે. **દરેક transition માટે** એકસરખી revision અને audit શરત: એ જ transaction/serialization boundaryમાં source recordની latest revision અને current state તથા જ્યાં લાગુ હોય ત્યાં claim/context, evidence/review revision, policy version અને approval ફરી તપાસવાં; review snapshot જૂનો હોય અથવા guard અસ્પષ્ટ/નિષ્ફળ હોય તો reject/defer અને re-review. Successful transition સાથે actor, સમય, કારણ, from/to state, લાગુ claim/context, evidence/assessment references, policy, અગાઉની/નવી version તથા revision અને validation outcomeનો audit record atomically નોંધવો. Failure સ્પષ્ટ કરવો; સફળ transitionનો દાવો નહીં. અગાઉનાં records અને versions immutable રહે.

| From → allowed next state | Trigger, required evidence અને validation guard |
|---|---|
| Raw experience → Observation | અર્થઘટન માટે અનુભવ; original source, context અને quality તપાસવાં; મૂળ record જાળવવો. |
| Observation → Hypothesis | સંભવિત સમજ સૂચવાય; typed claim, observation references અને assumptions જરૂરી; truth તરીકે રજૂ નહીં. |
| Hypothesis → Under investigation | તપાસ શરૂ થાય; testable question/prediction અને source links જરૂરી. |
| Under investigation → Verified | Verification review પૂર્ણ; current supporting **અને** opposing evidence, provenance, quality, relevance, context અને approved policyથી independence/contradiction તપાસવી; પૂરતા સમર્થન અને બધી guards વિના promotion નહીં. |
| Under investigation → Exception / Disproven | Documented reviewમાં યોગ્ય outcome; current evidence, claim/context અને approved criteriaથી સંબંધિત અપવાદ અથવા ખોટું સાબિત થવું આધારિત હોવું જરૂરી. |
| Verified → Needs review | નવી contradictory evidence **અથવા નવી તપાસમાં અગાઉના claimને ટેકો અપૂરતો હોવાનું documented assessment**; સંબંધિત evidence/assessment, કારણ અને current claim/context તપાસવાં. Contradiction append-only રાખવી; પહેલું state transition `NEEDS_REVIEW`, જૂની verified version અકબંધ. |
| Needs review → Under investigation | વધુ તપાસ જરૂરી; review reason, ઉપલબ્ધ evidence અને investigation plan જરૂરી; verified તરીકે રજૂ નહીં. |
| Needs review → Verified | Documented review પૂર્ણ; current supporting/opposing evidence અને approved policy વડે પૂરતો આધાર, provenance, quality, relevance, context તથા independence ફરી તપાસવી; automatic re-verification નહીં. |
| Needs review → Exception / Disproven | Documented review પૂર્ણ; current evidence અને approved criteriaથી સંબંધિત અપવાદ અથવા ખોટું સાબિત થવું આધારિત હોવું જરૂરી; અપૂરતો આધાર એકલો ખોટું સાબિત કરતો નથી. |
| Exception / Disproven → Needs review / Under investigation | નવી evidence અથવા documented reviewથી પુનઃતપાસ જરૂરી; evidence, reason અને context તપાસવાં; અગાઉની સ્થિતિ જાળવવી. |

Review અધૂરો હોય, outcome નક્કી કરવા પુરાવો/policy અપૂરતી હોય અથવા guard પૂરી ન થાય તો `NEEDS_REVIEW` જ રહે; તેનો નિર્ણય/કારણ auditમાં નોંધવો. કોઈ unlisted transition reject/defer. Evidenceની સંખ્યા એકલી પૂરતી નથી; relevance, provenance, quality અને context પણ જરૂરી છે. નવો પુરાવો ન મળવો એકલો જૂનું જ્ઞાન ખોટું કે અપૂરતું છે તેનો પુરાવો નથી. એક observationથી verification નહીં. Minimum evidence, source trust અને independence **OPEN HUMAN DECISION — NOT APPROVED**; મંજૂર policy અથવા જરૂરી independence અસ્પષ્ટ હોય તો verified promotion નહીં.

[C01, R01] Contradiction append અથવા insufficiency assessmentનું immutable record, affected claimની evidence/review revision, `VERIFIED → NEEDS_REVIEW` અને audit એક transactionમાં commit થાય; નિષ્ફળ transactionમાં partial change નહીં. Promotion તે જ boundaryમાં latest revision તથા બધાં ત્યાર સુધી committed supporting/opposing evidence અને assessment ફરી તપાસે; concurrent change પર stale snapshotથી promotion નહીં. વિગતો [database plan](FINAL_DATABASE_EVOLUTION_PLAN.md)માં.

Readers અને UI current state તથા revision authoritative consistent snapshotમાંથી તપાસે; `NEEDS_REVIEW` અથવા pending reviewને verified તરીકે રજૂ કે current truth તરીકે ઉપયોગ નહીં. Status/revision અથવા gateની વિશ્વસનીયતા અસ્પષ્ટ હોય તો `UNKNOWN`, અથવા review pending સ્પષ્ટ દર્શાવવું; `NEEDS_REVIEW` committed state હોવાનો દાવો માત્ર તે authoritative રીતે નિશ્ચિત હોય ત્યારે જ. જૂની verified cache નહીં. Review signalની જાણ થતાં atomic transition commit થાય ત્યાં સુધી સંબંધિત verified presentation/use અને promotion fail-closed રાખવાનો gate જરૂરી; gate વિશ્વસનીય ન હોય તો અસરગ્રસ્ત verified reads/uses રોકવા. આ તમામ target design છે; હાલ implemented હોવાનો દાવો નથી. Persistent write માટે લાગુ human approval boundary યથાવત્.

## Delivery અને audit

`OBSERVATION_ACCEPTED` તથા અન્ય persistent success commit પછી જ. Durable audit/outbox જરૂરી બને તો transaction સાથે design અને અલગ approval; in-memory telemetry પોતે durable audit નથી. Bounded queue overflow અથવા reconnect પર gap marker, read-only snapshot resync અને `STALE`/`UNAVAILABLE`; UI failureથી Core બંધ નહીં.

[H06] Duplicate IDs deduplicate; gap/out-of-order/epoch change અથવા freshness validity ખૂટે ત્યારે `STALE`, buffered events hold/discard, authorized consistent snapshot/checkpointથી resync અને checkpoint પછીના contiguous events જ apply; snapshot/stream consistency ન મળે તો `UNKNOWN`/`UNAVAILABLE`. Freshness threshold **OPEN HUMAN DECISION — NOT APPROVED**; અગાઉની સ્થિતિને અનંત સમય fresh નહીં ગણવી. `ACTIVE`/`IDLE`/`COMPLETED`/`FAILED` actual event અથવા authoritative snapshotથી જ; no event ≠ `IDLE`. `NOT_IMPLEMENTED` trusted capability manifest પરથી, અજ્ઞાત manifest → `UNKNOWN`. Transport heartbeat neural activity નથી.

### Snapshot-to-stream handoff [R02] — proposed

1. Coreનો authorized **read-only** consumer snapshot પહેલાં stream/epoch માટે bounded subscription સ્થાપે અને events buffer કરે. Core registration વખતે તે જ stream/epochનો committed checkpoint `S` જાહેર કરે; subscription `S` પછીના events આવરે. Snapshot atomically consistent state સાથે checkpoint `C ≥ S` આપે.
2. Core એ જ stream/epochમાં committed event order અને snapshot checkpointને coordinate કરે: `C` સુધીના બધા state changes snapshotમાં સમાવિષ્ટ અને ત્યારપછીના events subscription buffer અથવા authorized replayમાં ઉપલબ્ધ હોવા જોઈએ. Filtering માટે અલગ contiguous stream અથવા explicit sequence-preserving markers જરૂરી; aborted transactions sequence holes બનાવે નહીં.
3. Core-confirmed high-water mark `H ≥ C` સુધી `C+1 ... H` buffer/replayથી સતત મેળવો. Snapshot apply કર્યા પછી એ events ક્રમમાં apply કરી live subscription પર `H+1`થી ચાલુ રાખો; આ દરમિયાન subscription buffer ચાલુ રહે. `H` સુધી completeness ખાતરી થાય ત્યાં સુધી UI `STALE`/`UNKNOWN` રહે. Same ID, sequence અને content ધરાવતો duplicate ignore; ID/sequence/content conflict → `STALE` અને resync.
4. Gap, out-of-order event, overflow, epoch change અથવા missing replay પર `STALE`; અનુકૂળ consistent fresh snapshot અને નવી subscriptionથી પ્રક્રિયા ફરી શરૂ કરો. જરૂરી interval recover ન થાય અથવા snapshot/stream consistency સાબિત ન થાય તો `UNKNOWN`/`UNAVAILABLE`, ક્યારેય fabricated state નહીં. No event એટલે `IDLE` નહીં.

Buffer retention, replay/bridge mechanism, durability અને freshness **OPEN — HUMAN DECISION REQUIRED**; અનુક્રમની ખાતરી ઉપલબ્ધ ન હોય તો handoff સફળ ગણવો નહીં. આ target design છે; server, bridge અથવા replay implemented હોવાનો દાવો નથી.

Telemetry read path અને human-initiated experience command path અલગ. [H05] Proposed approval receipt: actor, canonical action/request hash, exact target/body, input digest, capability, policy version, scope, issue/expiry, nonce અને approval ID. Trusted approval service Coreથી અલગ; identity mechanism **OPEN HUMAN DECISION — NOT APPROVED**. Execution વખતે identity, revocation, expiry, nonce, target, policy/capability અને Safety ફરી તપાસવી. આ mechanism હાલ implemented નથી. Unknown event versionને reject/report કરવું.
