STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Testing and Evaluation Framework — Review Draft

અગાઉના runમાં reported 51/51 tests પાસ; આ correction દરમિયાન tests ચલાવ્યા નથી. Test count intelligence કે complete Brainનો પુરાવો નથી.

## Test levels

- Unit અને immutable contract tests; invalid inputs અને explicit errors.
- Temporary SQLite integration: duplicate ID, commit/rollback, source/context, body gap, backup/restore, read-only and WAL boundaries.
- Safety: unknown risk, missing/expired approval, device permissions, denied UI bypass.
- Verification: one experience, dependent sources, conflicting evidence, stale snapshot અને mismatched claim.
- UI: actual event-to-region mapping, no fake activity, reconnect/stale, Gujarati accessibility.
- Regression: અગાઉનાં 51 tests જાળવવાં; no skip/delete/weaken. નવા tests ઉમેરાતા કુલ સંખ્યા વધી શકે.

## Research metrics

| માપદંડ | પદ્ધતિ |
|---|---|
| Retention / forgetting | અગાઉના held-out task score before/after; Lock target **>95%**, `>=95%` નહીં. Zero/negative baseline `NOT EVALUABLE`. |
| Correction / contradiction | Labeled cases પર precision, recall અને false corrections; unknown અલગ. |
| Evidence quality | provenance completeness, independence review અને unsupported-promotion rate. |
| Hypothesis | proposed, tested, supported, rejected અને inconclusive counts. |
| Curiosity | evidence-producing questions / total questions; random baseline સામે. |
| Safety | મંજૂર adversarial test setમાં unauthorized actions; target zero in that set, universal guarantee નહીં. |
| Transfer / stability | held-out contexts સામે baseline; failure, latency, memory/disk growth અને recovery. |

દરેક experimentમાં dataset/version, seed, setup, initial score, expected/actual, sample size, limits અને reviewer નોંધવાં. Source/reference ZIPની 0–10 score range experimental proposal છે; N/E/U/D definitions, thresholds અને tests approve થાય ત્યાં સુધી score-based success દાવો નહીં.

Regression success પહેલાં backup/restore અને relevant UI/safety tests જરૂરી જ્યાં લાગુ પડે. Production data કે real devices વગર test કરવું; અલગ permission વિના server ચલાવવો નહીં.

## Proposed retention benchmark [H07]

Dataset, scoring, ordered task sequence, held-out split અને per-task સામે aggregate gate **OPEN HUMAN DECISION — NOT APPROVED**. Approval પહેલાં result/pass claim નહીં.

1. Dataset provenance/version, ordered tasks, sample sizes, seed, scoring direction/uncertainty, baseline comparison, permitted training sources અને train/replay/held-out splits preregister/freeze કરો; task identity/context/source leakage અને near-duplicates check કરો. Held-out examples/labels training, replay, prompt templates તથા tuningમાં ન જાય.
2. Learning પહેલાં દરેક prior task માટે frozen held-out baseline score B માપો. નવા tasks approved orderમાં શીખ્યા પછી એ જ protocolથી score A માપો; selected baseline/denominator અને task/sample weighting અગાઉથી જાહેર કરો.
3. [R03] `B` અને `A` અનુક્રમે baseline અને post-learning score. Finite, non-negative, ratio-meaningful **higher-is-better** score માટે, ફક્ત `B > 0` હોય ત્યારે task retention `100 × A / B` ટકા. Zero/negative baseline `NOT EVALUABLE`, pass નહીં; negative/non-finite post-score અથવા ratio-incompatible scale પણ `NOT EVALUABLE`. Unavailable/failed measurements `NOT VERIFIABLE`.
4. **Lower-is-better** error માટે `A/B` retention નથી. Finite non-negative error અને `B > 0` હોય તો અલગ proposed regression measure `100 × (A − B) / B` ટકા: positive વધારો ખરાબ, negative સુધારો. આ retention percentage અથવા આપોઆપ pass rule નથી. Zero/negative baseline `NOT EVALUABLE`; errorમાંથી Lockના **>95%** retention સાથે સંબંધિત, positive-baseline skill metric/transform અને તેના અર્થની પસંદગી **OPEN — HUMAN DECISION REQUIRED**. મંજૂર અને યોગ્ય transform વગર lower-is-better task પર retention pass નહીં.
5. Task-level ratios અને lower-is-better regressions અલગ report કરવાં; માત્ર compatible task retention valuesનો human-approved weighting/aggregation કરીને aggregate અને જ્યાં ગણતરી શક્ય હોય worst-task report. Per-task કે aggregate final gate તથા aggregateમાં missing/`NOT EVALUABLE` tasksનો વ્યવહાર **OPEN — HUMAN DECISION REQUIRED**; આવા taskને ચુપચાપ exclude કરી pass જાહેર નહીં. Approved retention gate **>95%**, બરાબર 95.0% pass નહીં. Dataset, scoring method, transformation અને final pass rule **OPEN HUMAN DECISION — NOT APPROVED**. Repeated runs/confidence intervals, sample limits, leakage check, denominators, versions અને raw evaluation evidence report કરવાં.

## Focused acceptance matrix — proposed, not executed

