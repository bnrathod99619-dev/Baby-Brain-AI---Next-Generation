STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Data Flow — Review Draft

આ પ્રવાહ પ્રસ્તાવ છે; વર્તમાન Coreમાં પૂર્ણ loop કાર્યરત નથી.

## 1. Experience

Human text અથવા ભવિષ્યના મંજૂર Body input → consent/provenance validation → raw observation + NFC-normalized representation → quality → bounded memory snapshot સામે attention/novelty. Unknown context, unavailable store અથવા અધૂરો snapshot સ્પષ્ટ દેખાડવો.

[H01] Bounded typed claim ફક્ત માનવીના structured fields અથવા explicit annotationથી; તેમાં observation ID, raw/source reference, context, annotator/producer, timestamp, schema version અને uncertainty. Annotation assertion છે, verified fact નહીં. અસ્પષ્ટ/unsupported Gujarati input `UNKNOWN`/`NEEDS_ANNOTATION`; domain/vocabulary **OPEN HUMAN DECISION — NOT APPROVED**.

મંજૂર persistent write પહેલાં permission તપાસવી; SQLite transaction commit પછી જ `OBSERVATION_ACCEPTED`. Failure પર error; retryમાં હાલ duplicate-ID rejection જાળવવું. Perception અને attention હજી Coordinator સાથે જોડાયેલા નથી. [H04] Migration પહેલાં દરેક persistence entry point પર non-null `body_id` reject કરવાનો gate પ્રસ્તાવિત છે; હાલ અમલમાં છે એવો દાવો નહીં.

## 2. Research loop

```text
Observation + relevant memory → comparison → gap → question
      ↘                         ↘ reasoning ↔ hypotheses
                                   ↓
              experiment plan → safety → applicable approval
                                   ↓
                authorized executor → actual result → feedback
                                   ↓
       evidence + opposing evidence → verification
             ↓
     versioned learning proposal → correction / reflection
             ↓
     consolidation → goal proposal → next bounded question
```

પ્રવાહ જરૂર મુજબ પાછળ ફરી શકે. [H02] `NOT_RUN` ચલાવાયું નહીં; `BLOCKED` gate રોકે; `FAILED` execution શરૂ થઈ નિષ્ફળ; `COMPLETED` actual outcome નોંધાયો, truth સાબિત નહીં. Resultમાં plan/execution ID, environment/version, inputs, start/end, outcome/error, source અને approval references; feedback આ resultનું અર્થઘટન છે. Hypothesis અથવા repetition એ verified knowledge નથી. Missing evidence પર `INCONCLUSIVE`/`UNKNOWN`; unsafe execution રોકાય. Score, novelty અથવા curiosity safety override નથી.

## 3. Memory અને UI

Working context અસ્થાયી; episodic recordsમાં source/time/context; knowledge/evidence/version અલગ. Consolidation raw history delete નહીં કરે. `body_id` અજ્ઞાત હોય તો null; future approved migrationમાં `KNOWN`/`UNKNOWN`/`NOT_RECORDED` અલગ. [R01] નવી contradictory evidence append, revision, current `VERIFIED → NEEDS_REVIEW` અને audit એક transactionમાં; પછી documented reviewથી જ `EXCEPTION`/`DISPROVEN`. Promotion latest committed evidence/revision ફરી તપાસે; failure પર partial state નહીં. [R05] Version rollback અને reconciled backup restore અલગ; production overwrite નહીં. વિગતો [database plan](FINAL_DATABASE_EVOLUTION_PLAN.md)માં; આ controls હાલ implemented હોવાનો દાવો નહીં.

[C01, H03, M01] નવી તપાસમાં અગાઉના verified claimનો આધાર અપૂરતો જણાય તો assessment અને references, revision, `NEEDS_REVIEW` તથા audit એક transactionમાં; નવી evidence હોય તો તે પણ append-only. જૂની version અકબંધ; ફક્ત નવો પુરાવો ન મળવાથી claim ખોટો નથી. Review current evidenceની relevance, provenance, quality અને context તથા મંજૂર policy તપાસે; insufficient/unknown policy પર promotion નહીં. Minimum threshold અને source trust/independence **OPEN HUMAN DECISION — NOT APPROVED**. Concurrent evidence/assessment પછી જૂના snapshotથી promotion નહીં. Review pending અથવા state/revision અજ્ઞાત હોય તો module/UI જૂની versionને current verified truth તરીકે ન વાપરે: `NEEDS_REVIEW`/`UNKNOWN`, અને gate વિશ્વસનીય ન હોય તો અસરગ્રસ્ત verified reads/uses રોકવાં. વિગતવાર guards અને review outcomes [contracts](FINAL_CONTRACTS_AND_EVENTS.md)માં; આ proposed design છે, write approval નથી.

દરેક actual state transitionનું versioned event → bounded telemetry channel → UI snapshot/timeline. [R02] Read-only subscription પહેલાં, consistent snapshot checkpoint `C`, પછી buffered/replayed `C+1 ... H` અને live `H+1`; gap/out-of-order/epoch change પર `STALE`, જરૂરી replay અથવા snapshot ન મળે તો `STALE`/`UNKNOWN`/`UNAVAILABLE`. Event ન મળવો એટલે `IDLE` નહીં. સંપૂર્ણ handoff [contracts](FINAL_CONTRACTS_AND_EVENTS.md)માં. Persistent success commit પછી જ. UI બંધ થાય તો Core નિર્ણય બદલાય નહીં; બનાવટી neural activity નહીં.

## 4. Failures

Invalid input → explicit reject; read failure → error અથવા unknown; write failure → rollback/no accepted event; stale verification → reverify; Safety unavailable → deny/defer; disconnected UI → `UNAVAILABLE`. Errorને empty successful result તરીકે રજૂ ન કરવું.
