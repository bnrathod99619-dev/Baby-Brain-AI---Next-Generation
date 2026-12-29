# Professional 3D Brain Dashboard
## 3D Brain Model and Region Mapping — Design Proposal v1

**STATUS: DRAFT — OWNER APPROVAL REQUIRED**  
**Project:** Baby Brain AI — Next Generation  
**Date:** 2026-12-04  
**Authority:** `PROJECT_LOCK_Gujarati_Master_v4.md` is the sole, highest Project Lock.  
**Scope:** Architecture and visual design only. No code, asset, package, database, test, server, browser, network, or implementation is authorized.

This proposal responds to the “Next Stage” in the Owner-supplied [Professional 3D Brain Dashboard Design Specification v1.0]. It does not approve that specification, select a model asset, or authorize dashboard development.

## 1. Design goal and evidence labels

Provide a clear, realistic 3D human-brain **anatomical base** that helps the Owner explore the seven Phase 1 Core module identities and their relationships, without suggesting that Baby Brain software runs in equivalent human brain regions. The model communicates **where to look in the dashboard**, not a scientific claim about biological localization.

Every displayed item belongs to one visibly distinguished class:

| Class | Visual treatment | What it means |
|---|---|---|
| **Anatomy** | Neutral, static brain surface and optional anatomical labels | A model asset, not Core state or evidence of intelligence. |
| **Conceptual module anchor** | Labeled, non-anatomical pin/ring/side marker, connected by a static `CONCEPTUAL MAP` line | A dashboard location for a software module. Not a biological-equivalence claim. |
| **Architecture connection** | Thin static line labeled `CONTRACT` | A documented software interface/dependency only; not a neural pathway or live traffic. |
| **Actual telemetry evidence** | Distinct event-linked marker/trace with module, event/correlation reference, time and status | Allowed only after a validated, approved Core telemetry source supplies the evidence. |
| **Static preview** | Persistent `STATIC PREVIEW — NO LIVE CORE TELEMETRY` label | No actual runtime activity is being displayed. |

No unlabelled glow, pulse, traveling particle, heartbeat, or animation may imply live activity. A static decorative element must remain distinguishable from an event-linked marker in color, shape, text, legend and accessible status table.

Preserve the approved Phase 1 freshness boundary: the UI uses its own clock; after 60 seconds without valid evidence or immediately when a suspended tab resumes, previously ACTIVE presentation becomes STALE. Only new valid evidence can restore ACTIVE. Never compare UI and Core monotonic clocks or let a snapshot read renew Core activity.

## 2. Authority and existing design constraints

This proposal follows:

- Project Lock v4: brain-inspired functions are design inspiration, not an instruction to copy human anatomy; UI status/activity must be based on real Core telemetry; no fake activity; unapproved UI changes or execution are prohibited.
- [Owner Dashboard Design Specification v1.0]: Gujarati-first, seven dashboard areas, truthful status, read-only Core/UI boundary, no Memory persistence in Phase 1, and no implementation permission.
- [Phase 1 3D UI Foundation Implementation Specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md): Phase 1 is a conceptual static shell; an approved new anatomical model and advanced visualization/full integration belong to the later Phase 6 workstream. Current work is design only.
- [Final 3D Brain UI Architecture](FINAL_3D_BRAIN_UI_ARCHITECTURE.md): no existing/unknown GLB reuse without review; model creator, origin, license and source must be recorded; conceptual regions are not biological equivalence.
- [Telemetry Contract v3 proposal](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md): draft only; live evidence needs validated identity, cycle, sequence, freshness and source. It is not approved or implemented, so this proposal does not enable LIVE mode.

The mapping below is a visual-design proposal. It must not be copied into Core module behavior, scientific documentation, user-facing claims of biological correspondence, or source-code constants until separately approved.

## 3. Proposed anatomical model specification

### 3.1 Model presentation

**Recommendation:** use a human-brain-shaped, anatomically credible surface mesh as a neutral visual base, shown in a stable three-quarter view on a dark, uncluttered background. Permit user-controlled 360-degree orbit and bounded zoom. The initial display should make left/right hemispheres and major outer lobes recognizable, if and only if those structures are actually represented by the selected asset. Avoid unsupported fine detail, medical claims, internal cutaway, surgical imagery, and labels that imply the software module occupies a named anatomical structure.

