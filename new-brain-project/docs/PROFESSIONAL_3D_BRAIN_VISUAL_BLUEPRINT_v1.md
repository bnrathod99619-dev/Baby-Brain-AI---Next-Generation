# Baby Brain AI — Professional 3D Brain Dashboard
## Complete Visual Blueprint v1

**STATUS: DRAFT — OWNER APPROVAL REQUIRED**  
**Project:** Baby Brain AI — Next Generation  
**Date:** 2026-12-04  
**Authority:** `PROJECT_LOCK_Gujarati_Master_v4.md` is the highest authority.  
**Scope:** Visual architecture and documentation only. This document authorizes no development, source/UI change, asset creation or download, dependency, database operation, test, build, server, browser, live telemetry, or Phase 2 work.

All designs below are proposals. Existing drafts and Owner-provided requirements remain subject to the Project Lock and Human Owner approval.

## 1. Purpose and evidence labels

The dashboard should let the Owner understand the Brain's modules, evidence and limitations without reading source code. It uses a realistic 3D brain as a **neutral anatomical reference**, with software modules shown as clearly marked conceptual anchors outside or over the model. A visual location is not a scientific claim that a software function is implemented in that biological region.

The interface must distinguish:

1. **ANATOMY** — static geometry and, if approved, carefully sourced anatomical labels.
2. **CONCEPTUAL MAP** — the dashboard's stable visual locations for software modules.
3. **CONTRACT** — an approved, static software relationship; not proof of current operation.
4. **EVENT EVIDENCE** — only actual, validated Core telemetry, traceable to event/cycle identity and freshness.
5. **STATIC PREVIEW / NO CORE TELEMETRY** — explicit non-live modes. Neither mode is `IDLE`.

No decorative motion, particle flow, unexplained glow, or model animation may imply that a module is alive, learning, thinking, or processing.

## 2. Authority, evidence and unresolved conflicts

### 2.1 Reviewed authority and design sources

- [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md): the 3D UI is a long-term 360-degree browser visualization; it must show real Brain state, never fake activity, and remain separate from Core. Its brain-inspired language is not permission to copy anatomy or claim implementation.
- [3D Brain Model and Region Mapping Proposal v1](3D_BRAIN_MODEL_AND_REGION_MAPPING_PROPOSAL_v1.md): recommends neutral anatomy plus conceptual overlays, prohibits unsupported biological equivalence, and leaves asset, mapping, performance, color and accessibility decisions open.
- [Phase 1 UI Foundation Specification](PHASE_1_3D_UI_FOUNDATION_IMPLEMENTATION_SPEC.md): Phase 1 is a conceptual static shell and read-only interface; advanced anatomical model/full integration is allocated to Phase 6. It forbids Core mutation, fake runtime events, browser persistence and unapproved tools.
- [Final 3D Brain UI Architecture](FINAL_3D_BRAIN_UI_ARCHITECTURE.md): a new, provenance-recorded model is proposed; old/unknown GLB reuse is disallowed absent review. Its appearance and technology choices remain draft proposals.
- [Telemetry Contract v3 proposal](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v3.md): draft-only; proposes event/cycle identity, terminal proof, freshness and S/C/H recovery. It is not approved or implemented and cannot enable live UI behavior.
- [Brain Architect instructions](../../.claude/agents/brain-architect.agent.md) and [Brain Developer instructions](../../.claude/agents/brain-developer.agent.md): require functional inspiration without biological-equivalence claims, real traceable events, no false activity and Core/UI separation. A separate UI-specific agent instruction file was not found.

### 2.2 Evidence classification

| Classification | Facts relevant to this blueprint |
|---|---|
| **EXISTING AND VERIFIED — documentary** | Project Lock v4 states the 360-degree UI goal, real-telemetry-only activity, and Core/UI separation. The Phase 1 UI document defines a disconnected static preview and a later Phase 6 full integration/model workstream. These facts verify the documents' requirements, not runtime behavior. |
| **DOCUMENTED BUT NOT IMPLEMENTED** | The neutral anatomical model, seven visual anchors, multi-view dashboard, evidence-linked region activity, and Contract v3 visualization rules are proposals. |
| **NOT VERIFIED** | Any asset's anatomical accuracy/license, any selected anatomy-to-anchor placement, the dashboard's browser/accessibility/performance behavior, and live telemetry interoperability. |
| **HUMAN DECISION REQUIRED** | Final appearance, model source/license, anatomical label reference, exact layout dimensions, rendering stack, colors, performance/device/browser targets, telemetry approval, and acceptance thresholds. |

### 2.3 Phase boundary and document differences

The Owner's dashboard specification is `DRAFT / OWNER APPROVAL REQUIRED`; it does not grant implementation authority. This visual blueprint may be designed now, but it does not move the model or live integration into Phase 1. The Phase 1 UI specification assigns the advanced anatomical model/full Core integration to Phase 6 and marks the UI developer start `NOT READY`.

The [Final 3D UI Architecture](FINAL_3D_BRAIN_UI_ARCHITECTURE.md) contains draft stack/style suggestions that differ from the Phase 1 UI specification's native TypeScript + Three.js recommendation (including a React Three Fiber suggestion). This visual document selects **no** framework, renderer, package, asset format, color palette or server. Resolve those differences through a separate Owner-approved technical decision before development.

The older [3D Brain UI Design](../ui/3D_BRAIN_UI_DESIGN.md) lists names such as “sensory cortex” among conceptual visual regions, while the preceding [3D Brain Model and Region Mapping Proposal v1](3D_BRAIN_MODEL_AND_REGION_MAPPING_PROPOSAL_v1.md) places the Perception anchor outside the posterior-lateral outline. This blueprint keeps the anchor external and non-anatomical; any preference for anatomy-adjacent placement or older labels requires explicit Owner review rather than silently treating either draft as approved.

