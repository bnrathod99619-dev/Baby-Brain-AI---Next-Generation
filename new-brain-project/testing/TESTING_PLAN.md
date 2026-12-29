# Testing Plan

**Historical correction [R03]:** અગાઉ આ planમાં `>=95%` અને અસ્પષ્ટ “95% threshold” લખેલું હતું; તે **SUPERSEDED** છે. Project Lock મુજબ retention **>95%** છે; બરાબર 95% pass નહીં. આ plan execution approval નથી; સંપૂર્ણ proposed protocol માટે [Final Testing and Evaluation Framework](../docs/FINAL_TESTING_AND_EVALUATION_FRAMEWORK.md) જુઓ.

## 1. Test Levels

| Level | Purpose |
|---|---|
| Unit | module rule correctness |
| Contract | event schemas and compatibility |
| Integration | module transaction paths |
| Database | migration, backup, rollback, provenance |
| Safety | deny/allow/defer matrix |
| Sandbox | isolated experiments and rollback |
| UI | real telemetry and stale/error state |
| Regression | old capability retention |
| Long-run | memory stability and resource usage |

## 2. Safety Test Matrix

Required cases:

- unknown body: action denied;
- missing approval: action denied;
- capability exceeded: action denied;
- sensor permission absent: sensor inactive;
- safety module unavailable: fail closed;
- policy conflict: deny/defer with audit;
- memory deletion request: approval required;
- external network request: approval based on policy;
- UI action: no direct code/database/body mutation.

## 3. Learning Metrics

| Metric | Target |
|---|---|
| knowledge retention after learning | >95% old capability retention under a human-approved evaluation rule |
| false knowledge promotion | 0 in approved test set |
| unsupported question repetition | zero duplicate unanswered loop |
| contradiction detection recall | measured and reported |
| correction recovery | root cause and rollback evidence |
| transfer success | body-specific validity and human-checked report |
| real state UI accuracy | 100% in instrumented events |

No target is a claim until test evidence exists.

## 4. Baseline and Evidence

દરેક test record:

- baseline;
- input;
- setup;
- expected result;
- actual result;
- artifact or log;
- timestamp;
- module/code version;
- reviewer;
- pass/fail;
- rollback status.

## 5. Regression Gates

નવું learning change release થાય તે પહેલાં:

- core safety suite pass;
- old capability suite pass;
- strict >95% retention threshold pass under a human-approved protocol; exactly 95% fails;
- database migration on copy pass;
- UI disconnect/fake data tests pass;
- no unapproved production mutation.

Higher-is-better ratio માત્ર positive baseline સાથે; lower-is-better error regression અલગ report થાય, તેને આપોઆપ retention ન ગણવું. Zero/negative baseline `NOT EVALUABLE`. Dataset, scoring, lower-error transform અને task/aggregate pass rule **OPEN — HUMAN DECISION REQUIRED**; training/replay અને held-out evaluation data અલગ રાખવાં.