| Model property | Proposed requirement |
|---|---|
| Anatomy | External cortical surface as the initial view; recognizable hemispheres and major surface form; no internal structures unless separately designed, sourced and approved. |
| Orientation | A persistent orientation cue identifies subject-left/right, anterior/posterior and superior/inferior. Asset transform and orientation metadata must be recorded and checked before use. |
| Geometry | Static model geometry. It has no embedded “activity” animation, neural firing, breathing, or unexplained color changes. |
| Surface/lighting | Restrained, high-contrast material and lighting; enough detail to read as a brain, but labels, module pins and evidence markers remain legible. |
| Interaction | Orbit, zoom, reset view, select an accessible module anchor and open its information panel. No interaction sends a Core command. |
| Layout | Desktop-first central model with responsive panels; model can be reduced or hidden without losing status, evidence or navigation. |
| Non-3D equivalent | A keyboard-accessible 2D module/connection view and status table convey the same identities, states and evidence as the 3D scene. |
| Runtime state | In static preview, show only anatomy, module catalog and approved static contract edges. In live mode, event-linked visual marks require approved telemetry and appear separately from conceptual anchors. |

No exact polygon/texture budget, frame-rate target, minimum display size, supported browser version, asset format, rendering package, color palette, material shader, or LOD rule is claimed as settled. Those depend on the target hardware, asset, accessibility review and toolchain. They are explicit Owner decisions in §10 rather than silent Developer choices.

### 3.2 Asset provenance and selection

No model has been selected. Do not fetch, generate, install, import or run a model as part of this proposal.

Evaluate these future options:

1. **New commissioned/original asset:** best opportunity to control provenance and visualization needs; requires creator agreement, source files, rights and delivery criteria.
2. **Third-party licensed asset:** may reduce modeling work; requires license, attribution, commercial/redistribution terms, source provenance and modification rights review.
3. **Old prototype asset:** excluded by default until an independent provenance/license/quality review and explicit Owner approval. “Already in the workspace” is not proof of permission or suitability.

**Recommendation:** select a newly created or properly licensed asset only after provenance review; do not reuse an old/unknown model by default. Keep the chosen asset independent from telemetry and map via a versioned visual mapping. The asset record should include asset ID/version, creator/source, license and attribution, acquisition date, modifications, coordinate orientation, file integrity reference and approval record. No licensing conclusion is made here.

## 4. Module-to-visual-anchor mapping

### 4.1 Rules

- Each of the seven Phase 1 module IDs has exactly one stable conceptual anchor in the initial dashboard catalog. This is a UI identity mapping, not a one-to-one anatomical mapping.
- Anchor names must say `conceptual`, `module`, `gate`, `hub`, `input`, or `event rail`, as appropriate; they must not present a software module as a literal anatomical region.
- Where a plausible anatomical location would imply unsupported neuroscience, place the anchor just outside the mesh or use a non-anatomical overlay.
- A `CONCEPTUAL MAP` line from anchor to model is static. A `CONTRACT` edge between modules describes an approved software relationship. An `EVENT` trace is distinct and requires actual telemetry.
- Future or missing modules are not silently omitted or represented as working. Show `NOT_IMPLEMENTED` only from an approved authoritative manifest; absent/invalid capability data is `UNKNOWN` or `UNAVAILABLE`, not an inferred status.
- The UI itself is not a Core module or region. Show it as an external interface boundary outside the brain graphic.

### 4.2 Proposed anchor catalog

