# Database Design

## 1. Database Choice

Primary local database: SQLite.

SQLite કારણ:

- local-first અને offline operation;
- zero external service cost;
- Python ecosystem સાથે natural fit;
- transaction અને backup support;
- single-node/MVP suitability;
- future migration boundary via repositories.

Production database initialization on a persistent user-data path, schema migration or restore પહેલાં explicit approval જરૂરી. આ incrementમાં કોઈ project database file બનાવાઈ નથી.

## 2. Design Principles

- append-oriented history જ્યાં possible હોય;
- source અને evidence separate;
- knowledge mutable record નહીં, versioned change;
- deletion દ્વારા old history erase નહીં;
- evidence, confidence અને stage separate;
- body-specific adaptation knowledge ક્યારેય base knowledge overwrite ન કરે;
- every write audit-linked.

## 3. Proposed Tables

| Table | Responsibility |
|---|---|
| `sources` | provenance, source type, trust and origin |
| `episodes` | timestamped events and associated context |
| `observations` | normalized sensory perception |
| `knowledge_records` | stable logical knowledge identity |
| `knowledge_versions` | stage, content, confidence, evidence and supersession history |
| `knowledge_exceptions` | conditions under which knowledge does not apply |
| `evidence` | observations, experiments or external sources supporting claims |
| `relations` | knowledge-to-knowledge and knowledge-to-skill relations |
| `hypotheses` | prediction, assumptions and falsifiable criteria |
| `experiments` | sandbox/real-world proposal and status; execution approval metadata |
| `experiment_results` | measured outcomes and provenance |
| `goals` | goal hierarchy, progress and reason |
| `questions` | curiosity gaps and repeated-question prevention |
| `skills` | procedures and capability links |
| `skill_versions` | procedure versions and regression status |
| `bodies` | body identity and lifecycle |
| `body_capabilities` | sensor/action limits and safety constraints |
| `adaptations` | body/context-specific transfer mappings |
| `action_requests` | requested body/action operations |
| `action_decisions` | allow/deny/defer and policy result |
| `action_feedback` | actual result and errors |
| `corrections` | root cause, proposed fix and rollback |
| `consolidation_runs` | replay scope and proposals |
| `reflection_reports` | internal metrics and regression findings |
| `audit_log` | append-only user/module/system change trace |
| `approval_records` | human approval scope and decision |
| `policy_versions` | immutable/approved safety policy snapshots |

## 4. Core Relationships

- one episode has many observations;
- one observation has one source and optional body;
- one knowledge record has many versions;
- one knowledge version has many evidence links;
- one hypothesis has many predictions and experiment links;
- one experiment has many results;
- one body has many capability descriptors;
- one body adaptation links to a source skill and target body;
- action request belongs to one safety decision;
- every correction supersedes or links to prior version;
- audit log never is the source of truth for knowledge but records who/what changed it.

## 5. Memory Retention

Future formula is directional and cannot alter Safety Governor.

For importance storage:

- raw experience always retains bounded provenance;
- verified knowledge has high retention;
- high-risk data requires stricter retention;
- deletion is explicit approval workflow;
- consolidation proposes, never directly deletes;
- backup required before migrations or bulk operations.

## 6. Transaction Rules

- knowledge promotion atomic with evidence links;
- stage change and audit entry same transaction;
- action decisions before execution;
- action feedback after result;
- migration versioned and reversible;
- database writes in test use isolated fixtures.
