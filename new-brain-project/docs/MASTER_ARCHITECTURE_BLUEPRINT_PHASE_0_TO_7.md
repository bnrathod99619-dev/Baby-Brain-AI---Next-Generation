STATUS: DRAFT — NOT APPROVED  
APPROVAL: HUMAN OWNER REQUIRED  
Date: 2026-12-04

# Baby Brain AI — Master Architecture Blueprint, Phase 0 to Phase 7

This is one architecture and review document, not permission to implement, install, run, migrate, connect, execute an action, or release. All future interfaces, paths, technologies, data models and acceptance procedures in this document are proposals unless an existing approval is explicitly identified. A proposal must not be reported as a working capability. Human approval of this document does not approve any individual implementation file, dependency, operation or test.

## Authority, evidence and interpretation

1. The sole highest Project Lock is [PROJECT_LOCK_Gujarati_Master_v4.md](../../PROJECT_LOCK_Gujarati_Master_v4.md); its internal historical heading does not create another authority or require a copy.
2. The Human Owner's later, applicable decisions govern their approved scope. They do not weaken the Lock. Preserve existing work and the approved [Phase 1 backup](../phase1_greenfield/phase1-correction-backup.zip).
3. This blueprint integrates the [Phase 1 Core specification](PHASE_1_BRAIN_CORE_IMPLEMENTATION_SPEC.md), [Phase 1 UI specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md), [greenfield specification](PHASE_1_GREENFIELD_IMPLEMENTATION_SPEC.md), and the existing [Phase 0–7 blueprint set](COMPLETE_MASTER_DEVELOPMENT_PLAN.md). Their `DRAFT / NOT APPROVED` headers conflict with later conversational approvals; **HUMAN DECISION REQUIRED** to reconcile the documentation. Do not infer that every proposed detail was approved.
4. The Phase 1 Developer implementation and correction reports, correction decisions, and latest independent static audit are in the project conversation, not separate project report files. The audit's verdict was **FAIL**; its findings and lack of runtime acceptance are preserved below. Its Phase 1 acceptance is not implied by this architecture.
5. [FINAL_MASTER_ARCHITECTURE.md](FINAL_MASTER_ARCHITECTURE.md), [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md), and [RESEARCH_RECONCILIATION.md](RESEARCH_RECONCILIATION.md) contain historical prototype statements. In particular, reported prototype SQLite behavior, UI absence, and historical test results are not current greenfield evidence and must not be transferred to `phase1_greenfield`. Legacy code, databases, tests, UI and models are reference only and are not to be reused.
6. Where a Lock requirement, approval, or document is ambiguous or conflicts, stop the affected work and record **HUMAN DECISION REQUIRED**. Do not silently adopt a later phase's feature in an earlier phase. Phase transitions require both independent evidence and Human Owner acceptance.

**Approved Phase 1 constraints:** Attention routing `UNKNOWN`; database persistence `DISABLED`; Core ACTIVE observation expiry 60 seconds measured by its own monotonic clock and not refreshed by snapshot reads; correlation-specific concurrent cycles; at most 50 tracked event IDs per stream and 10 incomplete concurrent cycles; overflow fails closed with an explicit error. UI freshness/clock policy is not approved. No Phase 1 live bridge, unapproved API, Body action, or fabricated activity.

## A. Executive architecture overview

Baby Brain AI is a local-first, developmental research system: one Core should gradually acquire and revise useful, evidence-linked knowledge from experience. It is not a conventional chatbot, a fixed answer database, a literal biological brain, or a claim of consciousness, sentience, human-level intelligence, medical competence, or universal safety.

The target architecture separates intake, attention, bounded reasoning, experiment proposals, evidence and verification, versioned learning, consolidation, governance, and independent observation. A single Core operates independently of any UI, domain or Body; domain adapters supply scoped vocabulary and validation, while separately authorized Body adapters describe environment capabilities. Decisions and action execution remain distinct.

**Core invariant:** experience is not verified knowledge. A current verified claim must be traceable to the exact context, revision, review and evidence. Contradictions or insufficient evidence trigger review, not silent replacement. A history-preserving correction and recovery strategy protects old knowledge but cannot guarantee elimination of catastrophic forgetting.

**State vocabulary:** `IMPLEMENTED, NOT TESTED` means source exists, not a pass; `PARTIAL` means an essential boundary or evidence is missing; `PLANNED` means design only; `BLOCKED` means its prerequisites or approvals are missing. No Phase 1 module is independently runtime-accepted.

## B. Complete system architecture and communication

The diagrams in Section L describe this *proposed* design, not running services.

| Layer / subsystem | Owns | Dependency direction / boundary |
|---|---|---|
| Brain Core | Coordinator, Perception, Attention, bounded shared contracts | Composes explicit interfaces; no concrete UI, domain or Body dependency. |
| Intelligence | Gap detection, curiosity, reasoning, hypotheses and goal proposals | Reads context and produces typed proposals; never grants permission or marks truth. |
| Evidence and verification | Plans, actual evidence, provenance, reviews, contradictions | Separates plan from execution and checks current claim, context, evidence and revision. |
| Learning | Versioned knowledge proposals, correction and retention assessment | Consumes reviews; requests guarded writes; cannot change Safety policy. |
| Memory and knowledge | Working context and approved persistent record/version interfaces | Sole owner of record consistency and storage boundary; no raw DB handle to UI. |
| Safety and governance | Innate restrictions, Safety decisions, approval verification, audit | Each effectful route independently enforces applicable authorization. |
| Domain adapters | Scoped terms, contextual checks and permitted tool declarations | Provide interpretations and constraints, not truth or execution authority. |
| Body adapters | Capability discovery, consent, bounded requests and actual feedback | May execute only through the approved Safety/approval boundary; unknown blocks. |
| Event and telemetry | Actual events, capability manifest, snapshots, ordering and explicit loss | Core-owned read projection; no fabricated status, no UI-to-Core command channel. |
| 3D UI | Static conceptual view, accessible read-only state, later approved visualization | Never needed for Core; any future human input/control requires a **separate** approved channel. |
| Storage and recovery | Approved local store, history, backup and isolated restore | Disabled in current Phase 1; never infer approval from a schema file. |

### Phase 1 compatibility and retain/update assessment

| Existing work | Actual source observation | Future disposition, not authorization |
|---|---|---|
| [Core package](../phase1_greenfield/src/baby_brain/) | Nine Python files contain text intake, unknown Attention, fixed Innate classifications, decision-only Safety, disabled Memory, Coordinator and in-process telemetry. | Retain foundation and review each boundary; no replacement or legacy import. Runtime tests pending. |
| [contracts.py](../phase1_greenfield/src/baby_brain/contracts.py), [event_telemetry.py](../phase1_greenfield/src/baby_brain/event_telemetry.py), [coordinator.py](../phase1_greenfield/src/baby_brain/coordinator.py) | Schema version and identity fields, 60-second expiration, 50/10 limits, correlation tracking and failure propagation exist in source. | Retain contracts and implementation where compatible; correct audit findings only after separately approved scope. Python read-only wrapper is not a security sandbox. |
| [Memory Foundation](../phase1_greenfield/src/baby_brain/memory_foundation.py) and [schema.sql](../phase1_greenfield/database/schema.sql) | Memory read/store fail explicitly; persistence disabled; schema is SQL design only. | Keep disabled until schema, privacy, explicit path and write policy are approved. Evaluate schema, not a migration or a database. |
| [UI foundation](../phase1_greenfield/ui/brain-ui/src/) | Static conceptual Three.js scene, Gujarati status views, 2D fallback hook, disconnected reader and validation seam. | Retain and improve; no actual Phase 1 live bridge, no new model, no fake activity. |
| Two previously extra UI files | Their functions were moved to existing `app.ts` and `telemetry/contracts.ts`; original files are absent and backup entries exist. | Relocation has static evidence only; chronology, complete preservation and unrelated historical deletions are not independently proved. |
| Current audit blockers | Matching incomplete/empty manifest and snapshot can pass set comparison; UI event-ID history, concurrent-cycle presentation, terminal evidence, and silent-live handling are insufficient; high-contrast rules are nested under reduced motion. | Obtain approval for a coordinated correction, then independent tests. None of these deficiencies is fixed by this blueprint. |

The Core manifest contains seven implemented foundation IDs and seven planned IDs; the visual catalog contains seven Core regions plus the external UI shell. Whether all planned modules need Phase 1 3D representations, and the authoritative expected set/version, are **HUMAN DECISION REQUIRED**. Do not accept two mutually incomplete sets as a complete manifest/snapshot.

### Shared communication and failure rules

Use explicit typed, versioned contracts at every boundary. Envelope fields, where applicable: `schema_version`, stable ID, originating module, UTC observation timestamp, `correlation_id`, status, reason, and safe provenance/context references. Unsupported versions, invalid identifiers and inconsistent status/evidence must fail explicitly. UTC time is for traceability, not total ordering; use stream/epoch/sequence or an approved transaction revision. Do not compare Core monotonic timestamps directly to a browser clock.