Contract v3 has unresolved trust, duplicate-event, completeness, stream lifecycle and status-policy decisions. Until the Owner approves a shared contract and the producer can supply its evidence, every live state in this blueprint is a future condition only; the rendered dashboard remains static/disconnected.

## 3. Overall visual composition

### 3.1 Desktop-first layout

The proposed desktop composition has five persistent zones:

```text
┌─────────────────────────────────────────────────────────────────────┐
│ A. TOP BAR: project / source mode / overall health / freshness       │
├──────────────┬─────────────────────────────┬────────────────────────┤
│ B. LEFT NAV  │ C. CENTRAL 3D BRAIN         │ D. RIGHT DETAIL PANEL  │
│ Gujarati-first│ selected view + legend     │ selected module/evidence│
│              │ static/live distinction     │ simple + advanced view │
├──────────────┴─────────────────────────────┴────────────────────────┤
│ E. BOTTOM ACTIVITY TIMELINE: validated events, sequence and gaps     │
└─────────────────────────────────────────────────────────────────────┘
```

This is a zone specification, not a pixel-perfect screen. Exact widths, breakpoints, minimum viewport and panel collapse behavior require Owner approval after target device/accessibility decisions.

### 3.2 Zone requirements

| Req ID | Zone and visual behavior | Data source / evidence | Failure behavior | Accessibility equivalent | Acceptance criterion | Owner approval dependency |
|---|---|---|---|---|---|---|
| `LAY-01` | Top bar shows product identity, selected mode, source/connection state, contract version if known, last valid UI receipt time and overall warning. Never use a generic green “healthy” badge without defined evidence. | Static app metadata; in live mode, approved reader health and validated stream/snapshot metadata. | Unknown version/source → UNKNOWN; no connection → NO CORE TELEMETRY/UNAVAILABLE; stale evidence → STALE. | Persistent text label and status announcement; does not rely on color. | Owner can tell static, disconnected, live, stale and incomplete apart at a glance. | Final wording, health aggregation and approved contract. |
| `LAY-02` | Left nav contains Gujarati-first links to Overview, Regions, Experiences, Memory, Learning & Reasoning, Evidence & Verification, Activity History, System Health and Architecture. | Static navigation catalog; section content only from approved sources. | Unavailable/disabled sections are clearly marked; do not imply data exists. | Keyboard navigation, clear focus, logical order and Gujarati/English accessible names. | Each link opens its labeled view without issuing a Core command. | Gujarati terminology and exact navigation set. |
| `LAY-03` | Central area displays selected brain view, orientation cue, view selector, reset and persistent legend for anatomy/conceptual/contract/event marks. | Versioned approved model/mapping; telemetry overlay only after validation. | Model failure falls back to 2D; invalid telemetry clears live marks without hiding status. | Same selection and information through 2D graph/table; keyboard view controls. | Model is never the sole way to inspect module state/evidence. | Model asset, orientation, rendering stack and view controls. |
| `LAY-04` | Right panel displays selected module/cycle, Gujarati explanation, implementation and operational states separately, reason, freshness and evidence references. | Approved manifest, snapshot and validated event/cycle evidence; static catalog only for conceptual identity. | Missing or invalid fields remain UNKNOWN/INCOMPLETE/UNAVAILABLE; no inferred defaults. | Semantic headings, screen-reader labels, expandable technical details usable by keyboard. | Status can be understood without inspecting source code and provenance is traceable. | Status mapping and permissible data/privacy fields. |
| `LAY-05` | Bottom timeline lists actual ordered events with event/module/correlation IDs where applicable, timestamp, status and visible gaps. | Validated events and approved retained history only. | No history → explicit empty/unavailable explanation; gap → visible gap and stale state; never synthesize entries. | Equivalent ordered accessible list/table, with text descriptions of gaps. | Each row can be traced to evidence; no fabricated timeline events. | Retention, privacy, history completeness and timeline density. |
| `LAY-06` | Desktop layout may reflow at narrower widths; critical source/status banner remains visible and panels never cover the selected item without a way to restore it. | Local view state only. | Rendering/layout failure preserves the status table and static/no-telemetry banner. | Responsive reading order and zoom support; 2D fallback. | All required content remains operable at Owner-approved supported sizes. | Breakpoints and supported devices. |

### 3.3 Gujarati-first navigation labels

Proposed labels pair simple Gujarati with an optional English technical term:

| Navigation | Proposed Gujarati-first label |
|---|---|
| Brain Overview | મગજનો સારાંશ |
| Brain Regions | મગજના વિભાગો |
| Experience Center | અનુભવ કેન્દ્ર |
| Memory Explorer | યાદશક્તિ |
| Learning & Reasoning | શીખવું અને તર્ક |
| Evidence & Verification | પુરાવો અને ચકાસણી |
| Activity History | પ્રવૃત્તિનો ઇતિહાસ |
| System Health | સિસ્ટમની સ્થિતિ |
| Architecture Information | રચનાની માહિતી |

These are draft translations; Owner/language review is required. Do not claim that a view is operational merely because it appears in navigation.

## 4. Brain views and anatomy

### 4.1 View selector

Each view changes only camera orientation/visibility. It does not change module state, select a new telemetry stream, or create activity. Subject-left/right labels follow the model's verified orientation metadata, not the viewer's apparent left/right. The default recommendation is Three-quarter View because it shows depth and both hemispheres; this default is not approved.

### 4.2 Seven required views

