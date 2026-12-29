STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Module Dependencies — Review Draft

Lock સર્વોચ્ચ; નવી file, code અથવા database operation માટે અલગ માનવીય મંજૂરી જરૂરી.

| જવાબદારી | Input → output | આધાર | Safety boundary / completion પુરાવો |
|---|---|---|---|
| Coordinator | observation અને module results → cycle result | contracts, memory | commit failure પર success નહીં; integration tests |
| Innate / Safety | request + policy → allow/deny/defer | immutable policy | unknown fail closed; approvalનું સ્થાન નહીં લે |
| Perception / annotation [H01] | text + provenance + માનવીના bounded structured fields → observation/claim અથવા `UNKNOWN` | contracts, approved domain | annotation truth નથી; Unicode/provenance/unsupported tests |
| Attention | observation + snapshot → novelty/priority | perception, read-only memory | unknownને zero નહીં; deterministic tests |
| Working/Episodic Memory | context/experience → bounded context/record | memory contracts, source | write approval; provenance અને rollback tests |
| Curiosity | gap → question proposal | attention, memory comparison | duplicate/unsafe exploration ન ચાલે; trace tests |
| Reasoning/Hypothesis | premises/gap → inference અને alternatives | memory, contracts | unverified conclusionને fact નહીં; explanation tests |
| Experiment [H02] | hypothesis → plan; gated executor → actual result → feedback | safety, applicable approval, approved isolation | plan ચલાવાતો નથી; real-world execution માટે explicit approval |
| Verification/Learning | evidence snapshot → decision/update proposal | source lineage, transaction guard | contradiction/stale evidence પર promotion નહીં |
| Correction/Reflection | expected/actual → proposal/report | version history, tests | જૂની version અકબંધ; regression અને rollback |
| Consolidation | protected snapshot → replay proposals | backup, memory | deletion નહીં; retention tests |
| Goals/Planning [M04] | gap + evidence + resources → hierarchy, plan/progress/outcome | curiosity, safety | goal એટલે execution permission નહીં; unsafe blocked |
| Body interface | capability + approved request → feedback | safety, scoped human approval | unknown body/permission fail closed |
| Telemetry/UI | actual events/snapshot → visualization | Core event contracts | UI disconnectથી Core decision બદલાય નહીં |

Prediction, feedback, source-reliability assessment, resource regulation, sensor consent અને cross-context transfer આ જવાબદારીઓમાં સ્પષ્ટ રાખવાં; નવા નામ માટે અલગ file ફરજિયાત નથી. દરેક featureનું input, output, failure, provenance, event અને focused test પહેલાં નિર્ધારિત કરવું.

Curiosity/Reasoning સીધા body action ચલાવતા નથી; Memory એકલી truth નક્કી કરતી નથી; UI safety કે knowledge status ઘડતું નથી. [Master flow](FINAL_DATA_FLOW.md) અને [roadmap](FINAL_DEVELOPMENT_ROADMAP.md) જુઓ.

## Ownership અને import direction [M05]

Shared domain contracts/interface specificationsની માલિકી Core પાસે; concrete SQLite store, body adapters અને UI અલગ implementations છે. Core → contracts/storage interfaces; adapters/UI → Coreનાં public interfaces. Core UI અથવા body implementation import નહીં કરે. Coordinator typed messages દ્વારા Curiosity ↔ Reasoning feedback ચલાવે; mutual concrete imports નહીં. Loopનું resource/iteration bound અને failure status જોઈએ. હાલના actual import graphનું independent verification **NOT VERIFIABLE**.

Stage dependency [R04]: documentation/safety review → guard design → separately approved guard implementation → approved sandbox verification → P0 integration → Curiosity/Reasoning/Learning. UI design શરૂઆતથી સમાંતર; isolated shell અને live bridge માટે લાગુ અલગ approvals. [Roadmap](FINAL_DEVELOPMENT_ROADMAP.md)માં દરેક gate; guard હાલ implemented માનવો નહીં.

## Consent, silence અને source guidance [M02, M03]

Lockની mentor → nature → experience → study → expertise guidance curriculum/source consideration છે, proof નહીં; trust policy **OPEN HUMAN DECISION — NOT APPROVED**. Sensor capture consent-gated; local/offline speech future scope. Decisionમાં reason, event/context, last response અને state change; internal heartbeat silent અને unchanged warningનું પુનરાવર્તન નહીં. Critical-alert suppression policy **OPEN HUMAN DECISION — NOT APPROVED**; critical alert ચૂપચાપ suppress નહીં.
