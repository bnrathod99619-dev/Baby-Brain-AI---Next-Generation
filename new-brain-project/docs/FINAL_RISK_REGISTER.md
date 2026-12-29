STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Risk Register — Review Draft

Risks પ્રસ્તાવિત mitigationsથી ઉકેલાયા હોવાનું માનવું નહીં.

| Risk | હાલની સ્થિતિ / mitigation |
|---|---|
| SQLite write authority | Lockમાં routine learning સામે explicit write approval ambiguity; explicit permission સુધી persistent writes નહીં. |
| Stale verification [C01, H03, M01] | Contradiction અથવા support અપૂરતું જણાય ત્યારે જૂનું verified status વપરાવાનો જોખમ; atomic review transition, revision recheck અને fail-closed readsનું design pending. |
| Independence | Declared labels authentication/independence સાબિત કરતાં નથી; lineage/review policy pending. |
| `body_id` loss | Direct Coordinator path હાલ preserve કરતો નથી; reject/integration fix અને separately approved migration pending. |
| WAL / concurrency | Current snapshot WAL reject કરે છે; concurrent journal-mode change તપાસાયેલ નથી. |
| Importance formula | ZIPના candidate definitions અને 0–10 range Lockના pre-implementation validation requirementને બદલતા નથી. |
| Forgetting | Score-based priority source history/verified knowledge delete ન કરે; backup અને separate approval. |
| Fake telemetry | Actual event IDs અને `NOT_IMPLEMENTED`/`STALE`; current coverage અધૂરી. |
| UI/server access | Local bridge પણ attack surface; origin/auth/consent અને server approval pending. |
| Body actions | Safety decision approval નથી; scope-bound human gate અને capability enforcement pending. |
| Reference age | ZIP planning-era status અને milestoneને current implementation અથવા permission માનવી નહીં. |
| Documentation drift | Supporting reconciliation/roadmap/testing documentsમાં જૂના દાવા; [reconciliation](RESEARCH_RECONCILIATION.md) જુઓ. |
| Test overclaim | 51 passing baseline સંપૂર્ણ learning, retention અથવા safetyનો પુરાવો નથી. |
| Hardware/assets | નવી GLB provenance, tool availability, licenses અને offline performance હજી અજ્ઞાત. |

## માનવીના નિર્ણયો

Persistent-write policy; evidence independence અને promotion criteria; `body_id` migration/backup; formula operational definitions/ranges; retention benchmark; model/tool/license; server/network permissions; WAL/concurrency policy. Documentation મંજૂરી એટલે implementation મંજૂરી નથી.

## Issue-by-issue traceability [M09]

દરેક row **OPEN — proposed mitigation only**; evidenceમાં linked draft requirement છે, successful implementation/testનો પુરાવો નહીં. Owner: **H** = Human Owner (policy/approval decision), **D** = future designated design/implementation owner (હાલ નિયુક્ત હોવાનું માનવું નહીં). દરેક future code/test/operation માટે લાગુ અલગ approval જરૂરી.

Severity: H01–H07 **HIGH**; M01–M09 **MEDIUM**. [Project Lock](../../PROJECT_LOCK_Gujarati_Master_v4.md) references: H01 ભાગ 3–4/નિયમ 6; H02 ભાગ 4, 7–8; H03 ભાગ 5–6/નિયમ 6; H04 ભાગ 1.2, 3/નિયમ 6; H05 ભાગ 8, 10; H06 નિયમ 7/ભાગ 13; H07 ભાગ 6.3; M01 ભાગ 5–6; M02 નિયમ 3; M03 નિયમ 9–10; M04 ભાગ 7; M05 નિયમ 5/ભાગ 11; M06 નિયમ 6; M07 નિયમ 3, 6; M08 ભાગ 6.1–6.2; M09 ભાગ 11–13. References guidance છે, નવી Lock policy નથી.