| Req ID | View and what the Owner should see | Data source / evidence | Failure behavior | Accessibility equivalent | Acceptance criterion | Owner approval dependency |
|---|---|---|---|---|---|---|
| `VIEW-01` | **Front (anterior):** view the front surfaces of both hemispheres and any clearly represented frontal-lobe label. Show the midline/orientation cue. Cerebellum/brainstem are labeled only if actually visible in the selected asset. No “planning” or “decision” activity is inferred from this view. | Approved static anatomy asset and its orientation/provenance record; module anchors remain separate overlays. | If orientation/asset is uncertain, omit anatomical labels and show `ANATOMY LABELS UNVERIFIED`; no remapped module anchor. | Text description: “front view; subject-left/right as marked”; list of visible labels. | Owner can distinguish anatomy labels from software anchors. | Asset orientation and anatomical label review. |
| `VIEW-02` | **Left side (left lateral):** display the verified subject-left outer surface; optionally label visible frontal, parietal, temporal and occipital lobes with approximate surface boundaries. Cerebellum/brainstem may appear posterior/inferior if asset supports them. | Same approved asset/label map; no software behavior is sourced from anatomy. | If subject orientation is not verified, do not call it left; use “side A / orientation unknown.” | Orientation text and equivalent list; no reliance on a spatial gesture alone. | Correct side label follows model transform. | Orientation convention and anatomy reference. |
| `VIEW-03` | **Right side (right lateral):** same requirements as Left Side, explicitly showing subject-right and its visible outer anatomy. It is not a mirror-generated inference if the asset is asymmetric. | Approved model geometry and verified orientation. | Do not mirror missing/unknown geometry to claim anatomical detail. | Orientation text and equivalent list. | Side identity and labels are unambiguous. | Asset quality and orientation review. |
| `VIEW-04` | **Top (superior):** show both hemispheres, the midline and visible surface contours; lobe labels only where the approved label reference supports them. | Approved asset and label reference. | Uncertain divisions remain unlabeled; do not draw sharp scientific boundaries unsupported by the source. | Structured list of visible structures and view orientation. | No invented fissure/lobe boundary or software localization. | Anatomy label source and view review. |
| `VIEW-05` | **Rear (posterior):** show posterior surfaces and cerebellum/brainstem only if actually represented. Occipital label is anatomical only; do not imply image-processing capability. | Approved model/labels. | Missing structures are not synthesized; unsupported labels omitted with an explanation. | Text equivalent for posterior view and visible structure list. | Rear view does not imply a perception module is biologically located there. | Asset and anatomy review. |
| `VIEW-06` | **Three-quarter:** show both hemispheres and depth from an approved anterior-oblique camera. This is the proposed default overview; show orientation cube and all seven conceptual anchors without obscuring anatomy. | Asset, mapping catalog, static contract graph; actual events only from validated live evidence. | If model is unavailable, show 2D mapping and status; do not replace it with a fake rendered brain. | “Three-quarter view” label; orientation presets and 2D equivalent. | User can identify anchors, rotate and return to the approved default. | Default camera, model and anchor overlap review. |
| `VIEW-07` | **Optional internal cutaway:** omit in initial blueprint implementation. Consider only if an Owner-approved anatomical reference justifies the cutaway and a qualified review verifies the asset/labels. It must not be used to assign software modules to internal structures. | Separately approved source, license, reference and view specification; no inference from the outer mesh. | Default hidden. If scientific source or provenance is unavailable, do not render. | Text/table equivalent; accessible control must state that this is an optional anatomical view. | No internal structure or function appears without source and explicit approval. | Separate Human Owner approval and anatomical-source review required. |

### 4.3 Visible anatomy and label policy

| Req ID / structure | Visual behavior | Data source / evidence | Failure behavior | Accessibility equivalent | Acceptance criterion | Owner approval dependency |
|---|---|---|---|---|---|---|
| `ANAT-01` Left Hemisphere | Show the asset's left half if present; label subject-left only after orientation verification. | Approved model geometry, transform and provenance. | Unknown orientation → omit left/right label; do not assume camera-left equals subject-left. | Textual “subject-left hemisphere” label and structure list. | Left/right designation matches the asset transform. | Asset orientation and label approval. |
| `ANAT-02` Right Hemisphere | Show the asset's right half if present; label subject-right only after orientation verification. | Approved model geometry, transform and provenance. | Do not mirror missing/asymmetric geometry to fabricate the side. | Textual “subject-right hemisphere” label and structure list. | Right/left designation and geometry are verified. | Asset orientation and label approval. |
| `ANAT-03` Frontal Lobe | May show an approximate outer-surface label only if source supports it. | Approved asset plus reviewed anatomy-label reference; no telemetry. | Unsupported boundary → omit label rather than draw an exact invented border. | Label in a text/list view; no color-only region. | Clearly identified as anatomy, not coordinator, reasoning or planning. | Anatomy reference and terminology approval. |
| `ANAT-04` Parietal Lobe | May show an approximate outer-surface label only if source supports it. | Approved asset and reviewed label map; no telemetry. | Unsupported boundary → omit or mark approximate. | Label in the same accessible structure list. | Clearly identified as anatomy, not attention or sensory integration. | Anatomy reference and terminology approval. |
| `ANAT-05` Temporal Lobe | May show an approximate outer-surface label only if source supports it. | Approved asset and reviewed label map; no telemetry. | No unsupported boundary or hidden functional overlay. | Label in text/list view with equivalent description. | Clearly identified as anatomy, not Memory or language module. | Anatomy reference and terminology approval. |
| `ANAT-06` Occipital Lobe | May show an approximate outer-surface label only if source supports it. | Approved asset and reviewed label map; no telemetry. | No inferred visual-processing behavior from its presence. | Label in text/list view with equivalent description. | Clearly identified as anatomy, not Perception or image-input capability. | Anatomy reference and terminology approval. |
| `ANAT-07` Cerebellum | Show only if distinguishable in the approved asset and the selected view reveals it. | Approved model asset and anatomy reference; no module telemetry. | If absent/unclear, do not synthesize or label it. | Text/list entry states visible/not visible in the selected view. | No software-module or motor-function claim. | Asset and anatomy review. |
| `ANAT-08` Brainstem | Show only if distinguishable in the approved asset and the selected view reveals it. | Approved model asset and anatomy reference; no module telemetry. | If absent/unclear, omit; no heartbeat metaphor. | Text/list entry states visible/not visible in the selected view. | No telemetry, Safety, heartbeat or module assignment. | Asset and anatomy review. |

