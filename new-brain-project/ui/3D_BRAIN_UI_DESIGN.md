# 3D Brain UI Design

## 1. Technology

Recommended browser stack:

- React + TypeScript;
- Three.js for WebGL rendering;
- React Three Fiber for scene/component integration;
- Zustand or lightweight typed store for UI-only state;
- local WebSocket/SSE bridge for live, read-only telemetry;
- Vite for development bundling.

Reason:

- browser-based 360° viewing;
- GPU-efficient 3D rendering;
- React component lifecycle suitability;
- clear separation from Brain Core;
- no external AI dependency;
- tested tooling ecosystem.

UI implementation remains blocked until explicit approval.

## 2. Separation

Brain Core never imports UI code. UI never:

- changes memory;
- changes safety rules;
- executes body actions;
- creates real knowledge state;
- modifies server or database;
- fabricates activity data.

The UI receives a snapshot or immutable event stream. Any connection failure shows `telemetry unavailable`, not simulated activity.

## 3. Visual Regions

- sensory cortex;
- attention;
- risk/salience;
- working/episodic/knowledge memory;
- curiosity;
- reasoning;
- verification;
- learning;
- consolidation;
- planning;
- safety governor;
- body interface.

Visual region names are conceptual. Mesh or GLB assets do not claim biological anatomy equivalence.

## 4. Real State Indicators

Allowed indicators:

- active/inactive module;
- event activity count;
- message queue depth;
- attention focus;
- novelty/uncertainty/risk values;
- knowledge stage;
- hypothesis status;
- verification progress;
- safety allow/deny/defer;
- body capability/connection;
- cycle phase;
- error/retry/latency state.

Every value must show source, timestamp and correlation ID. Unknown values show unavailable, not zero.

## 5. 360° Interaction

- orbit and zoom;
- module selection;
- region isolation;
- event timeline;
- knowledge graph layer;
- safety decision audit view;
- body capability view;
- pause telemetry;
- replay historical snapshot;
- reduced motion and accessible data table.

## 6. Visual Safety

- deny/defer states use strong, non-color-only labels;
- real-world action pending approval clearly distinguished;
- no glowing activity when no recent event exists;
- no fake pulse heartbeat;
- stale telemetry explicitly marked;
- no raw sensor content outside permission scope.