| Core ID | Owner-readable label | Visual anchor and placement | What it can explain | Explicit non-claim |
|---|---|---|---|---|
| `perception` | Perception / અનુભવ સ્વીકાર | `Sensory Input` pin outside the posterior-lateral outline, connected to the software module by a `CONCEPTUAL MAP` line | Only input types and processing events actually reported by Core; text is not image/audio capability. | Not the visual cortex, a sensory organ, or evidence that unsupported modalities work. |
| `attention` | Attention / મહત્વનું ધ્યાન | Floating `Focus` ring above the mesh, not attached to a named lobe | An actual, evidenced importance/routing assessment; current routing remains UNKNOWN unless Core evidence says otherwise. | Not a biological attention nucleus or real-time focus when no event exists. |
| `innate_core` | Innate Core / મૂળભૂત નિયમો | Fixed `Baseline` plaque on the outer interface rail, outside brain tissue | A versioned, actual policy/configuration reference if supplied by Core. | Not an innate biological brain region and not a mutable live activity indicator. |
| `safety_governor` | Safety Governor / સુરક્ષા નિયંત્રણ | External `Safety Gate` frame at the boundary of the software diagram | A real, correlated safety decision if Core publishes one; display `UNKNOWN` without evidence. | Not a brain anatomical region, an approval control, or a permission that UI can create. |
| `memory_foundation` | Memory Foundation / યાદશક્તિનો આધાર | `Memory` inset panel beside the mesh with a dashed conceptual connector; no anatomical pin to hippocampus or cortex | Only approved read-only, sanitized data if available. Phase 1 persistence is DISABLED; otherwise show `DISABLED`/empty as specified. | Not a claim that data is stored, learned, durable, or located in a biological memory structure. |
| `coordinator` | Brain Coordinator / કાર્ય સંકલન | Central-looking `Coordination Hub` overlay on a transparent layer, not a physical brain structure | Actual cycle/module event links and correlation IDs, when supported by trusted telemetry. | Not a biological central controller and no inferred downstream progress. |
| `event_telemetry` | Event & Telemetry / ઘટના નોંધ | External `Event Rail` around the scene with sequence/freshness indicators | Stream, event, gap and freshness evidence from an approved read-only telemetry contract. | A transport heartbeat is not neural activity; a timeline is not complete history unless proven. |

This catalog supplies all seven Owner-specified Core module IDs. The 3D UI Foundation is rendered as an external shell/legend, not counted among the seven. The table does not add a Core module, sensor type, action pathway or Phase 2–7 implementation.

### 4.3 Mapping record (future data shape)

For versioning and stable interaction, the future UI catalog should conceptually record:

```text
mapping_version
model_asset_id
module_id
anchor_id
anchor_kind: CONCEPTUAL | EXTERNAL
label_gu / label_en
description_gu / description_en
position_reference
connection_ids[]
biological_equivalence: false
```

`position_reference` must be relative to a versioned model root/anchor and validated against its orientation; it must not be an untracked hard-coded point on an unrelated asset. The record is static UI presentation metadata, not telemetry, capability proof, anatomical assertion, or Memory data. No file or code for this shape is created by this proposal.

## 5. Connections and event visualization

### 5.1 Three independent line/marker types

1. **Conceptual map line:** anchor-to-model orientation only; static, dashed and labeled.
2. **Contract edge:** module-to-module relationship from an approved architecture contract; static, thin, labeled `CONTRACT`. An architecture diagram cannot prove the connection is currently executing.
3. **Actual event trace:** transient or selected event path only when an authenticated/validated Core event and current status support it. It must show source module, destination if explicitly supplied, event ID, sequence, correlation ID where applicable, timestamp and freshness. A UI-derived route is not an event path.

Do not animate every connection, use random particle flows, or make the whole brain glow when a single module event arrives. Highlight only the supported module/cycle and only for the UI's approved freshness window; expire to STALE after 60 seconds without valid evidence, on sequence gap/disconnect, or immediately on suspended-tab resume. A sequence gap or identity conflict clears the live trace and surfaces the correct warning. No event means no event trace; it does not mean IDLE.

### 5.2 State and evidence panel

Selecting a module opens a synchronized panel with:

- Gujarati-first label and simple responsibility statement, with English technical term where helpful.
- Module ID and implementation status from the approved capability source.
- Operational status, freshness and completeness as separate fields.
- Latest validated event/evidence references only, including event ID, time, module, correlation and sequence when supplied.
- A plain-language explanation of why the state is shown and what is missing.
- Static-preview, stale, unavailable, incomplete or unverified banners where applicable.

Use the contract's distinct status vocabulary: `NOT_IMPLEMENTED`, `UNKNOWN`, `IDLE`, `ACTIVE`, `COMPLETED`, `FAILED`, `STALE`, `UNAVAILABLE`, and `INCOMPLETE`. Do not collapse `UNKNOWN` into `IDLE`, `INCOMPLETE` into `ACTIVE`, or `EXPIRED` into `COMPLETED`. The exact status interpretation remains governed by an Owner-approved Shared Core–UI Contract; Contract v3 is currently only DRAFT.

Color can supplement but never replace text, icon/shape and accessible labels. Proposed semantic colors are intentionally not fixed here: color/contrast tokens require accessibility testing and Owner approval. The disabled Memory state must not be styled to resemble an empty but functioning database.

## 6. Dashboard relationship to the 3D scene