The anatomy labels above are a proposed list, not proof that a model contains anatomically accurate structures. No internal cutaway, atlas, microanatomy, functional localization or medical educational claim is authorized by this document.

## 5. Seven Core module anchors

### 5.1 Shared anchor rules

Use exactly these Phase 1 Core IDs: `perception`, `attention`, `innate_core`, `safety_governor`, `memory_foundation`, `coordinator`, `event_telemetry`. The UI is an external shell, not an eighth Core module. Each anchor is a dashboard navigation affordance, not anatomy.

Clicking/selecting an anchor changes only the UI's selected module and right panel. It cannot issue Core commands, start a cycle, write Memory, approve an action, or expose unapproved private input. Implementation status is taken from a future approved authoritative manifest; static catalog presence does not mean implemented. Operational status requires valid evidence. Failure to resolve an anchor leaves the status UNKNOWN rather than substituting another module.

### 5.2 Anchor specifications

| Req ID / Core ID | Visual anchor, position rationale, Gujarati / English label | Click and information panel | Status and evidence presentation | Failure behavior | Accessibility equivalent | Acceptance / approval dependency |
|---|---|---|---|---|---|---|
| `MOD-01` `perception` | External `Sensory Input` pin just outside the posterior-lateral outline, preserving the previous proposal's placement without attaching it to anatomy. Label: **અનુભવ સ્વીકાર / Perception**. | Select opens purpose, currently supported input type only, source/provenance-safe reference and latest valid module event. | Status comes from approved manifest/current event; event must identify module and time, and correlation/sequence when required. Never imply image/audio unless implemented and evidenced. | Missing modality/source → UNKNOWN or NOT_IMPLEMENTED only from manifest; invalid event → no marker. | Focusable list row and spoken label “Perception module, conceptual input anchor”; same panel content. | No biological localization, no unsupported input capability; Owner approves anchor wording/position and data fields. |
| `MOD-02` `attention` | Floating focus ring above the upper side of the model, not attached to a lobe/nucleus. Label: **મહત્વનું ધ્યાન / Attention**. | Select explains attention's documented role and shows only a real event/routing result if available. | Status evidence must be module/cycle-specific. Attention routing is currently UNKNOWN; a static focus ring must not suggest actual selected focus. | No routing evidence → UNKNOWN; no event does not become IDLE. | Accessible list item, no-color icon/label; keyboard selection independent of ring. | Owner approves ring metaphor and exact evidence semantics; live claim requires approved contract/producer. |
| `MOD-03` `innate_core` | Static `Baseline` plaque on the outer interface rail, outside brain tissue; represents a stable software responsibility. Label: **મૂળભૂત નિયમો / Innate Core**. | Select shows permitted high-level responsibility, approved version/reference if provided, and evidence links. No editable policy control. | Version/read event only if actual Core telemetry supplies it. Do not animate or imply policy mutation. | Missing source/version → UNKNOWN; read-only view cannot claim policy integrity by appearance. | Text/keyboard item with immutable/read-only explanation. | Owner approves information disclosure and visual metaphor; policy remains outside UI control. |
| `MOD-04` `safety_governor` | External `Safety Gate` frame on the boundary of the software diagram, not brain tissue. Label: **સુરક્ષા નિયંત્રણ / Safety Governor**. | Select shows a real correlated safety decision, reason code and event reference if approved for display. No Approve/Allow/Execute button. | `ALLOW`/`DENY`/`DEFER` is shown only when a valid Core event proves that decision; it does not authorize an action in UI. | Missing decision evidence → UNKNOWN; invalid/unsafe source → no decision displayed as verified. | Keyboard-accessible text panel, clear non-color labels and plain Gujarati explanation. | Owner approves which safety fields may be displayed; no bypass/action path. |
| `MOD-05` `memory_foundation` | `Memory` inset panel beside the scene with a dashed conceptual connector, not attached to hippocampus/cortex. Label: **યાદશક્તિનો આધાર / Memory Foundation**. | Select explains persistence status and, only if separately approved, opens a read-only sanitized projection. | Phase 1 persistence is DISABLED. No real entry/list/commit marker may appear without an approved read source and evidence. | Disabled → explicit DISABLED; missing read source → UNAVAILABLE; do not show fake empty/committed memories. | Status table and plain-language “હાલ યાદશક્તિ સંગ્રહ બંધ છે” style message, subject to language review. | Memory projection, privacy/redaction and persistence decisions require separate approval. |
| `MOD-06` `coordinator` | Central-looking transparent `Coordination Hub` overlay, visually centered for navigation only; not a physical brain structure. Label: **કાર્ય સંકલન / Coordinator**. | Select lists only actual module/cycle relationships and per-cycle evidence. Concurrent correlations remain separately selectable. | ACTIVE/terminal status must be tied to the correct correlation and event; a module summary cannot collapse concurrent cycles or infer downstream progress. | Missing correlation/sequence or ambiguous state → UNKNOWN/INCOMPLETE/STALE as appropriate; no inferred stage. | Accessible cycle list grouped by correlation with status text; not just a hub icon. | Owner approval of cycle display and contract semantics; v3 still DRAFT. |
| `MOD-07` `event_telemetry` | External `Event Rail` around the scene with static stream/cursor/freshness labels; not a neural pathway. Label: **ઘટના નોંધ / Event & Telemetry**. | Select explains source mode, stream/epoch/cursor, freshness, gaps and evidence retention only when actually supplied. | Events are immutable event references; sequence order, source and freshness are visible. Transport heartbeat is not Brain activity. | Gap/duplicate/invalid checkpoint → STALE and recovery warning; no ledger/source → UNKNOWN or UNAVAILABLE. | Ordered event list and plain Gujarati status; complete keyboard route to all evidence. | Contract v3 decisions, producer trust and history policy must be approved before live display. |

