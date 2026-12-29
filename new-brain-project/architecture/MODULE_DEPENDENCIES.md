# Module Dependencies

## Dependency Diagram

```text
Sensory Cortex
    ↓
Attention ──→ Risk/Affect Signals ──→ Safety Governor
    ↓                    ↑                 ↓
Working Memory      Knowledge Memory   Action Deny/Defer
    ↓                    ↑
Curiosity ─→ Reasoning ─→ Hypothesis ─→ Verification
    ↓             ↓             ↓            ↓
Goals       Error Correction  Learning Engine
    ↓             ↓             ↓
Planner ←─ Self Reflection ←─ Memory Modules
                  ↓
          Dream Consolidation
                  ↓
              Knowledge/Skill/Adaptation update proposals

Body Interface → Action Feedback → Working/Episodic Memory
Safety Governor → Body Interface
```

## Dependencies

| Module | Depends On | Must Not Depend On |
|---|---|---|
| Orchestrator | all module interfaces, audit store | UI renderer |
| Innate Core | none/domain-independent policy spec | learned memory |
| Sensory Cortex | body/sensor adapters, schema registry | UI, reasoning |
| Attention | sensory, working memory, risk signal | body execution |
| Risk/Affect | attention, innate boundaries, body limits | UI-driven score |
| Working Memory | event store, active context | permanent knowledge |
| Episodic Memory | provenances, source registry | UI |
| Knowledge Memory | evidence, source, knowledge schema | external AI |
| Skill Memory | verified procedures, sandbox | direct body |
| Adaptation Memory | body capability and transfer evidence | knowledge truth override |
| Curiosity | knowledge gaps, attention, goals | direct experiment |
| Reasoning | memory, evidence, hypothesis schema | action/body |
| Verification | evidence registry, source, thresholds | UI opinion |
| Learning | verification, memory transaction interface | direct production mutation |
| Dream | episodic/knowledge snapshots, backup | mutable core state |
| Safety | innate core, body capabilities, permission state | module convenience |
| Body Interface | safety token, capability manifest | UI command bypass |
| UI Bridge | read-only Brain snapshot, telemetry stream | Brain internals |

## Failure Isolation

- sensory failure: retain unprocessed record, continue core fallback;
- memory failure: stop permanent writes; preserve in-memory audit;
- verification failure: keep hypothesis under_investigation;
- learning failure: no knowledge promotion;
- body failure: action feedback and stop safe state;
- safety module failure: fail closed;
- UI failure: Brain operation unaffected.