The model is an overview and navigation surface, not the only source of information:

- **Brain Overview:** central scene, static/live banner, module status table and system health.
- **Brain Region Explorer:** module anchor, purpose, implementation/operational state, last validated event and evidence reference.
- **Experience Center:** display only actual supported input metadata; unsupported image/audio/etc. remains unavailable/not implemented. Do not render private raw content by default.
- **Memory Explorer:** Phase 1 persistence `DISABLED`; no fabricated entries. Future read-only provenance/confidence views require a separate approved Memory projection.
- **Learning & Reasoning:** stages can be represented as a separate labeled process view; unsupported stages are `NOT_IMPLEMENTED` only if manifest says so, otherwise `UNKNOWN`. Do not light up a brain region to imply a stage.
- **Evidence & Error Center:** link evidence to event/correlation/module and distinguish verified, unverified, incomplete and error states. UI must not elevate a claim's trust.
- **Activity Timeline:** actual validated events only; show gaps and bounded history. Never synthesize missing history.

These are information architecture connections to the supplied Dashboard Specification, not permission to implement all sections or to expand Phase 1.

## 7. Interaction, accessibility and failure states

### Interaction proposal

- Pointer orbit and bounded zoom; provide visible reset-to-default and orientation cue.
- Select each conceptual module anchor; selection has an equivalent keyboard/tabular path.
- Selecting an anchor updates the detail panel and highlights the corresponding row; it does not issue a telemetry query for private data or a Core command.
- Provide a 2D diagram/status table when WebGL is unavailable, disabled, reduced-motion is requested, or the user prefers it.
- All tooltip/detail content is readable at desktop and narrower responsive widths; no critical label appears only on hover.

### Accessibility proposal

- Gujarati-first plain-language labels; English technical terms may appear in a paired advanced view.
- Keyboard-operable orbit alternatives (orientation presets and reset), focus indicators, meaningful reading order and screen-reader labels for modules/status.
- Forced-colors/high-contrast support, non-color status markers, reduced-motion setting, and an option to stop all nonessential animation.
- User can inspect all 3D content in a structured 2D status/connection list.
- Keep status/evidence text stable under zoom; avoid low-contrast holographic glow as the sole boundary.

Exact accessibility standard, text size, contrast targets, browser/device support and localization review process remain Owner decisions before acceptance testing.

### Failure behavior

| Condition | Display rule |
|---|---|
| Static preview / no telemetry source | Keep unmistakable static/no-live banner; show no activity marker. Do not label modules IDLE merely because no source is connected. |
| No event history | Say history/evidence unavailable; do not invent a timeline. |
| Invalid/missing manifest or schema | `UNKNOWN` or `UNAVAILABLE` according to source availability; no active visualization. |
| Incomplete snapshot | `INCOMPLETE`; do not fill missing module/cycle records from the visual catalog. |
| Freshness expires, tab resumes suspended, or sequence gap occurs | Mark live evidence `STALE`, freeze/clear live trace and explain recovery is required. |
| Memory persistence disabled | Explicit `DISABLED`; no synthetic empty entries or saving effect. |
| Model/WebGL asset fails | Preserve the data table, accessible labels and evidence panel; report rendering unavailable without changing Core state. |
| Event has no valid evidence reference or source | Do not render as verified activity; show unknown/unverified status and reason. |

## 8. Proposed component boundaries and data flow

The architecture can be implemented within the existing proposed UI responsibilities without merging UI and Core:

```text
Versioned brain model asset + provenance
             ↓ (static render input)
Anatomy renderer ← versioned conceptual anchor catalog
       ↑                    ↑
       │                    └── approved static contract graph
       │
approved read-only telemetry projection
       ↓
schema/identity/freshness/evidence validation
       ↓
event-linked overlay + module/evidence/timeline panels
```

The renderer receives static asset/catalog data and validated presentation state. It has no Core, Memory, database, Safety decision, Body command or writable telemetry dependency. A model click changes UI selection only. An architecture edge is not a message. The event validator—not the renderer—decides whether an event may be presented. Renderer failure cannot affect the Core.

This proposal does not select or add a new implementation file, dependency, transport, 3D library, bridge, server or storage mechanism. The UI Foundation Specification's phase boundary remains: conceptual static shell in its approved workstream; advanced anatomical model/full integration in the later workstream, each requiring its own authorization.

## 9. Design alternatives and recommendation