## 6. Visual state system

### 6.1 Shared rendering rules

- Operational status, implementation status, source availability, completeness and freshness are separate properties. Do not compress them into one unexplained color.
- Every state has a Gujarati short label, the English technical token, a shape/icon, and a short “શા માટે?” explanation. Exact colors are **not selected**.
- Module-level status is not inferred from absence of events. `COMPLETED` and `FAILED` require terminal evidence tied to the exact module/correlation/event; one cycle cannot determine another cycle's status.
- `INCOMPLETE` is a dashboard completeness label, not a substitute Core operational state. `STATIC PREVIEW` and `NO CORE TELEMETRY` are UI/source modes, not module states.
- The UI uses a separate freshness clock. After 60 seconds without valid evidence, or immediately after a suspended tab resumes, previously ACTIVE presentation becomes STALE. Only new valid evidence can restore ACTIVE. Do not compare Core and UI monotonic clocks.
- Contract v3 is not approved; these are display definitions contingent on a Human-approved contract and actual producer evidence.

### 6.2 State definitions and visual requirements

| Req ID / State | Exact meaning and Owner-facing Gujarati | Data source / evidence requirement | Visual behavior | Failure behavior | Accessibility equivalent | Acceptance criterion / approval dependency |
|---|---|---|---|---|---|---|
| `STATE-01 STATIC PREVIEW` | **STATIC PREVIEW — સ્થિર દેખાવ; વાસ્તવિક Core telemetry નથી.** Deliberately opened static shell/catalog. | Static presentation catalog only; no runtime event evidence. | Persistent striped/text banner; anatomy and conceptual anchors only; no activity markers or event counts. | If mode cannot be established, show UNKNOWN/UNAVAILABLE rather than silently presenting preview as live. | Banner is text and programmatically announced; icons distinguish catalog from live status. | No live claim can appear in static mode; Owner approves preview wording/mode. |
| `STATE-02 NO CORE TELEMETRY` | **NO CORE TELEMETRY — Coreની વાસ્તવિક માહિતી મળી નથી.** No valid telemetry source is available to this view. | Reader/source connection result; absence itself is not a Core event. | Persistent disconnected banner; no module is assigned IDLE; static anchor geometry may remain. | Overall reader is UNAVAILABLE; retain historic values only as explicitly historical. | Plain Gujarati reason and retry/recovery state; not color-only. | No-connection cannot create module activity; source and UI behavior require approved transport. |
| `STATE-03 IDLE` | **IDLE — Coreના માન્ય પુરાવા મુજબ અત્યારે કોઈ કામ ચાલુ નથી.** | Current trusted explicit IDLE snapshot/event for that module/cycle. | Neutral outlined marker with IDLE text; no pulse or active glow. | Missing/expired evidence changes to UNKNOWN or STALE, not IDLE. | Text and distinct static shape. | Absence of events never maps to IDLE; approved contract defines authority. |
| `STATE-04 ACTIVE` | **ACTIVE — હાલમાં વાસ્તવિક પુરાવા સાથે કાર્યરત.** | Valid current Core ACTIVE event/snapshot, trusted source, module/correlation linkage, sequence/identity consistency and fresh UI receipt time. | One restrained event-linked outline on only the evidenced module/cycle, plus evidence/time in panel; no whole-brain animation. | At 60s without valid evidence, on suspension resume, gap or invalidation → STALE; new valid evidence required to restore. | Text/icon and timeline row; reduced-motion mode remains static. | Every active marker opens evidence; approved telemetry and source trust required. |
| `STATE-05 COMPLETED` | **COMPLETED — પુરાવા સાથે આ સંબંધિત કાર્ય પૂરું થયું.** | Valid terminal event with exact module, correlation, event identity, sequence, timestamp and approved producer validation. | Static check-shaped marker on the specific cycle; show event and completion time, not ongoing animation. | Missing/invalid terminal proof → UNKNOWN; conflicting evidence → STALE/UNKNOWN. | “પૂર્ણ” text plus icon and evidence link. | No status string alone can prove completion; Contract/terminal policy approval required. |
| `STATE-06 FAILED` | **FAILED — પુરાવા મુજબ આ સંબંધિત કાર્ય નિષ્ફળ ગયું.** | Valid terminal FAILED event linked to exact module/correlation/event and approved source. | Static, non-color-only failure mark on that cycle with reason/evidence; no alarm animation. | No valid failure evidence → UNKNOWN; source outage → UNAVAILABLE. | Plain Gujarati reason and accessible alert semantics without repeated announcements. | Failure remains separate from other concurrent cycles; source and privacy approval required. |
| `STATE-07 STALE` | **STALE — છેલ્લો માન્ય પુરાવો જૂનો છે અથવા પ્રવાહમાં ખામી છે.** | Previously valid evidence with UI-local freshness expiry, tab-resume invalidation, gap or failed recovery. | Desaturated/frozen marker with timestamp and stale banner; hide any appearance of current live activity. | Keep historical evidence labeled historical; no automatic recovery or fabricated event. | Text states last valid receipt/time where permitted; status announced once per transition. | Stale occurs at approved 60-second UI rule or resume; new valid evidence alone restores ACTIVE. |
| `STATE-08 UNKNOWN` | **UNKNOWN — હાલની સ્થિતિની પુષ્ટિ થઈ શકતી નથી.** | Missing/invalid manifest, identity, status, source trust or enough evidence. | Neutral question-mark marker and explicit reason; not equivalent to no work. | Reject invalid claims; preserve only clearly historical records. | Text and reason; avoid ambiguous gray-only encoding. | UNKNOWN never becomes IDLE/ACTIVE by default; exact reason visible. |
| `STATE-09 NOT_IMPLEMENTED` | **NOT_IMPLEMENTED — આ સુવિધા હજી બનાવવામાં આવી નથી.** | Approved authoritative capability manifest explicitly marks it unimplemented. | Static hollow label; no event animation or active marker. | If manifest unavailable/invalid, display UNKNOWN/UNAVAILABLE, not NOT_IMPLEMENTED. | Full text label and accessible catalog row. | Only trusted manifest can assert it; future module list/manifest approval required. |
| `STATE-10 UNAVAILABLE` | **UNAVAILABLE — સ્થિતિ મેળવવી શક્ય નથી.** | Reader/source disconnected, denied, failed or data retrieval unavailable. | Separate connection/source banner; module values are not substituted. | No fallback to IDLE/ACTIVE; old values marked historical/stale. | Explicit cause if safe to disclose and a clear non-color symbol. | UI remains read-only and operational claims are suppressed; transport policy approval required. |
| `STATE-11 INCOMPLETE` | **INCOMPLETE — જરૂરી માહિતી અધૂરી છે.** | Snapshot/completeness validation reports missing required records or evidence coverage. | Patterned boundary/partial-data label; show which fields/records are absent where safe. | Do not fill missing values from defaults/catalog; do not claim complete snapshot. | Text list of missing information, not pattern alone. | Fresh-but-incomplete remains incomplete; snapshot completeness approval required. |

