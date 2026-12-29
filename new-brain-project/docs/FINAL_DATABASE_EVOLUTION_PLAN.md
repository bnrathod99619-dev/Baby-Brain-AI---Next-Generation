STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Database Evolution Plan — Review Draft

કોઈ database initialization, migration, write, restore કે production operationને આ દસ્તાવેજ મંજૂરી આપતો નથી.

## વર્તમાન આધાર

SQLite store caller-supplied path પર explicitly initialize થાય છે. Episodes, observations, sources, evidence, verification, knowledge versions અને audit માટે basic storage છે. Standalone attention read-only snapshot 10,000 rows સુધી છે અને WAL reject કરે છે; concurrent journal-mode ફેરફારની અસર હજી verified નથી.

હાલ observation schema `body_id` જાળવતું નથી. Current storeમાં બે declared independence groups અને verification-time contradiction check છે, પરંતુ labels authenticated નથી. પછી ઉમેરાયેલ contradictory evidence તથા caller-supplied અલગ claim સામે promotion સમયે સંપૂર્ણ recheck નથી. આ જોખમો ઉકેલાયા નથી.

## Target data અને invariants

- Source, original observation, context અને time; optional body identity તથા adapter version.
- Evidence lineage, independence assessment અને immutable evidence revision.
- Hypothesis, verification decision, knowledge version, exceptions અને supersession links.
- Experiment, correction, consolidation, goal, approval અને audit history.
- One experience verified knowledge નહીં; source labels એકલાં independence સાબિત કરતાં નથી.
- Knowledge/experience silently overwrite/delete નહીં; `NEEDS_REVIEW` અને new version વડે history જાળવવી.

## Stale-evidence mitigation

Promotion પહેલાં એક transactionમાં current evidence/review revision, supporting અને opposing evidence, hypothesis અને exact claim/context, policy version તથા verification snapshot સરખાવવાં. Revision બદલાય, contradiction unresolved હોય કે claim mismatch થાય તો reject/reverify. Late contradiction અથવા નવી તપાસમાં અગાઉના support અપૂરતા હોવાનું assessment મળે તો prior version રાખીને current state `NEEDS_REVIEW` બનાવવું; readersએ જૂનું status તાજું verified તરીકે રજૂ કે current truth તરીકે ઉપયોગ ન કરવું. માત્ર નવો પુરાવો ન મળવો એટલે જૂનું જ્ઞાન આપમેળે ખોટું કે અપૂરતું નહીં. આ target design છે, વર્તમાન guarantee નહીં.

### Interim gate અને atomicity [H03, M01]

Existing store, adapter સહિત દરેક promotion entry point પર approved correction ઉપલબ્ધ ન થાય ત્યાં સુધી promotion disabled/rejected રાખવાનો interim fail-closed gate પ્રસ્તાવિત છે; **હાલ implemented અથવા enforced નથી**. હાલના gapને લીધે promotion વાપરવાની ભલામણ નથી; gate implementation માટે અલગ approval જરૂરી.

Future design [R01]માં એક SQLite write transactionમાં નવી contradictory evidence append-only રીતે ઉમેરવી, affected claimની revision વધારવી, current `VERIFIED`નો પ્રથમ transition `NEEDS_REVIEW` કરવો અને audit તથા જ્યાં approved હોય transactional outbox નોંધવો. આ ક્રમ transactionની અંદર છે; evidence અલગથી commit થતી નથી. Commit થાય ત્યારે બધા ફેરફારો સાથે દેખાય; lock timeout, audit અથવા commit failure પર બધું rollback/error, partial state નહીં. અગાઉની verified version immutable રહે; પછીના documented reviewથી જ `EXCEPTION`/`DISPROVEN` નક્કી થઈ શકે.

[C01, H03, M01] નવી તપાસ existing evidenceને અપૂરતું ઠરાવે તો પણ assessment, તેની evidence references અને કારણ immutable record તરીકે ઉમેરવાં; નવી evidence હોય તો તે પણ append કરવી. એ જ transactionમાં affected evidence/review revision વધારી current `VERIFIED → NEEDS_REVIEW` અને audit નોંધવાં. Evidence count એકલું પૂરતું નથી: relevance, provenance, quality અને contextનું મૂલ્યાંકન પણ જરૂરી. Minimum threshold તથા source trust/independence **OPEN HUMAN DECISION — NOT APPROVED**.

Promotion, evidence append અને insufficiency assessment એ જ serialization/revision boundary વાપરે. Promotion transaction latest revision, exact claim/context, policy, verification snapshot અને ત્યાર સુધી committed તમામ નવા supporting/opposing evidence તથા assessments recheck કરે; concurrent revision change, mismatch અથવા unresolved review પર reject/reverify, silent retry નહીં. જો contradiction commit પહેલાં promotion થાય તો પછીનો evidence commit તે verified stateને તરત `NEEDS_REVIEW` કરે; evidence પહેલાં commit થાય તો stale promotion અટકે. Insufficiency assessment માટે પણ બંને orderingમાં એ જ નિયમ. Failed evidence/assessment transaction accepted/persisted હોવાનો દાવો નહીં; error દેખાડવો.

