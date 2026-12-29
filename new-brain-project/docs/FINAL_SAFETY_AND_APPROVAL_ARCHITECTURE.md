STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final Safety and Approval Architecture — Review Draft

Project Lock સર્વોચ્ચ છે; કોઈ action કે permission આ દસ્તાવેજથી આપમેળે મંજૂર થતી નથી.

## અલગ જવાબદારીઓ

1. **Innate rules:** non-removable safety baseline; ordinary learning તે બદલતું નથી.
2. **Safety Governor:** request, risk અને capabilities પરથી allow/deny/defer નિર્ણય આપે.
3. **Human approval:** અધિકૃત વ્યક્તિ ચોક્કસ action, target, scope અને સમય માટે અલગ મંજૂરી આપે.
4. **Executor/Body adapter:** બંને જરૂરી gates અને capability limits પાસ થયા પછી જ action કરે; outcome નોંધે.

હાલ Governor decision-only છે; authenticated approval receipt અથવા real-world executor implemented નથી. `DEFER` મંજૂરી નથી. Unknown risk, unavailable gate, expired/replayed approval અથવા unknown body પર fail closed.

## Approval categories

- Development files, policy/permission changes અને નવી modules: human approval.
- Routine persistent SQLite write: Lockમાં bounded autonomy અને explicit-write approvalની wording વચ્ચે ambiguity; નિર્ણય સુધી explicit approval.
- Production database initialization, migration, restore, bulk change અથવા deletion: અલગ approval, backup અને audit.
- Server execution, external network/installation, microphone/camera/GPS અથવા physical device: scope-specific explicit approval.
- Simulation: isolation, resource/time limits અને applicable approval પહેલાં verify; simulation label એકલું safety proof નથી.

Temporary test database productionથી અલગ; testsના temporary writes મંજૂર test scopeમાં જ. UI command path સીધો Core, database કે body bypass નહીં કરે. Source privacy, consent, audit and event redaction અમલીકરણ પહેલાં નક્કી કરવાં.

## Approval trust boundary [H05]

Future trusted approval service human identity તથા authority ચકાસે; self-declared `approved=true`, UI flag, goal કે Safety `ALLOW` receipt નથી. Authentication method અને authorized roles **OPEN HUMAN DECISION — NOT APPROVED**. Tamper-resistant receiptમાં approver identity, unique approval ID/nonce, canonical action/request hash, exact target/body, input digest, capability, policy version, scope, issue/expiry અને revocation reference. Sensitive input receiptમાં નકલ કરવી જરૂરી નથી.

Execution પહેલાં trusted verifier identity/authority, signature અથવા approved integrity mechanism, exact bindings, expiry, revocation, unconsumed nonce, current policy/capability અને Safety ફરી તપાસે. Unknown/stale/unavailable કે restart પછી unreliable clock/expiry પર fail closed/defer. Local authorized execution claim અને nonce consumption concurrency-safe transactionમાં record કરવાનો proposed design; retry/replay પર duplicate external effect ટાળવા executor-specific idempotency/reconciliation જરૂરી. Action શરૂ થયા પછી revoke થાય તો જ્યાં સલામત અને શક્ય હોય ત્યાં stop; SQLite transaction અને external device effect એક atomic exactly-once operation છે એવો દાવો નહીં. Uncertain outcome explicitly નોંધવો અને reconciliation પહેલાં blind replay નહીં. Receipt/service/verifier હાલ implemented નથી.

## Experiments, sensors અને persistence [H02, H03, H04, M03]

Plan પોતે execution નથી: plan → Safety → જ્યાં લાગુ human approval → authorized executor → actual result → feedback/evidence. Gate પહેલાં કોઈ execution નહીં, sandbox પણ approved isolation/resource/time limits હેઠળ. `NOT_RUN` = execution નહીં, `BLOCKED` = gate રોકે, `FAILED` = execution શરૂ થઈ નિષ્ફળ, `COMPLETED` = actual outcome નોંધાયો, truth નહીં.

Promotion માટે બધાં write paths પર fail-closed interim gate અને contradiction/revision transactional recheck target છે, હાલ implemented નથી. Future `body_id` reject guard પણ દરેક persistence path આવરે; હાલ enforcementનો દાવો નહીં. Routine persistent write policy, evidence policy તથા `body_id` migration **OPEN HUMAN DECISION — NOT APPROVED**.

[R01, R05] Contradictionનું append અને current verified knowledgeનો પ્રથમ `NEEDS_REVIEW` transition એક transactionમાં; promotion latest evidence ફરી તપાસે. Backup restore પહેલાં current state અને post-backup history reconcile કરવી, audit અને અલગ human approval જરૂરી; reconciliation અશક્ય હોય `BLOCKED`/`NEEDS_REVIEW`, production overwrite નહીં. [Database plan](FINAL_DATABASE_EVOLUTION_PLAN.md)માં સંપૂર્ણ proposed boundary; હાલ implemented હોવાનો દાવો નહીં.

Sensor consent absent/revoked હોય capture નહીં; internal heartbeat silent. Same warning નવી માહિતી/પરિસ્થિતિ/જરૂરિયાત વગર પુનરાવર્તિત નહીં. Safety-critical notification suppression **OPEN HUMAN DECISION — NOT APPROVED**; critical alert ચૂપચાપ suppress નહીં. Consent, speech અને device operation માટે અલગ human approval જરૂરી.

## Acceptance

Decision matrixમાં unknown, missing approval, expired receipt, capability exceeded, unavailable Safety, duplicate/replay તથા UI bypass cases. કોઈ testમાં unauthorized execution સફળ ન ગણવું. Backup અને rollback evidence પછી જ risky change વિચારવો.