`NO CORE TELEMETRY` may coincide with overall `UNAVAILABLE`; `STATIC PREVIEW` is intentional non-live mode. These modes must not be confused with module-level operational state.

Illustrative badge mock-ups below define the intended text/shape distinction only. They are not current status values, telemetry, or color decisions; angle-bracket text is a placeholder for evidence that must exist before a live claim:

```text
STATIC PREVIEW       ▧  સ્થિર દેખાવ; વાસ્તવિક Core telemetry નથી
NO CORE TELEMETRY    —  Coreની વાસ્તવિક માહિતી મળી નથી
IDLE                 ○  માન્ય Core પુરાવા મુજબ અત્યારે કામ ચાલુ નથી
ACTIVE               ●  હાલમાં વાસ્તવિક પુરાવા સાથે કાર્યરત  [<validated evidence>]
COMPLETED            ✓  આ ચોક્કસ કાર્ય પુરાવા સાથે પૂર્ણ થયું  [<terminal event>]
FAILED               !  આ ચોક્કસ કાર્ય નિષ્ફળ ગયું હોવાનો પુરાવો છે [<terminal event>]
STALE                ⌛ છેલ્લો માન્ય પુરાવો જૂનો છે
UNKNOWN              ?  હાલની સ્થિતિની પુષ્ટિ થઈ શકતી નથી
NOT_IMPLEMENTED      □  આ સુવિધા હજી બનાવવામાં આવી નથી
UNAVAILABLE          ×  સ્થિતિ મેળવવી શક્ય નથી
INCOMPLETE           ◌  જરૂરી માહિતી અધૂરી છે
```

## 7. Owner interaction journey

Each journey step has a requirement ID, permitted data, failure path and accessible equivalent.

| Req ID / action | Expected visual behavior and data | Evidence / failure behavior | Accessibility equivalent and acceptance | Approval dependency |
|---|---|---|---|---|
| `FLOW-01` Open Dashboard | Start in static/disconnected mode unless a separately approved live reader is configured. Top banner immediately says `STATIC PREVIEW` or `NO CORE TELEMETRY`. Load model/catalog only from approved local static assets. | No source → no activity markers. Asset failure → accessible 2D view and source error. | Banner and status summary available first in reading order; Owner can identify mode without interacting. | UI/runtime, asset and live-mode approvals; no runtime is started by this document. |
| `FLOW-02` Rotate brain | Pointer drag or keyboard orientation preset changes camera only; module state remains unchanged. | If WebGL fails or motion is reduced, provide 2D view/presets; never simulate rotation as telemetry. | Keyboard controls with focus and orientation label; no drag-only action. | Interaction controls, renderer and device/browser decisions. |
| `FLOW-03` Select module | Click/tap or keyboard selection changes the selected anchor and matching nav/status row only. | Unrecognized ID → UNKNOWN/catalog mismatch; do not map to a nearest module. | A list/table provides the same selection and visible focus. | Approve exact seven-ID catalog and labels. |
| `FLOW-04` Open details | Right panel shows role, implementation state, operational state, reason, freshness and provenance fields allowed by approved schema. Advanced view exposes technical IDs without replacing simple Gujarati explanation. | Missing/unsafe field is omitted with “માહિતી ઉપલબ્ધ નથી”; no guessed value. | Semantic headings; keyboard-accessible expand/collapse; plain and advanced views remain synchronized. | Data disclosure/privacy and translation approval. |
| `FLOW-05` View event evidence | Open validated event reference/timeline row and show ID, module, correlation (where applicable), sequence, timestamp, status and source label. UI does not claim independent truth beyond producer proof. | Invalid terminal/identity/gap → UNKNOWN/STALE; no complete history claim without coverage proof. | Evidence list is readable without 3D; copy/export functions are not assumed or authorized. | Contract v3 and producer trust/evidence fields must be approved. |
| `FLOW-06` Open timeline | Timeline sorts by contract sequence, not timestamp alone. Show bounded window and visible gaps/retention limit. | No events → explicit no history; gap → stale warning and no invented row. | Ordered list/table with sequence and textual gap explanation. | Event retention, privacy and history completeness policy. |
| `FLOW-07` Encounter an error | Show simple Gujarati explanation, affected module/source, technical detail toggle, and whether state is stale, unknown, incomplete or unavailable. | Do not hide error; no repeat alarm loop; never fall back to “healthy.” | Announce meaningful state transition once; alert severity and wording need accessibility review. | Error taxonomy, privacy and severity policy. |
| `FLOW-08` Use 2D fallback | Replace/augment 3D with module/contract diagram, status table and event list carrying the same identities/evidence. | If both renderer and data fail, show source/rendering error without claims. | Fully keyboard/screen-reader usable and equivalent in meaning; 3D not required. | Acceptance testing and accessibility standard. |