Review signalની જાણથી atomic transition commit થાય ત્યાં સુધી affected verified presentation/use અને promotion રોકવાનો fail-closed gate જરૂરી; transaction અથવા gate ઉપલબ્ધ ન હોય તો error તથા `UNKNOWN` અથવા review pending, અને gate વિશ્વસનીય ન હોય તો અસરગ્રસ્ત verified reads/uses બંધ. `NEEDS_REVIEW` committed state હોવાનો દાવો ફક્ત authoritative confirmation પછી. Readers current version/state/revision consistent snapshotમાં તપાસે; stale કે unconfirmed cache verified નથી. Review પછી approved policy અને current evidenceથી જ outcome નક્કી થાય; prior version delete/overwrite નહીં. Proposed transition table [contracts](FINAL_CONTRACTS_AND_EVENTS.md)માં; અજાણ transition reject/defer. Storage, isolation અને concurrencyની actual guarantees **NOT VERIFIABLE**. આ design કોઈ persistent writeને મંજૂરી આપતું નથી; Lockની write-policy ambiguity અને explicit permission boundary યથાવત્.

### Evidence અને history [M07, M08]

Evidenceમાં original source, producer, acquisition method/time/context, derivation/copy lineage, conflicts, observation અને version references, reliability assessment તથા reviewer/uncertainty રાખવી. જુદા source/group labels સ્વતંત્રતાનો પુરાવો નથી; shared-origin, copy કે repeated observation independent corroboration નહીં; missing lineage `UNKNOWN`, unsupported promotion નહીં. Minimum evidence, independence અને source trust **OPEN HUMAN DECISION — NOT APPROVED**.

Rollback અગાઉનું record overwrite/delete કરતું નથી: નવી version/supersession entryમાં actor, reason, time, target version અને evidence references; current evidence revision, contradictions, policy અને લાગુ approval સાથે transactional recheck તથા audit. જૂની versionનું reactivation આપમેળે verified નથી; જરૂરી હોય `NEEDS_REVIEW`. Backup/restoreથી history બચાવવાનો દાવો tests પહેલાં નહીં.

### Backup restore અને version rollback [R05] — proposed

Version rollback હાલની historyમાં નવી version/state અને audit ઉમેરે; backup restore એ અલગ recovery operation છે, જે ઐતિહાસિક snapshotમાંથી data પુનઃસ્થાપિત કરે. જૂના backupથી production database સીધો overwrite નહીં.

Restore પહેલાં current databaseનું સુરક્ષિત backup, backup/current inventories અને integrity/provenance comparison તથા separately approved isolated copy પર reconciliation જરૂરી. Backup પછીના evidence, events, knowledge versions અને audit records સહિત intervening changes ઓળખી, જાળવી અને recover/merge કરવાની સમીક્ષિત યોજના બનાવવી; conflict/missing records પર recovery review અને human decision જરૂરી. Reconciliation શક્ય ન હોય, audit/history ઉપલબ્ધ ન હોય કે concurrent changes stable ન હોય તો `BLOCKED`/`NEEDS_REVIEW`; production restore નહીં. Reconciled candidate અને latest current state ફરી સરખાવી restore windowમાં intervening writes નિયંત્રિત કરવાં; approvalની scope બદલાય તો નવી approval.

દરેક restore request, comparison, approval, blocked/failed/completed outcome અને recovery decisions સુરક્ષિત audit trailમાં; restore પહેલાં audit record કરવું અને restoreથી ન ખોવાય તેવી audit continuity જાળવવી. Final cutover પહેલાં latest intervening records સહિત reconciliation ફરી ચકાસવું; સલામત cutover/audit continuity સાબિત ન થાય તો block. Production restore માટે અલગ explicit Human Owner approval, backup અને validated plan જરૂરી; આ દસ્તાવેજ કોઈ restore/migration અધિકૃત કરતો નથી. Recovery mechanism **OPEN — HUMAN DECISION REQUIRED**, implemented નથી.

### Body provenance [H04]

Migration પહેલાં **બધા** observation/persistence entry points પર non-null `body_id` reject કરવાનો proposed guard, કારણ કે હાલ schema તેને persist કરતું નથી; standalone perceptionનો guard direct Coordinator/storeને સુરક્ષિત કરતો નથી. આ cross-path guard હાલ implemented નથી. Future approved schemaમાં `KNOWN` સાથે body ID, `UNKNOWN` અને historical `NOT_RECORDED` અલગ રાખી adapter/version/source/context round-trip કરવું; historical body અનુમાન નહીં. Migration, backup અને schema **OPEN HUMAN DECISION — NOT APPROVED**.

## Migration gate

1. Human-approved schema અને write policy.
2. Backup તથા restore procedure; existing production data untouched.
3. Isolated temporary copy પર migration, integrity, foreign-key, rollback અને restore tests.
4. Results review; production migration/restore માટે નવી explicit મંજૂરી.
5. Unknown historical `body_id` null; કોઈ source/body ઘડવું નહીં.

Consolidation/forgetting પહેલાં backup અને safety check; record deletion માટે અલગ approval. Reference ZIPની score-based controlled forgetting માત્ર proposal છે, automatic deletion નહીં.

Goal history [M04]માં goal/parent IDs, reason, priority, resources, risk, plan, evidence-based progress, outcome, status અને timestamps માટે future schema વિચારવું; આ migration મંજૂરી નથી. Routine persistent-write policy અને WAL/journal choices **OPEN HUMAN DECISION — NOT APPROVED**. Temporary test database માત્ર અલગથી મંજૂર test scopeમાં; તે production approval નથી.