| Issue | Risk / proposed mitigation | Owner | Evidence reference | Residual risk / approval gate |
|---|---|---|---|---|
| H01 | Free text misread; bounded human annotation, unknown | H, D | [data flow](FINAL_DATA_FLOW.md) અનુભવ | domain/annotation accuracy unverified; vocabulary decision |
| H02 | Plan mistaken for execution; gate executor and record actual result | H, D | [safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) experiments | executor/isolation unimplemented; action approval |
| H03 / M01 / C01 | એક correction: contradiction **અથવા** insufficient support પર atomic revision/`NEEDS_REVIEW`; promotion અને verified reads fail-closed, history preserved | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md) stale-evidence અને [contracts](FINAL_CONTRACTS_AND_EVENTS.md) knowledge transitions | guards unimplemented; evidence/trust/independence policy તથા code/storage approval |
| H04 | Body provenance loss; reject all paths until approved migration | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md) body provenance | direct-path guard unimplemented; migration decision |
| H05 | Forged/replayed approval; independent bound receipt and recheck | H, D | [safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) trust boundary | identity/service unimplemented; auth decision |
| H06 | Missing events shown as activity/idle; epoch/sequence and snapshot recovery | H, D | [UI](FINAL_3D_BRAIN_UI_ARCHITECTURE.md) state recovery | event coverage/durability unknown; bridge/server decision |
| H07 | False retention pass; approved held-out protocol, strict >95% | H, D | [testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md) benchmark | dataset/scoring unknown; benchmark decision |
| M02 | Mentor identity mistaken as proof; source guidance not truth | H, D | [master](FINAL_MASTER_ARCHITECTURE.md) learning guidance | source trust undecided; trust policy decision |
| M03 | Unconsented sensor or repeated/hidden alerts; consent and output controls | H, D | [safety](FINAL_SAFETY_AND_APPROVAL_ARCHITECTURE.md) sensors | critical-alert policy unresolved; device/policy approval |
| M04 | Goal escalates permission; required fields, bounded plan and evidence | H, D | [contracts](FINAL_CONTRACTS_AND_EVENTS.md) typed contracts | goal system unimplemented; policy/code approval |
| M05 | Import cycle or Core coupled to UI/body; inward contracts and message loop | H, D | [dependencies](FINAL_MODULE_DEPENDENCIES.md) ownership | actual graph unverified; integration approval |
| M06 | Unvalidated scoring drives loss; define/measure all N/E/U/D, no automatic deletion | H, D | [master](FINAL_MASTER_ARCHITECTURE.md) formula | calibration unknown; formula decision |
| M07 | Copied sources counted independent; preserve lineage, assess reliability | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md) evidence/history | lineage/trust can remain unknown; independence decision |
| M08 | Rollback reactivates stale truth; preserve history and recheck atomically | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md) evidence/history | restore/rollback unverified; code/migration approval |
| M09 | Missing risk or gate; maintain traceability and independent audit | H, D | આ register અને [testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md) matrix | future changes can drift; human review |

## Re-audit risks [R01–R05]

દરેક risk **OPEN — proposed documentation controls only**, implementation/verification evidence નથી. H = Human Owner; D = future designated owner.

| ID / severity | Risk અને proposed control | Owner | Evidence / residual risk / gate |
|---|---|---|---|
| R01 HIGH | Contradictionથી direct classification અથવા promotion race; atomic append → `NEEDS_REVIEW` → review | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md) અને [transitions](FINAL_CONTRACTS_AND_EVENTS.md); guard unimplemented, policy/code approval |
| R02 HIGH | Snapshot/stream gap; subscribed buffer, checkpoint, watermark, replay અથવા stale/unknown | H, D | [contracts](FINAL_CONTRACTS_AND_EVENTS.md); bridge/replay unimplemented, architecture/operation approval |
| R03 HIGH | Wrong-direction ratio gives false pass; score-specific measurement and strict >95% | H, D | [testing](FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md); scoring/aggregation human decision |
| R04 MEDIUM | Guard prerequisite cycle; separately gated design → implementation → sandbox → integration | H, D | [roadmap](FINAL_DEVELOPMENT_ROADMAP.md); implementation and sandbox approval pending |
| R05 MEDIUM | Old restore loses later records; reconcile, preserve and audit before separately approved restore | H, D | [database](FINAL_DATABASE_EVOLUTION_PLAN.md); recovery capability unverified, restore approval |

Routine writes, minimum evidence, source trust/independence, body migration, retention benchmark/scoring, external models/tools, UI bridge/server/dependencies/WAL અને N/E/U/D calibration દરેક **OPEN HUMAN DECISION — NOT APPROVED**. Critical-alert suppression અને authentication/roles પણ **OPEN HUMAN DECISION — NOT APPROVED**. આ marker risk બંધ કરે છે એવો અર્થ નહીં.