No journey step includes an experience-submission form, Core command, Memory write, approval action or Safety override.

## 8. Accessibility and owner-facing language

### 8.1 Baseline requirements

- Gujarati-first labels and simple explanations; paired English technical labels may appear in an Advanced View.
- Status is never conveyed by color alone: use text, shape/icon and a programmatic label.
- Keyboard navigation and visible focus for all views, module anchors, panels, timeline rows and 2D fallback controls.
- Reduced-motion and forced-colors/high-contrast behavior; no essential meaning depends on glow, animation or 3D depth.
- Screen-reader reading order follows top status → navigation → selected scene/2D equivalent → detail/evidence → timeline.
- Any ARIA/live announcement behavior must be quiet for routine/internal events and announce only meaningful state changes; exact policy requires review.
- User can zoom text and use the dashboard without hover-only controls.

### 8.2 Proposed Gujarati explanations

| Technical state | Owner-facing short explanation |
|---|---|
| `ACTIVE` | હાલમાં વાસ્તવિક પુરાવા સાથે કાર્યરત. |
| `IDLE` | માન્ય Core પુરાવા મુજબ અત્યારે આ કામ ચાલુ નથી. |
| `COMPLETED` | આ ચોક્કસ કાર્ય પુરાવા સાથે પૂર્ણ થયું. |
| `FAILED` | આ ચોક્કસ કાર્ય નિષ્ફળ ગયું હોવાનો પુરાવો છે. |
| `STALE` | છેલ્લો માન્ય પુરાવો જૂનો છે; હાલની પ્રવૃત્તિની પુષ્ટિ નથી. |
| `UNKNOWN` | હાલની સ્થિતિની પુષ્ટિ થઈ શકતી નથી. |
| `NOT_IMPLEMENTED` | આ સુવિધા હજી બનાવવામાં આવી નથી. |
| `UNAVAILABLE` | સ્થિતિ મેળવવી શક્ય નથી. |
| `INCOMPLETE` | જરૂરી માહિતી અધૂરી છે. |
| `STATIC PREVIEW` | આ સ્થિર ડિઝાઇન છે; વાસ્તવિક Core telemetry જોડાયેલ નથી. |
| `NO CORE TELEMETRY` | Coreની વાસ્તવિક માહિતી હાલ મળી રહી નથી. |

These translations are proposals, not reviewed final Gujarati. Owner/language review and accessibility validation are acceptance dependencies.

## 9. Technical data, evidence and failure boundaries

### 9.1 Data sources

| Visual data | Allowed source | Evidence rule |
|---|---|---|
| Anatomy, labels, camera views | Separately approved and provenance-recorded model asset/reference | Asset identity, source/license, orientation and label mapping must be reviewed. Geometry is not runtime brain-state evidence. |
| Module ID/name/responsibility | Approved static module catalog | Catalog existence is not capability or operational proof. |
| `NOT_IMPLEMENTED` | Approved authoritative capability manifest | Never infer from silence or a missing module record. |
| Contract edges | Approved architecture/interface catalog | Static connection is not current execution. |
| Operational status and event trace | Approved authenticated/validated Core snapshot/live event contract | Correct schema/version, source, module/correlation/event identity, ordering, terminal proof and freshness as applicable. Contract v3 does not yet satisfy approval. |
| Timeline | Approved retained event projection | Only received/validated events; show truncation, gaps and coverage. |
| Memory/Experience content | Separately approved sanitized read-only projection | No direct DB access; Phase 1 Memory persistence remains DISABLED. Raw/private content excluded unless expressly approved. |
| UI selection/camera | Ephemeral UI state only | Not persisted as Brain knowledge and not sent as a Core command. |

### 9.2 Failure behavior

| Req ID | Failure | Required response | 2D/accessibility and acceptance | Approval dependency |
|---|---|---|---|---|
| `FAIL-01` | Asset missing, corrupt, unlicensed or orientation unknown | Do not use it as final anatomy; show rendering unavailable and retain static catalog/2D. | Visible cause; all module rows remain accessible. Acceptance requires reviewed provenance and correct transform. | Asset/source/license and renderer approval. |
| `FAIL-02` | Telemetry source disconnected or absent | Show `NO CORE TELEMETRY` / `UNAVAILABLE`; clear current live markers; retain past items only as historical. | Text banner and status table; no inferred IDLE. | Transport/source approval. |
| `FAIL-03` | Invalid schema/manifest/source/identity | Reject affected evidence; show UNKNOWN; do not animate or use defaults. | Explain which class of evidence is invalid where safe. | Approved v3 or successor contract/trust boundary. |
| `FAIL-04` | Freshness >60s, tab resumes suspended, sequence gap or recovery failure | Mark prior ACTIVE as STALE immediately on resume or after 60s without valid evidence; freeze/clear live trace. | Plain status + last-valid time if allowed; new valid evidence required to restore ACTIVE. | UI timer policy is fixed; recovery mechanism still requires approval. |
| `FAIL-05` | Incomplete snapshot/history | Show INCOMPLETE and coverage limitation; do not merge unsupported history or fill missing modules from catalog. | Textual missing-data explanation and equivalent table. | Snapshot completeness and retention policy. |
| `FAIL-06` | Missing/invalid terminal evidence | Do not show COMPLETED/FAILED as verified; show UNKNOWN/INCOMPLETE reason. | Evidence panel distinguishes unverified from verified. | Terminal event/source proof approval. |
| `FAIL-07` | Rendering exception/WebGL unavailable | Preserve source status, navigation, evidence list and 2D fallback; UI failure must not affect Core. | Keyboard/table-only path remains usable. | Browser/device and acceptance scope. |
| `FAIL-08` | Unsupported module ID/unknown catalog entry | Do not attach it to a nearby anchor; expose as unknown/unmapped record if schema allows. | Accessible unmapped-items list. | Manifest/version compatibility decision. |

