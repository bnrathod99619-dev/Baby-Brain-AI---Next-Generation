# Project Vision and Safety

## 1. Vision

Baby Brain AI એક મર્યાદિત મૂળભૂત knowledge સાથે શરૂ થતો, અનુભવોથી શીખતો અને પુરાવાથી જ્ઞાન ચકાસતો modular Artificial Brain છે. તે:

- observation અને experience પસંદ કરે;
- unknown તથા inconsistency શોધે;
- curiosity-driven questions સૂચવે;
- hypotheses બનાવે;
- isolated Sandbox માં safe experiments ચલાવે;
- evidence સાથે propositions verify કરે;
- ભૂલ શોધી અને correction propose કરે;
- verified knowledgeના source અને history સાચવે;
- નવા સંદર્ભમાં limitation સાથે knowledge transfer કરે;
- એક અથવા ઘણા Body adapters સાથે future-compatible રહે.

## 2. Absolute Constraints

1. બહારની AI API અથવા API key Brain Core પર આવશ્યકity ન બને.
2. primary implementation local/offline રહે.
3. Core safety rules Brain learning દ્વારા બદલાઈ, weaken અથવા bypass ન થઈ શકે.
4. કોઈ living being, person, property, computer system અથવા physical toolને harm પહોંચાડતી action નહીં.
5. dangerous action uncertainty અથવા permission absence વખતે stop થશે.
6. camera, microphone, GPS અથવા કોઈ sensor પહેલાં explicit privacy permission માગે.
7. production code, database, file system, UI અથવા external system માં Brain પોતે change નહીં કરે.
8. risky memory deletion/backups/restore Brain autonomously નહીં કરે.
9. external network interaction default restrictions હેઠળ જ permissible હોય.
10. heartbeat/internal cycles silent રહે અને warning/repeated answers unnecessarily બોલી નહીં.

## 3. Knowledge Stages

`raw_experience -> observation -> hypothesis -> under_investigation -> verified_knowledge -> exception -> disproven -> recheck_required`

દરેક stage change પર source, evidence IDs, timestamp, confidence, reason અને actor સાચવવાનો છે.

## 4. Learning Boundaries

Brain safe learning operations પોતાની રીતે કરી શકે:

- new experience record કરવું;
- hypothesis બનાવવા;
- observation compare કરવું;
- Sandbox experiment run કરવું;
- verified status propose કરવું;
- goal propose કરવું;
- memory consolidation propose કરવું;
- UI state reporting કરવું.

Human approval જરૂરી:

- Core architecture change;
- safety rule change;
- innate rule change;
- permission scope change;
- production database migration;
- bulk memory deletion;
- production code change;
- UI behavior change;
- server deployment;
- real-world body action.

## 5. Memory Importance

Future implementation માટે foundational formula:

`S = (0.35 × N) + (0.35 × E) + (0.30 × U) − (0.40 × D)`

નક્કી કરવું પડશે:

- N: novelty;
- E: evidence strength;
- U: utility;
- D: danger/uncertainty cost;
- normalization range;
- threshold;
- decay;
- minimum retention of verified knowledge;
- conflict resolution.

કોઈ formula ગણતરીનો presence alone memory correctness proof નથી.

## 6. Safety Governor

Safety Governor Central, Fail-safe gate છે:

- action classification;
- policy evaluation;
- permission check;
- body capability check;
- risk/sandbox check;
- human approval check;
- audit log generation;
- deny-by-default behavior.