| Option | Benefits | Risks | Recommendation |
|---|---|---|---|
| **A. Map software modules directly onto named anatomical regions** | Visually intuitive at first glance. | Implies unsupported localization/biological equivalence; risks scientific misinformation and makes future module changes misleading. | Reject. |
| **B. Use realistic anatomy as a neutral background with explicit conceptual overlays** | Meets the Owner's visual goal while separating anatomy, software identity and live evidence; supports module changes without remapping biological claims. | Needs clear labels/legend and careful visual hierarchy. | **Recommend.** |
| **C. Use only a conceptual node graph without anatomical mesh** | Lowest asset and scientific-risk burden; easy to keep truthful. | Does not satisfy the requested realistic 3D brain model experience. | Keep as accessible fallback and static preview option, not the preferred final scene. |

## 10. Human decisions required before approval or development

**HUMAN DECISION REQUIRED — DESIGN NOT APPROVED:**

1. Approve the neutral-anatomy + conceptual-overlay approach (Option B), or choose a different visual direction.
2. Approve the seven conceptual anchor names/placements in §4.2 and the explicit non-equivalence rule; request changes to any placement that could be misunderstood.
3. Decide whether anatomical labels are shown, and which labels/atlas reference are appropriate. No atlas, medical accuracy level or anatomical educational claim is currently selected.
4. Choose asset route: new/commissioned, licensed third-party, or reviewed old asset; approve creator/source, license, attribution and asset provenance.
5. Approve detail, model scale, orientation convention, supported screen/device/browser, performance budget, and any model/texture limits after target hardware is known.
6. Approve colors, motion policy, accessibility standards, Gujarati terminology and translation review.
7. Approve how future modules appear in the catalog and the authoritative capability-manifest source/version.
8. Approve evidence fields, privacy/redaction, history retention and what may appear in Experience/Memory panes.
9. Approve the Shared Core–UI telemetry contract, producer trust boundary, terminal proof and status mapping before live markers or live mode.
10. Decide the implementation phase and separate approvals for model creation/acquisition, UI code, package installation, testing, server/browser execution and live integration.

Until these are resolved, Developer Agent must not choose an asset, region map, coordinate transform, license, status interpretation, performance target, or live-data behavior on the Owner's behalf.

## 11. Proposed acceptance criteria

This design proposal is ready for Owner review only if each criterion is explicitly accepted or revised:

1. Anatomy and software concepts are visually and textually distinct; no statement claims biological equivalence.
2. All seven Core module IDs have unique, stable, selectable conceptual anchors; the UI is external to the module set.
3. Every anchor has a Gujarati-first description, a non-color identity and an accessible 2D equivalent.
4. Static `CONCEPTUAL MAP` and `CONTRACT` edges cannot be mistaken for live event flow.
5. Actual event visualization requires approved valid evidence, identity, status and freshness; static/no-event mode has no activity effect.
6. `NOT_IMPLEMENTED`, `UNKNOWN`, `IDLE`, `ACTIVE`, `COMPLETED`, `FAILED`, `STALE`, `UNAVAILABLE` and `INCOMPLETE` remain distinguishable, subject to the approved contract.
7. Phase 1 Memory remains DISABLED; no persistence or fabricated entries are implied.
8. Model provenance/license/transform are reviewable and no old/unknown asset is reused without approval.
9. WebGL/model failure leaves truthful status, evidence, navigation and 2D access usable.
10. The design grants no Core command, Memory write, Safety bypass, Body control, installation, test, server or live integration permission.

These are proposed criteria. No independent review, test, asset audit or runtime verification has been performed.

## 12. Final status

**3D model and region-mapping design: DRAFT — OWNER APPROVAL REQUIRED.**  
No model was selected or accessed. No old asset was reused. No code, UI file, database, test, build, server, browser, dependency, network, or live integration was changed or run. Project Lock v4 and all existing documents remain untouched.

### Related documents

- [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md)
- [Phase 1 3D UI Foundation Implementation Specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md)
- [Final 3D Brain UI Architecture](FINAL_3D_BRAIN_UI_ARCHITECTURE.md)
- [Existing 3D Brain UI Design](../ui/3D_BRAIN_UI_DESIGN.md)
- [Shared Core–UI Telemetry Contract v3 proposal](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md)
- [Contract v3 internal review](CONTRACT_V3_INTERNAL_CONSISTENCY_REVIEW.md)