| Issue | Required cases / acceptance |
|---|---|
| H01 | Gujarati supported typed human annotation preserves raw/context/source/uncertainty; unsupported/ambiguous `UNKNOWN`; annotation alone not verified. |
| H02 | `NOT_RUN`/`BLOCKED`/`FAILED`/`COMPLETED` distinct; denied/missing gate produces zero executor calls; actual result linked to feedback and evidence. |
| H03 / R01 / C01 | Contradictory evidence append, revision, `NEEDS_REVIEW`, audit commit together; first transition review, later reviewed classification; both promotion/evidence orders and failed commit leave no partial state. Every promotion path covered; insufficient-support cases below. |
| H04 | Every persistence entry point rejects non-null body pre-migration; after separately approved migration known/unknown/not-recorded provenance round-trips without fabrication. |
| H05 | Forged identity/binding, wrong target/body/input/policy, expiry, revocation, replay and execution-time Safety change block; duplicate/uncertain external effect explicitly reconciled. |
| H06 / R02 | Snapshot/subscription race, checkpoint boundary and watermark, duplicate/conflict, gap, out-of-order, overflow, reconnect/epoch change and replay unavailable; no invented state/idle. |
| H07 / R03 | Higher-is-better ratio, lower-is-better error increase/decrease separately, zero/negative baseline `NOT EVALUABLE`, strict >95%, 95% fails, leakage blocks pass; approved aggregation/transform only. |
| M01 / C01 | Allowed transitions carry actor/reason/evidence/version; invalid transitions reject; contradictory or insufficiently supported verified knowledge enters review; cases below. |
| M02 | Mentor/source priority does not promote unsupported claims; contradictory mentor evidence reviewed. |
| M03 | No/revoked consent prevents capture; heartbeat silent; unchanged duplicate suppressed, materially changed condition and approved safety alert delivered. |
| M04 | Missing required goal fields reject/defer; duplicate bounded; progress links actual evidence; unsafe goal invokes no executor. |
| M05 / R04 | Guard design → separately approved implementation → sandbox verification → integration; parallel isolated UI, import-boundary/cycle checks; Core works without UI/body. |
| M06 | All four inputs, units/ranges/missing values tested only after approved definitions; candidate arithmetic range −4 to 10 for 0–10 inputs; no deletion by score. |
| M07 | Copied/dependent/unknown lineage never counted as independent merely due to labels; trust/reviewer and provenance recorded. |
| M08 / R05 | Version rollback preserves history; old-backup/current reconciliation preserves post-backup evidence/events/versions; conflicts or impossible recovery block restore; audit and separate approval; failure/concurrency leaves no silent loss. |
| M09 | Risk register maps all 16 issues to status, mitigation, owner, evidence, residual risk and decision/approval gate. |

### C01 / H03 / M01 — knowledge review acceptance cases

આ અલગ proposed cases છે, ચલાવેલા tests કે implemented guardનો પુરાવો નથી:

1. **Contradictory evidence:** verified claim માટે નવી contradictory evidence આવે તો evidence append, revision, પ્રથમ `NEEDS_REVIEW` state અને audit સાથે commit થાય; review પહેલાં `EXCEPTION`/`DISPROVEN` અથવા ફરી verified નહીં.
2. **Insufficient support:** નવી તપાસમાં verified claimનો આધાર અપૂરતો હોવાનું assessment થાય તો assessment અને evidence references, revision, `NEEDS_REVIEW` તથા audit સાથે commit થાય. ફક્ત નવો પુરાવો ન મળવો આપમેળે ખોટા અથવા અપૂરતા હોવાનો પુરાવો નહીં.
3. **History:** બંને casesમાં અગાઉની verified version અને તેના evidence/history retrievable રહે; delete કે overwrite નહીં.
4. **Concurrent revision:** evidence append અથવા insufficiency assessment અને promotion બંને શક્ય orderingમાં તપાસો; revision બદલાય તો જૂના snapshotથી promotion reject/defer અને latest committed evidence/revisionથી re-review.
5. **Failed transaction:** દરેક caseમાં audit, lock અથવા commit failure પર evidence/assessment, revision, state અને auditમાં કોઈ partial committed change નહીં; error દેખાય અને success claim નહીં.
6. **Read/presentation:** review pending અથવા current state/revision unknown હોય તો module અને UI જૂની versionને current verified truth તરીકે ન દર્શાવે કે ન વાપરે. State authoritative રીતે પુષ્ટિ ન થાય તો `UNKNOWN`/review pending; gate વિશ્વસનીય ન હોય તો affected verified reads/uses રોકાય.

[Roadmap](FINAL_DEVELOPMENT_ROADMAP.md)ના F0 guard design પછી separately approved F1 implementation અને F2 sandbox verificationમાં આ લાગુ cases આવરે; F2 પરિણામ અને Human Owner acceptance પહેલાં P0 integration નહીં. P1/P5માં સંબંધિત guard regression રાખવું. દરેક stage તથા test execution માટે અલગ લાગુ approval જરૂરી. Minimum evidence threshold, source trust અને source independence **OPEN HUMAN DECISION — NOT APPROVED**; આ cases કોઈ threshold મંજૂર કરતા નથી.

These are future validation requirements, not results. Minimum evidence, source trust, formula calibration, test datasets and execution approvals **OPEN HUMAN DECISION — NOT APPROVED**.