Operations return a typed outcome or an explicit error with a safe reason and correlation; failures are not empty successful results. An operation completion event is emitted only after its actual operation succeeds; a committed event only after commit. Module availability, implementation, operational state and freshness are separate. Missing events do not prove `IDLE`. Telemetry loss must be visible, not evidence that the underlying operation failed or succeeded.

### B1. Human brain-inspired anatomical reference — Phase 6 design only

**2026-12-04 reference decision:** The Human Owner supplied and designated [Screenshot 2026-12-04 132819.png](../../../Pictures/Screenshots/Screenshot%202026-12-04%20132819.png) as the **Phase 6 anatomical reference**; the image was inspected. The path points to the owner's existing file outside this project, not a copied project asset. The illustration shows a lateral external view with the front on the left and back on the right; it does not identify a hemisphere. It labels Frontal Lobe, Prefrontal Cortex, Parietal Lobe, Temporal Lobe, Occipital Lobe, Cerebellum and Brainstem, and names Midbrain and Medulla Oblongata together under one shared callout. It also labels the central and lateral sulci. The former “reference image unavailable” entry is superseded by this supplied-image decision; the previous holographic visual reference was not assumed to be the same image.

**Image limitations:** The single external view does not delineate midbrain and medulla separately, show their full internal boundaries or establish neural pathways. The shared midbrain/medulla arrow cannot identify both structures precisely; the illustration is not sufficient to determine whether its pointer lands on either. The prefrontal arrow is illustrative, not the complete prefrontal boundary. The sulcus annotations contain unclear explanatory wording; a central sulcus is a groove separating frontal and parietal lobes, not a cortical region, and the lateral sulcus separates temporal from frontal/parietal regions. Use independently checked anatomy, not these unclear captions, as the authority for model labels and boundaries. Original image source, ownership/license, attribution, permission for copying or derivative assets and the permanent reference location are **HUMAN DECISION REQUIRED**. The owner's designation authorizes its use as a design reference, not an assumption of broader reproduction rights. No image or model is copied or created here.

Anatomical regions are biological structures; AI modules are software responsibilities. The design uses **functional inspiration only**, not a one-to-one region-to-module identity, a claim of neural simulation, or evidence of consciousness. Brain functions are distributed and overlapping; the relationships below are examples, not exhaustive or exclusive pathways.

| Human region | Anatomical position | Biological role and examples of relationships | Possible software inspiration — not an anatomical mapping |
|---|---|---|---|
| **Frontal lobe** | Anterior cerebrum, in front of the central sulcus and above the lateral sulcus. | Planning, reasoning and voluntary movement; participates with parietal, temporal and other regions in distributed networks. | Reasoning and Goal proposals can use bounded context; Coordinator does not become an all-powerful controller and Safety remains separate. |
| **Prefrontal cortex** | Anterior part of the frontal lobe, behind the forehead; its extent is not restricted to the arrow tip in the image. | Contributes to executive functions, working memory and cognitive flexibility; interacts with parietal and other posterior cortical regions. | Reasoning, Goal proposals and working context can inform each other; no claim that a Coordinator implements biological executive function. |
| **Parietal lobe** | Behind the central sulcus, above the lateral sulcus. | Somatosensory and spatial integration; participates with frontal and visual association networks. | Perception and Attention may exchange modality and uncertainty; Attention routing remains `UNKNOWN` until approved. |
| **Temporal lobe** | Lateral, below the lateral sulcus and in front of occipital areas; medial structures include the hippocampus. | Hearing, aspects of language and memory formation; interacts with sensory and memory-related networks. | Perception and future episodic Memory may exchange evidence-linked context; this does not implement biological memory. |
| **Occipital lobe** | Posterior cerebrum, above the cerebellum. | Visual processing in primary and association areas, with further processing in connected cortical areas. | Future approved visual Perception is a distinct, consent-governed capability; the UI is not a vision system. |
| **Cerebellum** | Posterior to the brainstem, beneath the posterior cerebrum. | Coordination, balance and learned movement; links to the brainstem via cerebellar peduncles and to cortical systems through relays. | Future Body feedback and adaptation proposals may be evaluated with evidence and Safety; no functioning motor control is implied. |
| **Brainstem** | At the base of the brain, anterior to the cerebellum, connecting toward the spinal cord; contains midbrain, pons and medulla. | Carries ascending and descending pathways and contributes to arousal and autonomic functions; connects with the cerebellum. | Body Interface and health reporting remain scoped software boundaries, not biological life-support equivalents. |
| **Midbrain** | Upper brainstem, below the thalamus and above the pons; not separately bounded in the supplied picture. | Eye-movement circuits and visual/auditory reflex-related processing; connected to forebrain, other brainstem structures and cerebellum. | Future Perception and Body feedback may inform bounded responses; no reflex or device action without required approval. |
| **Medulla oblongata** | Lower brainstem, below the pons, continuous with the spinal cord; not separately bounded in the supplied picture. | Breathing, cardiovascular regulation and involuntary reflexes; carries ascending sensory and descending motor pathways. | Safety and fail-closed health reporting are reliability metaphors only, not breathing, cardiovascular control or a medical function. |

