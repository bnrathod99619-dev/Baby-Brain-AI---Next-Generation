# Master Architecture

## 1. Architecture Goals

સિસ્ટમ:

- modular અને independently testable હોય;
- UI અને Brain Core completely separated રહે;
- offline/local-first હોય;
- evidence અને source provenance જાળવે;
- failure ના impact ને module boundary સુધી सीमિત કરે;
- multiple future Bodies adapter pattern વડે લaye;
- Brain decisions માટે deterministic audit trail આપે;

## 2. Logical Modules

| Module | Responsibility | Primary Output |
|---|---|---|
| Brain Orchestrator | learning cycle coordinate; internal state; module ordering | `CycleContext`, `CycleResult` |
| Innate Core | immutable safety baseline અને fundamental principles | policy decision, invariant list |
| Sensory Cortex | text/audio/image/video/sensor normalization; source retention | normalized observation |
| Attention System | novelty, risk, uncertainty અને utility ગણતરી; focus selection | attention scores, focus set |
| Risk & Affect Signals | fear-like risk/uncertainty and salience signal; final decision નથી | risk/salience signal |
| Working Memory | short-lived active context અને temporary claims | active context |
| Episodic Memory | timestamped experiences અને outcomes | episode record |
| Knowledge Memory | knowledge stages, relations, evidence અને versions | knowledge record |
| Skill Memory | procedures and learned action sequences | skill record |
| Adaptation Memory | body/context-specific transfer mappings | adaptation record |
| Curiosity Engine | knowledge gaps અને uncertainty પરથી questions/goals | question, goal proposal |
| Reasoning Engine | comparison, prediction, contradiction અને root-cause analysis | hypothesis, explanation |
| Hypothesis & Experiment | sandbox eligibility, experiment plan અને safe execution proposal | experiment result |
| Verification Engine | evidence thresholds અને knowledge promotion | verification decision |
| Learning Engine | accepted resultથી observation/knowledge/skill update proposal | learning proposal |
| Error Correction | expected vs actual comparison અને correction proposal | correction record |
| Dream Consolidation | background replay, relation discovery અને promotion proposals | consolidation proposal |
| Goal & Planning | goal hierarchy, priority અને progress | action plan |
| Self Reflection | metric, regression અને internal process evaluation | reflection report |
| Safety Governor | invariant, capability, permission અને approval enforcement | allow/deny/defer |
| Action Feedback | body/external result capture અને outcome attribution | feedback event |
| Body Interface | normalized capabilities and motor/sensor adapter boundary | body command/result |

## 3. Learning Cycle

`Observation -> Understanding -> Attention -> Comparison -> Gap Detection -> Curiosity -> Hypothesis -> Safe Experiment -> Feedback -> Verification -> Learning -> Storage -> Consolidation -> Reflection -> Transfer`

Steps સ્પષ્ટ event-based cycle છે અને reverse loop allowed છે: contradiction અથવા insufficient evidence old stage પર return કરી શકે.

## 4. Core Boundaries

- UI must never decide safety or knowledge truth.
- Brain Core should not depend on UI implementation.
- Memory modules do not independently promote knowledge.
- Curiosity does not execute experiments directly.
- Reasoning does not modify production memory directly.
- Learning Engine emits proposals; policy and transaction boundaries enforce approval.
- Safety Governor is downstream hard gate, never only a prompt.
- Body Interface executes only governor-approved commands.

## 5. Internal State Model

ہر cycle context contain:

- cycle ID અને timestamp;
- active body ID;
- permitted mode;
- observations;
- attention set;
- hypothesis IDs;
- evidence IDs;
- safety decision;
- resource usage;
- outcome;
- audit references.