## 10. Model, colors, rendering and performance decisions

This blueprint intentionally does not choose unresolved technical details:

| Decision | Existing proposals | Current status |
|---|---|---|
| Asset source/license/provenance | New or properly licensed asset recommended; old/unknown model not reused without review. | **HUMAN DECISION REQUIRED**; no asset selected. |
| Model file format / delivery | Prior drafts mention GLB/glTF but do not approve a format. | **HUMAN DECISION REQUIRED**. |
| Renderer/framework/packages | Phase 1 UI spec recommends native TypeScript + Three.js; Final 3D UI Architecture has a different React/R3F suggestion. | **HUMAN DECISION REQUIRED**; this visual document is renderer-neutral. |
| Palette | Dashboard brief asks dark/professional/high contrast; prior draft suggests black with purple/blue/cyan. | Candidate only; exact colors, contrast tokens and status symbols require approval/testing. |
| Browser/device support | Phase 1 UI spec references Chrome/Edge; exact versions are open. | **HUMAN DECISION REQUIRED**. |
| Performance/model budgets | No verified target hardware, frame-rate, polygon, texture, load-time or memory budget found. | **HUMAN DECISION REQUIRED**; do not invent numeric thresholds. |
| Anatomy source/label accuracy | No atlas/source selected in reviewed documents. | **HUMAN DECISION REQUIRED**; optional internal cutaway remains off. |
| Live telemetry | Contract v3 is draft, Core/UI gap remains documented, and Phase 6 owns full integration. | **NOT APPROVED / NOT IMPLEMENTED**. |

## 11. Requirement-to-acceptance traceability

These IDs make later Owner review and independent acceptance traceable. They do not authorize tests or implementation.

| Req ID set | Design coverage | Acceptance evidence needed after separate approvals |
|---|---|---|
| `LAY-01..06` | Dashboard zones and responsive behavior | Owner review of mode/source/status visibility; later accessibility and viewport verification. |
| `VIEW-01..07` | Six anatomical/camera views plus optional cutaway gate | Asset/orientation review for each view; cutaway remains absent unless separately justified and approved. |
| `MOD-01..07` | Exact seven module identities, anchor, panel, status/evidence and accessible equivalent | Catalog completeness/uniqueness; evidence links correct module/correlation; no biological claim or UI command. |
| `STATE-01..11` | Static/source modes and nine operational/completeness states | Independent state matrix: evidence in/out, no event, expiry, invalid source, incomplete snapshot and terminal proof. |
| `FLOW-01..08` | Open, rotate, select, inspect, evidence, timeline, error and fallback journey | Keyboard and 2D parity; no mutation/network command; real evidence required for live markers. |
| `FAIL-01..08` | Asset, source, schema, freshness, completeness, terminal, renderer and catalog failures | Explicit fail-closed display; fallback remains useful; no false success/activity. |

No tests, asset audit, browser session, design review or performance measurement has been run for this blueprint. Independent acceptance requires separately approved test scope and actual evidence; this document is not a PASS report.

## 12. Open Owner decisions

**HUMAN DECISION REQUIRED** before declaring the visual design final:

1. Approve the overall layout, initial Three-quarter default and the six required camera views.
2. Approve the anatomy list and whether labels should be shown; identify an appropriate source/reference and accuracy standard.
3. Keep the optional internal cutaway excluded, or separately approve a scientifically supported source/design.
4. Approve all seven anchor positions, Gujarati/English labels and explanatory text.
5. Approve how contract edges and real event traces differ visually and what telemetry fields may be displayed.
6. Approve the `STATIC PREVIEW` vs `NO CORE TELEMETRY` wording and overall health aggregation.
7. Approve status icons/colors only after accessibility and contrast review; no colors are fixed here.
8. Resolve the renderer/framework suggestion conflict; approve asset format, licenses, provenance and any implementation stack.
9. Specify target browsers/devices and measurable performance budgets.
10. Approve accessibility standards, Gujarati translation review and responsive breakpoints.
11. Approve data disclosure/privacy/retention for Experience, Memory, Evidence and Timeline panels.
12. Approve Shared Core–UI Contract v3 or a successor, including producer trust, terminal evidence, snapshot completeness, duplicate policy and resynchronization.
13. Confirm Phase 6 ownership and issue separate approvals for asset work, code, dependencies, tests, browser/server use and live integration.

## 13. Final status and development gate

**COMPLETE VISUAL BLUEPRINT v1: DRAFT — OWNER APPROVAL REQUIRED.** This is a detailed design proposal, not an approved layout, asset specification, telemetry contract, implementation, or Phase 1/Phase 6 acceptance.

Development must remain blocked because the model and licenses are unselected, anatomy/anchor mappings and visual states need Owner review, technical/accessibility targets are open, the renderer recommendations conflict, and Contract v3/source trust/live integration are not approved or implemented. The Phase 1 UI implementation start remains subject to its own gate; this document does not approve any development or Phase 2 work.

**No source/UI file or Project Lock was modified. No asset was generated/downloaded, dependency installed, database touched, test/build run, server/browser started, or live telemetry implemented.**
