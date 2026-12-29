# Project Lock v4 — Persistent-Write Clarification

**STATUS: APPROVED — CURRENT-SCOPE DECISION RECORDED**  
**Decision date:** 2026-12-07  
**Authority:** `PROJECT_LOCK_Gujarati_Master_v4.md` remains supreme and now records the current-scope decision. This record resolves the current persistence status only; the future write policy remains undecided.

## 1. Original Lock wording and resolution

In Part 10, **“કોડ અને ડેટાની સુરક્ષા”**, the Lock says:

> “મંજૂરી વગર SQLite Database માં લખવું, કાઢવું કે Reset કરવું નહીં.”

It also states:

> “વપરાશકર્તાની સ્પષ્ટ મંજૂરી વગર Python ફાઇલ બદલવી નહીં.”

and closes Part 10 with:

> “હાલનો નિયમ: કોઈ કોડ ફેરફાર નહીં.”

Later, under **“વિકાસ, શીખવાની પ્રક્રિયા અને માનવીની મંજૂરી”**, it says:

> “રોજિંદા સુરક્ષિત શીખવાના ભાગરૂપે નવા અનુભવો સાચવવા, યાદશક્તિમાં માહિતી ઉમેરવી, શીખેલા નિયમોને શરૂઆતમાં અનુમાન તરીકે નોંધવા અને પુરાવા મળ્યા પછી તેમની સ્થિતિ સુધારવી — આ કામો સિસ્ટમ નક્કી કરેલી સલામત મર્યાદામાં પોતાની રીતે કરી શકે.”

These original clauses could be read as conflicting: Part 10 requires approval for SQLite writes, while the later text appeared to allow autonomous routine writes. On 2026-12-07, the Owner selected C for the current scope. The Project Lock now explicitly keeps Memory Persistence DISABLED and makes any future persistent learning conditional on a separate, explicit, scope-specific Lock-consistent policy. The current-scope conflict is resolved; the future write policy is not.

## 2. Scope and impact

**Current-scope effect:** By the Owner's decision on 2026-12-07, Memory Persistence remains **DISABLED**. No persistent writes, database creation/migrations/deletions or persistent learning operations are authorized without a separate, explicit, scope-specific policy consistent with the Lock. Read-only audit remains governed by the existing Lock. This documentation decision does not change source code or runtime behavior.

**Future effect:** the ambiguity affects whether routine experience/knowledge writes can occur under a bounded approved policy or whether every persistent write needs an explicit approval. It also affects approval revocation, scope, limits, data classes, audit, backup and recovery. No specific mechanism is selected here.

## 3. Interpretation risks

### Treat routine-write wording as blanket permission

- Could authorize unbounded writes, knowledge promotion, data retention or schema changes without a clear actor/scope.
- Could conflict with Part 10, privacy, deletion, backup, code-change and human-approval rules.
- Could mistake a proposal's “routine learning” phrase for database permission, despite the distinction between writing an observation and modifying verified knowledge.

### Treat every write as permanently prohibited

- Could block the Lock's stated long-term experience-based learning objective.
- Could make approved bounded persistence impossible without changing the Lock, even where an Owner intends a limited policy.
- Could conflate the current Phase 1 disabled state with all future project phases.

## 4. Safe interim interpretation

**ADOPTED CURRENT-SCOPE RULE (recorded in the Project Lock on 2026-12-07):**

> **Memory Persistence remains DISABLED. No persistent write or persistent learning operation is authorized in the current scope.**

Do not infer routine-write permission. Future persistence remains blocked until the Owner separately approves a clear, scope-specific policy consistent with the Lock, including what data, where, for how long, under which bounds, with what audit/backup, and whether knowledge-state changes are included. The current decision does not declare all future writes permanently prohibited.

## 5. Options for the Owner

| Option | Meaning | Benefits | Risks / required follow-up |
|---|---|---|---|
| **A. Per-operation approval** | Every persistent write requires explicit approval for that operation/scope. | Closest to Part 10 literal wording; high control. | Friction; must define what counts as a write and ensure operations can request approval safely. |
| **B. Explicit bounded routine-write policy** | Owner authorizes categories/limits of routine observations under a written policy; structural changes, deletion, promotion and other high-impact operations remain separately gated. | Supports controlled learning without treating every append as a structural change. | Must define limits, categories, revocation, provenance, privacy, audit, backups and atomicity; requires reconciliation with Part 10. |
| **C. Keep persistence disabled — SELECTED for current scope** | No persistent writes until a later, separate Lock-consistent policy is approved. | Safest interim and current Phase 1-compatible. | Persistent experience-based learning cannot proceed during that scope. |

The Owner selected C as the **current-scope** posture. A and B are not approved. The future rule remains a separate Owner decision.

## 6. Impacts and validation needs

- **Core:** no permission implied to write; all future write paths need one Owner-approved policy.
- **Memory:** stays DISABLED; no persistent writes or database creation/migrations/deletions. Read-only audit remains governed by the Project Lock.
- **Event & Telemetry:** telemetry is not a persistence authorization or durable audit substitute.
- **Body:** no Body or external side effect is authorized by a write policy.
- **UI:** read-only; it cannot submit or approve writes.
- **Safety:** unknown write scope fails closed; approval does not bypass the Safety Governor.

After an Owner decision and separate implementation/test authorization, independent review should verify that every write path enforces the selected scope, denied/unavailable approval fails closed, no implicit DB is created, audit/backup requirements are honored, and read-only UI cannot mutate state. No such testing was performed for this record.

## 7. Decision status

**CURRENT-SCOPE DECISION RECORDED — C SELECTED.**  
Project Lock v4 was updated with the current-scope rule. Memory persistence remains DISABLED. No database write or persistent learning operation is authorized by this decision. A future write policy still requires a separate Owner decision and explicit authorization.