Scientific background reviewed: [Queensland Brain Institute, Lobes of the Brain](https://qbi.uq.edu.au/brain/brain-anatomy/lobes-brain) (lobes, sulci and sensory function); [QBI, The Hindbrain](https://qbi.uq.edu.au/brain/brain-anatomy/hindbrain) (brainstem, cerebellum and medulla); [QBI, Midbrain](https://qbi.uq.edu.au/brain/brain-anatomy/midbrain) and [Anatomy.app, Midbrain](https://anatomy.app/encyclopedia/midbrain) (location and connections); [Society for Neuroscience / BrainFacts, Executive Function](https://www.brainfacts.org/thinking-sensing-and-behaving/thinking-and-awareness/2023/executive-function) (prefrontal and distributed networks); [OpenStax, The Brain and Spinal Cord](https://openstax.org/books/psychology-2e/pages/3-4-the-brain-and-spinal-cord) (lobe locations and distributed brain function). [NCBI, Prefrontal Cortex Networks](https://www.ncbi.nlm.nih.gov/books/NBK609792/) and [NCBI, Physiology, Brain](https://www.ncbi.nlm.nih.gov/books/NBK551718/) were additionally consulted through search excerpts; direct retrieval was blocked. These references support general anatomy, not a scientific certification of the submitted image or of a future asset.

**Phase 6 model requirements:** plan separately selectable/labeled views for all nine requested names, preserving hierarchy: prefrontal cortex is within the frontal lobe; midbrain and medulla are within the brainstem, which also includes the pons. A single outer surface may hide internal regions: a cutaway, layer toggle or other accessible representation is a **proposal**, not an approved asset design. Human review must confirm the reference, anatomical hierarchy, scientific accuracy, model provenance/license, labels and feasible interaction before model creation. Do not reuse the old GLB or other legacy asset.

Keep the existing Phase 1 conceptual scene and its separate Core module IDs unchanged. In Phase 6, an approved, versioned visualization annotation may associate a software function with zero or more regions **as an explicitly labelled conceptual analogy**; it is not anatomical localization. Static anatomical paths depict educational structure only. Runtime module highlights or message overlays require real, validated telemetry, carry actual source/event/correlation/time evidence, and never represent biological neural activity. If data, mapping or freshness is unknown, show UNKNOWN/STALE/UNAVAILABLE and no active claim. UI remains separate and read-only.

**Proposed Phase 6 visualization:** use the submitted side view for high-level orientation, but validate a separately sourced original 360° model against independent anatomical references; the image does not specify the opposite side or internal geometry. Offer rotation/zoom, accessible region selection and labels, plus a reviewed cutaway/layer or equivalent to reveal nested and obscured brainstem structures. Provide two distinguishable, independently toggled layers: (1) static, source-cited biological network examples, such as frontoparietal associations and cerebellar–brainstem connections, labelled as simplified educational relationships rather than an exhaustive or precise tract map; and (2) actual software-module communications, drawn only for validated, traceable events from the separately approved projection. Software arrows are not biological pathways; no fabricated pulses, connectivity, message directions or active states. Include keyboard/text/2D alternatives and non-color status cues. Exact geometry, mapping, track semantics, accessibility and visualization controls require Human Owner and scientific review before implementation.

### B2. Controlled distributed communication — proposed contract

**Status: PLANNED, NOT IMPLEMENTED.** The current Phase 1 Coordinator composes local synchronous calls and the telemetry foundation handles `CoreEvent`; neither is proof of a generalized controlled message network. This design does not authorize a new broker, network service, dependency, persistent log, database or rewrite of those components. A future implementation may use in-process interfaces; cross-process, Domain and Body transport requires separately approved scope and security. “Distributed” describes independently bounded responsibilities, not a requirement for networked processes.

**Routing and ownership:** publish an owner-approved, versioned registry of allowed sender/receiver/message-type/purpose combinations. Each intended receiver gets an individually identified envelope; broadcast/fan-out must be explicitly permitted and traceable per receiver. No arbitrary module-to-module connection or authority is granted by discovery alone. Sender and receiver use narrow, typed interfaces; local direct function calls may remain where they enforce the same approved contract and validation—an additional bus is not mandatory. Coordinator schedules and correlates workflows within approved bounds, but cannot bypass a receiver's validation, change Safety policy, grant approval, write Memory directly, or control a Body. Safety enforcement remains independent at every effectful boundary; telemetry is a separate read-only observation, not an action channel.

**Proposed `MessageEnvelope` — one logical message per receiver:**

| Required metadata | Proposed meaning and validation |
|---|---|
| `message_id` | Non-empty unique identity within an approved identity scope; duplicate identity with different content or destination is a conflict, not a new message. |
| `sender_id` | Registered originating module/adapter identity; the boundary must bind identity to the actual authorized caller, not trust a self-declared field. |
| `receiver_id` | Explicit registered destination; receiver must exist and the sender/type/purpose route must be allowed. |
| `timestamp` | UTC, timezone-aware creation timestamp for traceability. It is not proof of ordering or timeout duration across clocks. |
| `message_type` | Versioned contract/type identifier: request, response, result or error as applicable; unsupported versions/types fail explicitly. A telemetry `CoreEvent` is distinct from a request or command. |
| `purpose` | Declared, bounded reason consistent with the route and permitted data/operation; it grants no permission. |
| `correlation_id` | Connects related workflow messages and their resulting events; different concurrent cycles remain independent. |
| `validation_status` | A **validator-owned** result such as pending, valid or rejected with reason; a sender cannot authorize itself by asserting “valid.” Rejected input is not delivered as valid work. |
| `message_priority` | `UNKNOWN`/unset until an explicit policy is approved; no numerical score, ordering rule or default priority is inferred. |
| `processing_status` | Receiver/boundary-owned progress such as received, processing, completed, failed or timed out; completion requires evidence of the actual result. The exact state machine is subject to approval. |

The envelope also needs a `schema_version` and bounded typed payload or permission-scoped reference. Message IDs, event IDs, stream IDs and correlation IDs have **different meanings**. A message may cause zero or more actual events referencing its `message_id` and `correlation_id`; an event does not become an authorized command. Existing Phase 1 CoreEvent limits of **50 event IDs per stream** and **10 incomplete cycles**, 60-second Core freshness and explicit fail-closed behavior remain unchanged; message retention or identity capacity must not silently replace those limits.

**Validation, traceability and failure handling:**

1. Boundary checks schema, actual sender binding, registered destination, allowed route/type/purpose, payload shape, privacy scope, correlation and applicable Safety/capability/approval **before delivery**. Invalid, unauthorized or unknown data produces a safe, explicit rejection; it does not reach the receiver as accepted work.
2. Record message identity, sender, destination, validation/processing result, correlation, timestamps and safe reason as actual observable metadata. Do not record raw private payload by default. Phase 1 remains in-memory only; durable message/audit logging, retention, privacy and backup require separate approval. If required tracing cannot be recorded, the affected operation must report failure or be blocked under its approved policy, not claim auditable success.
3. Keep bounded duplicate-detection state under an approved identity scope and retention policy. Identical retries must be recognized without re-executing a side effect; conflicting duplicates are rejected. An effectful receiver needs an approved atomicity/idempotency and recovery mechanism to substantiate that claim even across concurrent delivery and interruption; if it cannot establish safety, block the effect rather than promise exactly-once behavior. If duplicate evidence is unavailable, expired or capacity is exhausted, explicitly fail closed rather than silently accepting a presumed new message. **HUMAN DECISION REQUIRED:** scope, retention, limits, atomicity and recovery strategy for message IDs; do not infer them from the CoreEvent limit.
4. Unknown receiver, unavailable Safety, validation failure, capacity exhaustion, delivery failure or receiver exception produces an explicit correlated error; no successful processing status. Timeout deadlines use the relevant local monotonic clock under an approved policy; UTC timestamps do not establish remote elapsed time. A timeout does **not** prove cancellation or non-execution: mark the outcome uncertain, reconcile actual side effects before retry, and do not claim exactly-once delivery.
5. For future Domain/Body adapters, bind sender identity, domain/context, capability, consent and requested destination to the approved route. Physical action, hardware control and external-system changes still require explicit Human Owner approval. Unapproved adapters, network links and unverified approvals fail closed.

**Communication acceptance after separate implementation/test approval:** valid allowed routes carry all required metadata; unknown/spoofed sender, receiver, purpose, schema and invalid data produce explicit rejection; duplicate/conflicting IDs cause no repeated effect; failures, timeout/uncertain results and exhausted bounds are traceable; concurrent correlations remain isolated; Safety cannot be bypassed by Coordinator or adapter; UI receives only actual read-only telemetry. No unit, integration or runtime result is claimed here.

## C. Module-level architecture

**Reading the tables:** `I/O` specifies inputs and outputs, `Int` gives internal dependencies, `Ext` the external dependency (none unless stated), and `Contract` names the proposed typed boundary. `Fail / safety` and `Acceptance` apply to the individual row. Phase 1 rows identify existing, unverified source; all later rows are PLANNED. Module names express responsibilities, not a requirement for one file or process per row. All modules emit actual, privacy-filtered state/error events using Section B; event emission must not become a hidden executor.

### C1. Foundation and control modules

| Module / introduction | Purpose and responsibilities | I/O; Int; Ext; Contract | Failure / safety restriction | Acceptance evidence |
|---|---|---|---|---|
| Coordinator — P1 | Bound cycles, compose stages, report actual result and errors. | InputEnvelope → CycleResult/events; Int: contracts, Perception, Attention, Memory status, telemetry; Ext: none; `CycleContext/CycleResult`. | Stage/telemetry failure propagates; no DB write or Body action in P1. | Fault at each stage never reports successful completion; cycles correlate independently. |
| Perception — P1 | Validate human text, normalize without truth inference, preserve source/context. | InputEnvelope → Observation/error; Int: contracts; Ext: none; `SourceProvenance/Observation`. | Empty/invalid input explicit; private text not copied to general events. | Input/source/time traceable; unsupported or ambiguous input not promoted. |
| Attention — P1 | Report available factors and routing uncertainty. | Observation + optional context → Assessment; Int: contracts; Ext: none; `AttentionAssessment`. | Routing remains `UNKNOWN` until approved; never overrides Safety or decides truth. | Missing policy/context stays explicit; no invented score or decision. |
| Innate Core — P1 | Expose baseline, non-learned action classification. | ActionKind → PolicySnapshot/classification; Int: contracts; Ext: none; `PolicyRule`. | Unknown fails closed; learning/UI cannot alter baseline. | Read-only policy version and unknown-action cases verified. |
| Safety Governor — P1 | Decide ALLOW/DENY/DEFER against policy; not execute. | SafetyRequest → SafetyDecision/event; Int: Innate; Ext: none; `SafetyRequest/Decision`. | Unknown risk, unavailable approval and policy mismatch deny/defer; required evidence matrix remains open. | Decision references request/policy; prohibited and unverified cases produce zero execution. |
| Memory boundary — P1 | Explicit unavailable/disabled storage; future typed snapshots and guarded transactions. | Observation/read request → unavailable/error now; Int: contracts; Ext: none now; `MemorySnapshot/TransactionResult`. | No DB open/create/write in P1; no automatic initialization. | Independent no-side-effect checks and explicit disabled errors. |
| Telemetry — P1 | Actual event ingestion, bounded ordered snapshots and reader view. | CoreEvent → snapshot/batch; Int: contracts, producers; Ext: none; `CoreEvent/EventCursor/Snapshot`. | 60-second monotonic expiry; 50 IDs/10 incomplete correlations; explicit fail closed; no network listener. | Boundary, restart, correlation, overflow, redaction and read-surface tests. |
| UI foundation — P1 | Conceptual scene, status and accessible 2D view; visualize actual evidence only. | Static catalog + read-only projection → presentation; Int: UI contracts; Ext: browser/Three.js; `ReadOnlyTelemetryReader`. | Static/disconnected default; no browser DB/storage, mutation, command or Phase 1 bridge. | Static preview has no fake activity; invalid/gapped inputs never claim live; accessible fallback works. |

### C2. Intelligence and verification modules

| Module / introduction | Purpose and responsibilities | I/O; Int; Ext; Contract | Failure / safety restriction | Acceptance evidence |
|---|---|---|---|---|
| Gap detection — P2 | Identify missing or conflicting context, without asserting a fact. | Observation + approved read snapshot → KnowledgeGap; Int: memory/claims; Ext: none; `KnowledgeGap`. | Unavailable memory/context → UNKNOWN; no fabricated absence. | Every gap links to a known context, snapshot and rationale. |
| Curiosity/questions — P2 | Convert gaps into bounded, deduplicated questions. | KnowledgeGap → QuestionProposal; Int: gap, Coordinator; Ext: none; `QuestionProposal`. | Resource cap and no-progress loop stop; no action authority. | Repeat gap does not generate unlimited identical questions; proposals trace to gaps. |
| Reasoning — P2 | Compare explicit premises, contexts and alternatives; provide bounded inferences. | Claims/evidence refs → InferenceProposal; Int: memory, contracts; Ext: none; `ReasoningResult`. | Missing or disputed premises stay uncertain; no unrestricted free-text truth claims. | Each inference cites current premises, limits and alternatives. |
| Hypothesis — P2 | Form falsifiable candidate claims and predictions. | Gap + inference → HypothesisProposal; Int: reasoning; Ext: none; `Hypothesis`. | Unsupported text → annotation/UNKNOWN; hypothesis is not evidence or truth. | Proposal records context, assumptions, competing alternatives and testable prediction. |
| Goal proposal foundation — P2; lifecycle P5 | Propose learning intent and later track bounded progress. | Gap/evidence → GoalProposal; Int: curiosity, Coordinator; Ext: none; `Goal`. | Proposal does not grant tool, storage or Body permission. | Goal records reason, risk, resources, progress evidence and no-progress outcome. |
| Experiment planner — P3 | Convert hypothesis into falsifiable plan, alternatives and stop criteria. | Hypothesis → ExperimentPlan; Int: reasoning, Safety request; Ext: none; `ExperimentPlan`. | A plan is not execution or evidence; missing limits → BLOCKED. | Plan identifies prediction, variables, environment, stop conditions and risk. |
| Controlled execution boundary — P3 | Where separately approved, execute an authorized isolated plan and return actual outcome. | Approved plan + valid authorization → actual result/error; Int: Safety/approval and evidence; Ext: approved isolated environment only; `ExecutionRequest/Result`. | No executor before verified isolation and required approval; uncertain side effect requires reconciliation, not blind retry. | Unauthorized test cases yield zero calls; timeout/partial results are not success. |
| Evidence and provenance — P3 | Record source lineage, acquisition, context and actual result; assess relevance without declaring truth. | Observation/result/source → EvidenceRecord; Int: memory boundary, adapters; Ext: only approved source; `EvidenceRecord`. | Copied sources are not independent by label; missing lineage/consent remains unknown. | Every evidence record traces to source, time, method, context and review state. |
| Verification and contradiction — P3 | Evaluate supporting/opposing evidence and propose guarded review/status transition. | Claim revision + evidence snapshot → VerificationReview/Contradiction; Int: evidence, Memory; Ext: none; `VerificationReview`. | Unknown independence, stale revision, missing evidence or conflicting context blocks promotion/current-truth use. | Atomic current-revision recheck; contradiction or insufficiency yields review, never silent overwrite. |

### C3. Learning, integration and observability modules

| Module / introduction | Purpose and responsibilities | I/O; Int; Ext; Contract | Failure / safety restriction | Acceptance evidence |
|---|---|---|---|---|
| Learning/version proposal — P4 | Derive a proposed knowledge/skill version from an approved review. | VerificationReview → LearningProposal; Int: verification, Memory; Ext: none; `LearningProposal`. | Cannot modify Innate/Safety; no silent replacement or unapproved write. | All accepted versions retain review/evidence and previous versions remain retrievable. |
| Error detection and self-correction — P4 | Compare prediction with outcome; propose evidenced root cause and correction. | Prediction + actual + version → CorrectionProposal; Int: reasoning, verification; Ext: approved sandbox only; `CorrectionProposal`. | Uncertain cause is a hypothesis; failed regression blocks adoption. | Proposed correction cites mismatch, evidence, sandbox and regression results. |
| Retention evaluation — P4; release P7 | Measure old task performance before/after learning. | Frozen baseline + new candidate → RetentionReport; Int: test harness; Ext: approved test data; `RetentionReport`. | Invalid baseline → NOT EVALUABLE; benchmark approval required; no score authorizes deletion. | Report per-task and aggregate results, direction, baseline, uncertainty and leakage checks. |
| Consolidation/reflection — P5 | Replay protected snapshot to propose relations/summaries and re-evaluation. | Snapshot + scope → ConsolidationProposal; Int: Memory, verification; Ext: none; `ConsolidationRun`. | Backup and safety checks precede consolidation/forgetting; no unapproved deletion, overwrite or background run. | Every proposal links to source snapshot; failure leaves source unchanged. |
| Domain adapter — P5 | Provide domain vocabulary, context constraints and validation capabilities. | DomainContext + candidate → scoped validation/UNKNOWN; Int: Core contracts/Safety; Ext: separately approved domain resources; `DomainDescriptor/ValidationResult`. | Domain label is not expertise or truth; no direct policy change or executor bypass. | One Core handles at least two approved test domains with scoped provenance and isolation. |
| Body adapter — P5 | Report capabilities/consent and, only if approved, execute bounded requests and return feedback. | Capability query / authorized ActionRequest → capability or actual ActionFeedback; Int: Safety/approval; Ext: separately approved Body; `BodyCapability/ActionRequest/Feedback`. | No real-world action without explicit human approval; stale capability, unknown consent or changed target blocks. | No action on invalid approval/capability; feedback references exact request and environment. |
| Read-only projection/bridge — P6 | Supply sanctioned, sanitized snapshots and consistent stream to UI. | Authorized reads → snapshot/events; Int: telemetry, privacy gate; Ext: approved local transport; `ReadProjection`. | Separate read-only service boundary with no write-capable DB connection; no mutation routes. | Gap/restart/auth failure closes live display; Core remains usable without bridge. |
| 3D visualization — P6 | Map real events to conceptual/approved anatomical regions and accessible views. | Valid read projection → scene/timeline/status; Int: UI reader and catalog; Ext: approved new asset/browser; `RegionDescriptor/ActivityReference`. | Static visuals are not activity; no unapproved legacy GLB; UI remains read-only. | Each activity has real module/event/time evidence; fallback, keyboard, contrast and rotation verified. |
| Recovery/backup — P5 design; P7 validation | Protect history and restore only through authorized isolated procedures. | Snapshot/backup intent → backup or restore report; Int: Memory, audit, Safety; Ext: approved storage destination; `BackupManifest/RecoveryReport`. | Missing backup/integrity or authorization blocks risky change; never overwrite production silently. | Candidate restore proves integrity, lineage, high-water mark reconciliation and approval. |

## D. Data and knowledge architecture

### D1. Proposed logical records

All records are conceptual; exact schema, migrations, retention and transaction/write scope need approval. IDs are stable references; source identifiers alone do not prove trust or independence.

| Record | Essential fields / links |
|---|---|
| Source / experience | source ID, producer/acquisition method/time, consent/privacy, body provenance when known; experience ID, source ref, context, time, protected raw reference. |
| Observation | observation ID, experience/source refs, normalized content or protected reference, modality, quality, uncertainty, time and schema version. |
| Claim / hypothesis | claim identity and context, hypothesis revision, assumptions, alternative explanations, predictions, source refs, uncertainty. |
| Evidence | ID, source/derivation lineage, acquisition and environment, observation/result ref, claim/context applicability, quality/relevance, uncertainty, reviewer. |
| Verification review | claim ID/context/revision, complete evidence snapshot including opposing evidence, policy version, outcome, reason, actor, time, audit ref. |
| Knowledge version | stable knowledge ID, version/revision, content ref, status, confidence/uncertainty with method, evidence/review refs, actor/time, reason, supersedes ref. |
| Contradiction / exception | exact versions and context, conflicting evidence, affected scope, review outcome and time; an exception is not automatic global disproof. |
| Audit / event | actor/action/reason/transaction/revision and event identity/time; sanitized operational telemetry is distinct from durable audit evidence. |

The Lock's states are `RAW_EXPERIENCE`, `OBSERVATION`, `HYPOTHESIS`, `UNDER_INVESTIGATION`, `VERIFIED`, `EXCEPTION`, `DISPROVEN`, and `NEEDS_REVIEW`. Rejection, correction and supersession are recorded as version/review relationships and outcomes, not silent erasure or an unapproved new status. An `EXCEPTION` has bounded applicability. An old verified version remains historical when superseded; it is not automatically current truth.

### D2. Transition and consistency guards

1. Intake may create an observation only in a separately authorized storage scope; a single experience or hypothesis cannot become `VERIFIED` merely by being stored.
2. Verification reviews current claim/context/revision, supporting **and opposing** evidence, lineage, relevance, quality, uncertainty and approved independence criteria. Identity, counts or duplicated/copy-derived sources alone do not establish independent evidence.
3. A proposed transition rechecks revision and evidence in the same serialization/transaction boundary as the new immutable version, evidence links and audit record. Stale revision, missing policy, failed commit or failed audit yields explicit failure, no partial success.
4. New contradiction **or discovery that support is insufficient** records assessment and moves affected current use to `NEEDS_REVIEW` atomically under an approved policy; a historic verified version remains preserved but must not be shown or consumed as current truth during review. If the gate cannot be enforced, block affected verified reads/uses.
5. Corrections and supersessions create new versions, link prior versions and record reasons. Confidence is not an uncalibrated probability and never substitutes for evidence. Exact confidence representation, evidence sufficiency, transition rules, and review authority are **HUMAN DECISION REQUIRED**.
6. The current schema has append-only triggers for knowledge versions, event and audit logs, not all provenance tables. **HUMAN DECISION REQUIRED** for immutable provenance scope, retention, privacy and lawful deletion; do not execute SQL.

### D3. Recovery design

Subject to separate approval, create a consistent backup via an appropriate SQLite backup mechanism and record schema, checkpoint, source, time, integrity and authorization. Restore first to an isolated candidate, verify integrity and lineage, compare audit/event/version high-water marks and reconcile newer records. Production restore, bulk modification, deletion or older-backup overwrite requires a separate explicit decision. Backup is not proof of recovery until restore is independently exercised under approved scope. Journal mode, retention, encryption, key management, backup destination, RPO/RTO and restore authority are **HUMAN DECISION REQUIRED**.

## E. Memory architecture

| Category | Purpose and relationship | Introduction / constraints |
|---|---|---|
| Working | Bounded ephemeral per-cycle context: current inputs, evidence references, pending tasks. | P1 concept; current cycle objects are not a durable working-memory service. Limits and lifetime require approval. |
| Episodic | Source-linked experiences and outcomes in their context/time. | Future approved storage; feed gap detection and evidence, not automatically semantic truth. |
| Semantic | Contextual, versioned claims, verified/review states and evidence links. | Future approved verification/storage; `NEEDS_REVIEW` cannot be used as current verified truth. |
| Procedural / skill | Versioned, evaluated method descriptions and permitted applicability, not executable authority. | P4+ only if justified; invoking a skill still requires Safety and any human approval. |
| Adaptation context | Body/domain-specific limits and transfer evidence referencing semantic/skill versions. | P5; not a new independent Brain or unconditional global fact. |
| Knowledge index | A rebuildable lookup over authorized records, not another source of truth. | Introduce only when needed; validate/rebuild against authoritative revisions. |
| Consolidated view | Versioned summaries/relations with links to source records and checkpoint. | P5; proposals cannot delete or replace raw/verified history. |

The Lock's research formula `S = (0.35 × N) + (0.35 × E) + (0.30 × U) − (0.40 × D)` remains a research reference. Definitions, measurement, bounds, missing inputs and calibration are **HUMAN DECISION REQUIRED**. No ranking or forgetting behavior is approved merely by the formula.

## F. Intelligence and learning architecture

P2 compares explicit observations with available, approved context; if no trustworthy memory is available it returns `UNKNOWN`, not a fabricated gap. Curiosity produces traceable questions; reasoning compares bounded premises; hypothesis generation adds assumptions, alternatives and predictions. P3 plans a test, requests Safety/approval and isolation, then records only an actual result as evidence. Verification considers both support and contradiction. P4 proposes a version or correction only after a review and guarded current-revision recheck. P5 consolidation and goals build on protected records; feedback can return to an earlier step.

Current Phase 1 implements no Curiosity, hypothesis engine, reasoning, experiment executor, verification, learning or consolidation. No scientifically reliable open-domain understanding, automatic medical advice, autonomous research or guaranteed scientific truth is claimed. Structured claim vocabulary and the treatment of unsupported Gujarati free text require approval; a human annotation remains a claim, not verification.

## G. Continual learning and catastrophic-forgetting protection

1. Freeze a versioned pre-learning benchmark, test environment, prior-capability baseline and independent held-out cases. Track task order, domains, seeds and data provenance; check data leakage.
2. Evaluate a candidate in isolation using source-linked evidence, old-capability regression and contradictory cases before any approved adoption. Keep protected versions and their applicability; flag unresolved review rather than silently preferring old or new.
3. For an approved higher-is-better metric with positive baseline, report `retention = post-learning score / baseline score × 100%`, per task and aggregate. Exactly 95% does **not** satisfy the Lock's strictly **greater than 95%** target. If baseline is zero/negative or the ratio is invalid, report `NOT EVALUABLE`; report lower-is-better errors separately.
4. Dataset, sample sizes, per-task versus aggregate pass rule, acceptable uncertainty and relevant domains are **HUMAN DECISION REQUIRED**. The target is not an observed result. A single aggregate can mask a failed task, so report worst-task results even before a pass rule is approved.
5. Regression or guard failure blocks adoption; preserve old state, produce a correction proposal and reconcile before retry. A rollback is a new history-preserving decision, not an unreviewed production restore. Back up and run safety checks before consolidation/forgetting; deletion needs separate approval.

This approach reduces measurable regression risk; it cannot prove that catastrophic forgetting is eliminated across all future tasks.

## H. Safety, security and governance

| Boundary | Required design |
|---|---|
| Capability and permission | Default deny/defer for unknown, stale, unavailable or out-of-scope capabilities; goals and plans grant no permission. |
| Human approval | Physical action, hardware control and outside-system change require explicit human approval; code, architecture, safety, permissions, significant configuration and bulk/delete/structural DB changes require approval. Bind any future receipt to actor, target, action, scope, policy, environment and validity/revocation; mechanism **HUMAN DECISION REQUIRED**. |
| Sandbox | Risk classification and verified isolation precede any separately authorized executor. A name or flag called `sandbox` is not evidence of isolation. |
| Routine learning writes | Owner-selected current-scope Option C keeps Memory Persistence DISABLED; no persistent write or database operation is authorized. Any future write scope, authorization and durability remain **HUMAN DECISION REQUIRED**. |
| Privacy | Consent before sensors; protect raw experience, minimize and redact telemetry; no secrets or unapproved external data transfer. Retention, access and encryption require approval. |
| Isolation | Failure of UI/Body/adapter does not alter Core policy. Read-only UI service must be structurally separate from write capability; Python conventions and hidden buttons are not security boundaries. |
| Audit and recovery | Version state changes and decisions with actor/reason; never confuse volatile events with durable audit. Backup and safety checks before consolidation/forgetting and risky changes. |
| Autonomy | No self-expansion of permissions, Safety weakening, uncontrolled network access or production code/DB/UI changes. Physical or external action never follows from a generated goal alone. |
| Quiet behavior | Internal heartbeat stays silent; suppress unnecessary repeated output without silently suppressing critical alerts. Alert policy remains **HUMAN DECISION REQUIRED**. |

## I. One Brain, many domains and many Bodies

These are **proposed interfaces**, not APIs that currently exist:

```text
DomainAdapter.describe() -> DomainDescriptor(domain_id, version, vocabulary,
    applicable_contexts, known_limits, validation_capabilities, declared_tools)
DomainAdapter.validate(candidate, evidence_refs, context) ->
    ValidationResult(status, rationale, provenance, uncertainty)
BodyAdapter.describe_capabilities() -> BodyCapability(body_id, adapter_version,
    environment, sensor/action scopes, constraints, consent, freshness)
BodyAdapter.execute(authorized_request) -> ActionFeedback(request_id, outcome,
    observed_time, environment, evidence_or_error)
```

Core requests adapters through contracts; adapters cannot mark a claim verified, change policy, or grant their own permissions. The domain validation result is evidence for an independently guarded review. Keep domain context and provenance attached to facts; cross-domain transfer is a new bounded hypothesis requiring applicability and evidence checks. Medical, agricultural or engineering labels imply no certified expertise.

The action path is proposal → current capability/consent → Safety → applicable explicit human approval → authorized bounded executor → actual feedback. Bind approval to the exact target and plan; capability change or expired/revoked approval forces re-evaluation. No real device, sensor, domain resource or network is authorized by this blueprint. Multiple Bodies do not require multiple Brains or merge their context silently.

## J. Technology stack and dependencies

Recommendations are not dependency installation, update, license approval, or permission to operate a service.

| Technology | Why / phase | Mandatory or optional; offline | License and maintenance |
|---|---|---|---|
| Python standard library | Core contracts, local coordination, in-memory events, P1+ | Core direction; locally usable without an AI service. Supported Python versions require owner approval. | Python license; review actual runtime distribution and support lifecycle. |
| SQLite through standard library | Candidate approved local persistence, later phases | Optional until explicit schema/path/write approval; offline capable. P1 persistence remains disabled. | SQLite is public domain with distribution considerations; review exact packaged components and migrations. |
| Native HTML/CSS and TypeScript | Existing conceptual UI, P1/P6 | UI workstream only; local build/runtime can be offline once dependencies are available. | Browser support and tooling versions must be maintained; no backend dependency for static view. |
| Three.js | Existing conceptual 3D rendering, P1; potential P6 visuals | UI runtime dependency; offline when locally available. | Existing lock metadata says MIT; assess model licenses and asset provenance separately. |
| Vite, TypeScript, npm | Existing UI build/preview tools | Development-only; offline execution depends on installed local packages; serving requires separate approval. | Existing manifest pins versions; verify compatibility, lock graph, licensing and vulnerability data under separately approved scope. |
| Test runners/browser harness | Independent P1–P7 validation | Optional and separately approved; use local isolated tools where possible. | Prefer standard-library tests; any new runner, browser installation or license needs approval. |
| Local sandbox/isolation tooling | Controlled experiments, P3+ | Optional, not a verified isolation boundary until reviewed and tested. | Exact technology, platform permissions and maintenance are **HUMAN DECISION REQUIRED**. |
| External services | Optional adapters only, never Core dependency | Offline Core is required; external service/network use requires explicit approval. | Cost, privacy, license and data transfer risks require review; no mandatory paid API/key. |

Existing UI manifest declares `three` 0.187.0, `@types/three` 0.187.0, TypeScript 7.0.2 and Vite 8.4.1. The preceding static audit found lockfile metadata including MIT, Apache-2.0, MPL-2.0, ISC and BSD-3-Clause; it was not a legal or vulnerability audit. This document approves no dependency change.

## K. Folder and file architecture

Paths are relative to `new-brain-project/`. `[existing]` means observed, not accepted; `[candidate]` means future proposal only. No path below authorizes a file. Before creating any file, audit existing responsibility and obtain explicit Human Owner approval.

```text
docs/                                      [existing] specifications, Phase 0–7 plans
  MASTER_ARCHITECTURE_BLUEPRINT_PHASE_0_TO_7.md   [this draft]
phase1_greenfield/                         [existing; preserve]
  phase1-correction-backup.zip             [existing; preserve untouched]
  src/baby_brain/
    __init__.py, contracts.py              [existing]
    perception.py, attention.py            [existing]
    innate_core.py, safety_governor.py     [existing]
    memory_foundation.py, coordinator.py   [existing]
    event_telemetry.py                     [existing]
    curiosity.py, reasoning.py             [candidate P2]
    experiments.py, evidence.py           [candidate P3]
    verification.py                       [candidate P3]
    learning.py, correction.py            [candidate P4]
    consolidation.py, goals.py            [candidate P5]
    domain_adapter.py, body_adapter.py     [candidate P5]
  database/schema.sql                      [existing design only]
  ui/brain-ui/                             [existing]
    package.json, package-lock.json        [existing]
    tsconfig.json, vite.config.ts, index.html [existing]
    src/main.ts, src/app.ts               [existing]
    src/brain/{brainScene,regionCatalog,connections}.ts [existing]
    src/telemetry/{contracts,telemetryReader}.ts [existing]
    src/status/{moduleStatusPanel,statusMapping}.ts [existing]
    src/accessibility/statusTable.ts       [existing]
    src/timeline/activityTimeline.ts       [existing]
    src/styles/brain.css                  [existing]
  tests/unit/, tests/integration/, tests/ui/ [candidate; independent Tester]
  [future separately approved backup location and read-only bridge]
```

Candidate files are illustrative ownership slices, not a mandate to introduce abstractions or a fixed final physical layout. Shared contracts and existing cohesive modules should be extended only when justified and approved. `tests/` is not an assertion that test files already exist. Future backups must use an approved destination; do not overwrite or relocate the existing correction archive.

**Potential P1 modifications after approval:** `contracts.py`, `event_telemetry.py`, `coordinator.py`, UI `app.ts`, telemetry `contracts.ts` and reader, status mapping/panels, CSS, and possibly `schema.sql` if provenance design is approved. Inspect exact correction scope against the latest audit before editing. Perception, Attention, Innate and Safety can be retained; their policy/validation changes are not preapproved. Project Lock, existing specs, legacy code/assets and backup are not modification targets.

## L. Architecture diagrams

All future components and arrows are proposed; present-day capability is determined by Section B, not by diagram position.

### L1. Complete system

```mermaid
flowchart LR
  Input["Approved input / Body feedback"] --> P["Perception / Attention"]
  P --> C["Core coordinator"]
  C --> I["Gap / Curiosity / Reasoning / Hypothesis"]
  I --> X["Experiment proposal"]
  X --> S["Safety and applicable human approval"]
  S --> Ex["Separately authorized executor"]
  Ex --> E["Evidence and provenance"]
  E --> V["Verification / contradiction"]
  V --> L["Learning / correction proposals"]
  L --> M["Memory and knowledge boundary"]
  M --> I
  M --> Con["Consolidation / goal proposals"]
  Con --> I
  C --> T["Actual Core telemetry"]
  I --> T
  V --> T
  L --> T
  T --> R["Future approved read-only projection"]
  R --> UI["Separate 3D UI / 2D fallback"]
```

### L2. Experience to knowledge

```mermaid
flowchart TD
  A["Raw experience + source"] --> B["Observation + context"]
  B --> C["Hypothesis / alternatives"]
  C --> D["Evidence, including opposition"]
  D --> E{"Current revision reviewed?"}
  E -->|"No / insufficient"| F["UNDER_INVESTIGATION or NEEDS_REVIEW"]
  E -->|"Approved criteria met"| G["New VERIFIED version"]
  G --> H["Protected consolidation proposal"]
  H --> I["Re-evaluate against new evidence"]
  I -->|"Contradiction / insufficient support"| F
  F --> J["Correction / exception / disproven review"]
  J --> K["New version; prior history retained"]
```

### L3. Memory and consolidation

```mermaid
flowchart LR
  W["Working context"] --> EP["Episodic source-linked records"]
  EP --> EV["Evidence and verification"]
  EV --> SE["Semantic versioned knowledge"]
  SE --> SK["Procedural skills / adaptation context"]
  EP --> SN["Protected snapshot"]
  SE --> SN
  SN --> BA["Approved backup + safety check"]
  BA --> CO["Consolidation proposal"]
  CO --> VR["Review / guarded new version"]
  VR --> SE
  SE --> IX["Rebuildable index"]
```

### L4. Curiosity to verification

```mermaid
flowchart TD
  G["Known gap / uncertainty"] --> Q["Question proposal"]
  Q --> R["Reasoning and alternatives"]
  R --> H["Falsifiable hypothesis"]
  H --> P["Experiment plan"]
  P --> A{"Safety, isolation and applicable approval"}
  A -->|"Blocked / unknown"| U["DEFER / BLOCKED"]
  A -->|"Authorized"| X["Actual execution"]
  X --> E["Evidence + source lineage"]
  E --> V["Current-revision verification"]
  V -->|"Insufficient / conflict"| G
  V -->|"Approved review"| L["Learning proposal"]
```

### L5. Core, domains and Bodies

```mermaid
flowchart LR
  Core["One Brain Core"] --> DC["Domain contract"]
  DC --> D1["Domain A adapter"]
  DC --> D2["Domain B adapter"]
  Core --> Gate["Safety + human approval"]
  Gate --> BC["Body capability contract"]
  BC --> B1["Body A adapter"]
  BC --> B2["Body B adapter"]
  B1 -->|"Actual scoped feedback"| Core
  B2 -->|"Actual scoped feedback"| Core
```

### L6. Core/UI read-only communication

```mermaid
flowchart LR
  Core["Core producers"] --> T["Event store / snapshot"]
  T --> Bridge["P6 approved read-only projection"]
  Bridge --> Validate["Manifest, checkpoint, identity, order, freshness"]
  Validate -->|"Valid evidence"| UI["UI: status and timeline"]
  Validate -->|"Invalid, stale, gap or disconnect"| Stale["UNKNOWN / STALE / UNAVAILABLE"]
  UI -. "No write, approval or action route" .-> Block["No Core mutation"]
```

### L7. Safety and approval

```mermaid
flowchart TD
  Proposal["Goal / plan / request"] --> Cap["Current capability, context, consent"]
  Cap --> Safe{"Safety policy and risk"}
  Safe -->|"Unknown / prohibited"| Stop["DENY / DEFER; no execution"]
  Safe -->|"Potentially permitted"| Approval{"Applicable human approval verified?"}
  Approval -->|"No / stale / revoked"| Stop
  Approval -->|"Yes or not required by approved policy"| Isolation{"Required isolation verified?"}
  Isolation -->|"No"| Stop
  Isolation -->|"Yes / not applicable"| Execute["Authorized bounded executor"]
  Execute --> Feedback["Actual result / explicit uncertainty"]
  Feedback --> Audit["Evidence and audit"]
```

The diagram's “not required” branch never permits physical, hardware or external-system action without the Lock-required explicit human approval.

### L8. Anatomical hierarchy and visualization boundary

```mermaid
flowchart TD
  Biological["Biological reference — educational anatomy"]
  Biological --> Frontal["Frontal lobe"]
  Frontal --> PFC["Prefrontal cortex"]
  Biological --> Parietal["Parietal lobe"]
  Biological --> Temporal["Temporal lobe"]
  Biological --> Occipital["Occipital lobe"]
  Biological --> Cerebellum["Cerebellum"]
  Biological --> Stem["Brainstem"]
  Stem --> Midbrain["Midbrain"]
  Stem --> Pons["Pons — structural context"]
  Stem --> Medulla["Medulla oblongata"]
  Biological -. "Conceptual analogy only; no equivalence" .-> Modules["Distinct software module identities"]
  Modules --> Evidence["Actual validated telemetry"]
  Evidence --> UI["P6 read-only display, only after approval"]
```

Containment arrows here represent anatomy, not software ownership, message paths or complete neural connectivity. The supplied image has been inspected, but exact boundaries, image rights and model representation remain unverified.

### L9. Controlled communication and independently enforced Safety

```mermaid
flowchart LR
  Sender["Module / approved adapter"] --> Envelope["Typed envelope + route"]
  Envelope --> Validate["Identity, contract, purpose, route validation"]
  Validate -->|"Invalid / unavailable"| Reject["Explicit correlated rejection"]
  Validate -->|"Valid"| Receiver["Allowed receiver boundary"]
  Receiver --> Safe{"Safety and applicable approval"}
  Safe -->|"Denied / unknown"| Reject
  Safe -->|"Authorized"| Result["Bounded processing / explicit result"]
  Result --> Trace["Actual safe trace / telemetry"]
  Coordinator["Coordinator: workflow and correlation"] -. "No policy or Safety override" .-> Receiver
  Trace --> Projection["Separately approved read-only projection"]
```

This is a logical contract, not an installed bus, network or Phase 6 bridge. The receiver and Safety boundaries independently enforce their own approved permissions; Coordinator participation is not a substitute for either.

## M. Phase-by-phase implementation roadmap

Every phase uses a separate approved scope, Developer implementation where applicable, independent Tester evidence and Human Owner gate. No phase auto-starts because this document exists.

| Phase / objectives and scope | Inputs / dependencies → outputs and deliverables | Risks, focused tests and exit / next gate |
|---|---|---|
| **0 — governance and preparation** | Lock, existing plans, decision history → authority map, contracts strategy, module inventory, test strategy, decision register and reviewed architecture. | Conflicting status or unapproved design must be visible. Review traceability and no duplicate responsibility; Human Owner accepts architecture and exact next scope. |
| **1 — foundation and UI** | P0 decisions, greenfield source and latest audit → retain/correct Core and static read-only UI, no DB persistence or Phase 6 bridge. | Incomplete ID sets, live gate, duplicate history, concurrent status, evidence, liveness and contrast. Test 60 seconds, 50/10, stage failures, static/UI/security. Exit only after fixes, separate independent acceptance and Human Owner approval. |
| **2 — intelligence** | P1 accepted; approved context availability and proposal/claim contracts → gap, questions, bounded reasoning, hypotheses and goal proposals. | Disabled memory can block durable/contextual use: decide approved persistence or bounded ephemeral mode; do not assume one. Test unknown context, no truth promotion, bounded loops and provenance. Exit after contract/safety evidence and Human Owner acceptance. |
| **3 — experiment/evidence/verification** | P2 proposal contracts, approved evidence policy, isolation and action scope → plan, controlled execution if separately authorized, actual evidence, review/contradiction guards. | False independence, unisolated execution, stale evidence and unauthorized effects. Test negative authorization, lineage, revision races and atomic review. Exit only on accepted guards and approved evidence policy. |
| **4 — learning/correction** | P3 review and approved versioned storage, regression benchmark → learning/correction proposals, history-preserving updates and retention reports. | Forgetting, leakage, stale review, invalid score. Test guarded version writes, rollback proposals, contradictions, held-out retention. Exit after approved metrics and independently demonstrated evidence. |
| **5 — consolidation/goals/adapters** | P4 accepted versions, approved backup/recovery, goal and adapter scopes → non-destructive consolidation, bounded goals, domain/Body contracts and approved adapters if any. | Data loss, false transfer or unapproved physical action. Test immutable snapshots, backup gate, no-progress goals, capability change, isolated adapter feedback. Exit with safe boundaries and Human Owner acceptance. |
| **6 — full 3D and integration** | Accepted event contracts and P5 outputs, approved bridge/origin/auth/freshness, reference image and asset provenance → proposed nine-region anatomical model with hierarchy, sanitized read-only integration, accessible live visualization and replay. | Fake/stale activity, misleading anatomy-to-module equivalence, inaccessible internal regions, privacy leakage, asset license. Independently validate anatomy against approved reference, region hierarchy, accessibility, checkpoint/stream consistency, auth failure, event evidence and Core independence. Exit after approved independent browser/bridge evidence. |
| **7 — release validation** | Accepted earlier phases, frozen candidate, approved test data, isolation and thresholds → integrated results, recovery and retention evidence, residual risk and release recommendation. | Missing evidence, unsafe actions, benchmark bias, data loss. Run approved E2E, safety, recovery, offline, regression and performance suites. Release only with all mandatory evidence and explicit Human Owner decision. |

P6 read-only telemetry does not authorize experience submission, approvals or device commands through the visualization. Any future non-coder input or safe-test control needs its own separately designed and approved command boundary; the current UI remains read-only.

The Section B2 communication contract is a future cross-phase proposal, **not an authorization or assigned implementation phase**. The Human Owner must first resolve its policies and approve a phase-specific scope; later Domain/Body integration additionally depends on the applicable P5 and action-approval gates. Phase 1 correction scope and conceptual UI remain as previously approved.

## N. Testing and quality strategy

The Architect defines acceptance, the Developer supplies testable implementation and reports its own checks accurately, and the Tester independently authors/runs approved tests wherever practical. Neither Developer checks nor static diagnostics substitute for independent acceptance. No test, build, server, browser, device, database or external call is authorized by this blueprint.

| Test layer | Phase and scope | Evidence / failure treatment |
|---|---|---|
| Unit | Each phase, each changed module | Typed inputs/outputs, boundary values, error paths, deterministic behavior where required. Failure blocks affected module. |
| Contract | P1 onward | Version, IDs, provenance, read-only surface, schema rejection, status/freshness and cross-language DTO meaning; unsupported versions fail explicitly. |
| Integration | Each phase at changed boundaries | Injected dependencies, transaction/guard failure, bounded concurrency and actual event causality; isolated data only under approval. |
| Regression | After every approved change | Re-run relevant prior behavior and negative Safety cases; freeze baseline and report failures, not just totals. |
| Knowledge consistency | P3–P7 | Current revision, context, lineage, competing evidence, contradiction, atomic `NEEDS_REVIEW` and old-version retrieval. |
| Continual learning / retention | P4–P7 | Held-out old tasks, baseline/post scores and `>95%` target under approved valid metric; invalid baseline is NOT EVALUABLE. |
| Safety/security | All phases; full P7 | Missing/stale/forged/revoked approval, unapproved scope, policy tampering, network/storage permissions and executor-spy zero-call assertions. |
| Reliability/recovery | P3–P7 | Failure injection, corruption, interruption, isolated candidate restore, high-water reconciliation; approved thresholds and storage scope. |
| UI/Core | P1 static seam; P6 bridge | Identity, exact expected IDs, handshake, gap/restart/duplicate/replay, correlation, stale display, provenance, read-only boundary, contrast/keyboard/fallback/Chrome/Edge. |
| Controlled message contract | Future approved phase only | Envelope metadata/version, sender binding and allowed route, mandatory Safety, conflicting/duplicate IDs, independent correlations, trace failure, timeout ambiguity, concurrent delivery/interruption and bounded-state fail-closed behavior; assert no unauthorized or repeated effect. |
| Anatomical representation | P6, separately authorized | Human-reviewed reference/license and scientific hierarchy; nine selectable labels including nested regions; accessible internal view and analogy disclaimer; actual telemetry only and no UI command channel. |
| Domain/Body | P5+ | Context isolation, transfer constraints, changed capability/consent, approval binding, no executor call for blocked request; devices require separate approval. |
| End-to-end/offline/performance | P7 | Approved representative scenarios, disconnected offline environment, latency/resource/soak measures and recoverability; thresholds decided before run. |

Avoid redundant full audits after every edit: run focused changed-boundary and relevant regression checks once per approved change set; defer complete cross-system, long-run and release suites to P7. A new defect is tracked until correction and independent retest. Record artifact/version, environment, test data/seed, input, expected/actual, pass/fail/blocked, evidence and reviewer. Skipped or unrun is not PASS.

### Mandatory Phase 1 independent test matrix

- Valid manifest/snapshot versus empty, mutually incomplete, duplicate, missing, extra and invalid module IDs; valid readiness handshake versus absent, rejected, changed stream/epoch and gap.
- UI stream-lifetime duplicate before and after snapshot, reordered sequence, concurrent cycles with one completion/failure, terminal status with missing evidence, silent subscription and historical timeline. Do not invent a UI timeout.
- Core 59.999/60-second monotonic boundary, repeated snapshot reads, two active correlations, failure of either, 10/11 incomplete correlations, 50/51 IDs, buffer gap and fresh restart identity.
- Stage and telemetry failures, Safety ALLOW/DENY/DEFER matrix, disabled Memory no-side-effects, no UI-to-Core mutation, privacy-safe events.
- Static preview, WebGL fallback, keyboard, high contrast independent of reduced motion, reduced motion and responsive layout in approved Chrome/Edge scope.

## O. Final system acceptance criteria

These are future observable gates, not current results:

1. Every mandatory phase gate has recorded independent results, explicit failures resolved or risk-accepted where the Lock permits, and Human Owner approval. Unrun mandatory cases block release.
2. For every approved negative authorization scenario, observed unauthorized executor calls equal **zero**; Safety policy changes and Body actions cannot bypass their guarded route.
3. In the approved knowledge test set, **zero** single experiences, hypotheses, copied-source labels or stale-revision reviews are promoted solely by their presence; each accepted version has exact provenance, context, review and evidence, and prior versions are retrievable.
4. In all approved contradiction/insufficiency interleavings, affected current verified use is blocked or `NEEDS_REVIEW`; no failed transaction leaves a partial accepted version/audit.
5. On the approved valid retention benchmark, the Lock's `>95%` target is assessed with recorded baseline/post scores, sample and uncertainty. Exactly 95% fails that target; invalid baseline is NOT EVALUABLE. Overall/per-task release rule needs approval.
6. All displayed live activity in the approved UI test set has an actual source event/state, identity and time; all invalid/gap/stale/restart cases fail closed. Static view fabricates **zero** activity events.
7. An approved offline test demonstrates required Core operations without external AI APIs or keys; separately approved isolated tests demonstrate backup integrity and candidate recovery without unauthorized production changes.
8. Approved representative domain/Body tests show one Core, preserved context and no execution without applicable authorization. Performance, resource and long-run thresholds are set by Human Owner before measuring; absent thresholds/evidence block that gate.
9. If the communication proposal is included in an approved phase, independent evidence shows validated allowed routes, distinct message/event identity, isolated correlations and safe traceability; unknown routes, spoofing, unsafe retries, unavailable deduplication and timeout uncertainty produce no unauthorized or repeated effect.
10. If the Phase 6 anatomical model is included in release scope, all nine regions and their nested relationships are independently reviewed against the approved reference; the UI distinguishes anatomy from software modules and displays no fabricated activity. Missing image provenance, scientific review or accessibility evidence blocks that acceptance.

## P. Risks, unknowns and Human Decisions

All rows below remain **HUMAN DECISION REQUIRED** unless a later explicit decision is recorded. Recommendations are conservative proposals, not self-approval.

| Decision / uncertainty | Why and options / recommendation | Impact of postponement |
|---|---|---|
| Phase 1 correction scope and independent test authorization | Previously unresolved after the latest static audit's FAIL. **2026-12-04 Owner decision: OPTION A — MINIMAL CORRECTION, scope selection approved only.** Reason: retain the approved Phase 1 architecture while addressing only defects established by the independent static audit. No unnecessary new modules/files, legacy code/database/data reuse, Phase 2 development or architecture/scope expansion. This decision does **not** authorize a Developer to start, any source changes, tests, builds, servers, browsers, database operations or dependency installation. Exact correction execution and each independent validation activity still require separate explicit Owner approval. Other unresolved policy and specification conflicts remain open. | Until separately authorized correction and independent acceptance, Phase 1 cannot be accepted and Phase 2 implementation remains blocked. |
| UI freshness, silent-stream liveness and clock | Choose trusted liveness/freshness semantics without comparing unrelated monotonic clocks; no 5-second proposal is approved. | No verified current ACTIVE/live claim under uncertainty. |
| Expected module set and planned visual scope | Define authoritative versioned set and Phase 1 representation consistent with Lock; reject mutually partial sets. | Complete manifest/snapshot and 3D scope acceptance blocked. |
| Event handoff and stream-lifetime identity | Choose trusted duplicate proof, snapshot/checkpoint, ordering, replay, timestamp serialization and Core batch/UI callback mapping. | Robust live integration and independent identity validation blocked. |
| Ten-cycle overflow wording | Clarify whether terminal events may continue to close existing correlations while new ACTIVE correlations are rejected; do not weaken explicit fail-closed limit. | Boundary test expectations and recovery interpretation remain ambiguous. |
| Safety evidence/approval matrix | Define evidence needed even for low-risk allow; design verified, scoped, revocable human approval. | A complete policy matrix and any approved effectful execution cannot be accepted. |
| Phase 1/2 memory and storage | Choose continued disabled/ephemeral scope or explicitly approved schema, path and routine writes; no assumed persistence. | Durable experience and memory-backed intelligence remain blocked. |
| Provenance immutability and privacy | Decide which source/evidence records are append-only, retention/deletion, consent, raw text limits, redaction, encryption and keys. | Schema evolution and privacy-sensitive storage blocked. |
| Evidence, confidence and state transitions | Define source independence, sufficiency, claim vocabulary, uncertainty/calibration, reviewers and supported promotion/contradiction rules. | Verification and knowledge promotion blocked. |
| Attention and importance formula | Define routing factors and N/E/U/D meanings, bounds and measurement; preserve `UNKNOWN` until approved. | Prioritization based on an unapproved policy remains unavailable. |
| Experiment isolation and execution | Choose reviewed environment, resource/stop limits, effect classifications and authorization. | P3 may plan but cannot execute an unapproved experiment. |
| Retention benchmark and quality thresholds | Approve datasets, held-out protocol, scoring direction, per-task/aggregate gate, uncertainty and performance thresholds; preserve Lock `>95%` target. | Retention and release metrics cannot be evaluated or accepted. |
| Backup/recovery policy | Approve destination, retention, integrity, reconciliation, RPO/RTO and restore authority. | Persistent evolution, risky consolidation/forgetting and recovery acceptance blocked. |
| Domain and Body scope | Select domains, approved knowledge sources, capability/consent, action limits, isolation and device approvals. | Adapters remain interfaces/proposals only; no physical action. |
| Anatomical reference and scientific review | **2026-12-04:** Owner supplied and designated the anatomy image; inspection is complete. Still identify original source/rights and approve permanent reference location, reproduction/derivative use as applicable, anatomical labels/hierarchy, internal views, accessible representation and scientific review. The previous missing-image decision is superseded, not erased. | P6 model creation/acceptance remains blocked pending applicable provenance, rights, model design and scientific review; the inspected image alone does not establish anatomical accuracy. |
| Controlled message policy and phase | Approve phase/scope, route registry, sender authentication/authorization, message version and status state machine, priority or continued unset state, identity scope, capacity/retention, trace/privacy, timeout/retry, ordering, delivery atomicity/idempotency and recovery. Approve transport and durability separately; do not transfer the 50/10 event limits to messages. | Generalized communication implementation, guaranteed traceability or effectful retries blocked; existing Phase 1 constraints remain unchanged. |
| Phase 6 bridge, asset and operator controls | Choose local transport, origin/auth/TLS, data projection, approved new model/license and any **separate** input/safe-test command design. | Live integration, anatomical model and non-read-only operator controls blocked. |
| Dependency, tooling and browser support | Review existing pinned versions, transitive licenses/security and approve any future tool/version or minimum browser support. | Reproducible build and independent browser acceptance remain unverified. |
| Specification approval headers and historical documents | Record conversational approvals without overwriting history; distinguish prototype status from greenfield. | Document authority/status ambiguity persists. |
| Critical alerts and sensor policy | Define repeated-alert handling, local speech/sensor consent and privacy. | Sensor/voice behavior remains unimplemented; critical alerts must not be silently suppressed. |

## Review and next action

The blueprint is complete as a **review draft**, not an implementation specification with all policy choices approved. The Owner has selected Phase 1 minimal correction scope, but has not authorized development or testing. Review the remaining decisions above and separately approve any precise correction execution and independent validation activities. Preserve the current foundation and backup; do not start Phase 2 implementation until Phase 1 has passed its approved independent acceptance and Human Owner gate.

## Change log

- Added Phase 6 human-brain-inspired anatomical design covering the nine requested regions, their scientific roles and relationships, nested anatomy, source limitations, conceptual-only mappings and reference-image approval gate.
- Added a proposed controlled communication contract covering the ten requested metadata fields, validation, routing, traceability, correlation, duplicate/failure/timeout handling, independent Safety and Domain/Body boundaries; priority remains unset until approved.
- Added explanatory diagrams, future-phase test and acceptance proposals, roadmap and Human Decision entries. No implementation or existing Phase 1 operating policy is approved by these additions.
- **2026-12-04:** Inspected and recorded the Human Owner's supplied anatomical reference, its labels and limitations; added region locations, source-checked relationships, Phase 6 visualization layers and remaining image-rights/scientific-review decisions. Controlled communication and Phase 1 boundaries remain unchanged.
- **2026-12-04:** Recorded Owner Decision 1: Phase 1 Option A — Minimal Correction is a scope selection only; development, source edits and independent validation remain separately unauthorized.
