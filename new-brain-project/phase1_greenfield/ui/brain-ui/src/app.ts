import { renderBrainScene, type SceneResult } from "./brain/brainScene";
import { contractConnections } from "./brain/connections";
import { regionCatalog } from "./brain/regionCatalog";
import {
  renderActivityTimeline,
  summarizeCycleOutcomes,
  type CycleOutcome,
} from "./timeline/activityTimeline";
import { renderStatusTable } from "./accessibility/statusTable";
import { renderModuleStatusPanel } from "./status/moduleStatusPanel";
import {
  mapModuleStatus,
  markStatusesStale,
} from "./status/statusMapping";
import type {
  CapabilityManifest,
  EventCursor,
  FreshnessStatus,
  ModuleStatus,
  ReadOnlyTelemetryReader,
  TelemetryEvent,
  TelemetrySnapshot,
  UiMode,
} from "./telemetry/contracts";
import { DisconnectedTelemetryReader } from "./telemetry/telemetryReader";
import {
  isCapabilityManifest,
  isEventCursor,
  isTelemetryEvent,
  isTelemetrySnapshot,
} from "./telemetry/contracts";
import sampleOutputJson from "./sample_output.json" with { type: "json" };

type SampleObservation = Readonly<{
  sample_id: string;
  original_text: string;
  normalized_text: string;
  modality: string;
  quality_status: string;
  uncertainty_detected: boolean;
  uncertainty: string | null;
  truth_status: "NOT_VERIFIED";
}>;

type SampleOutput = Readonly<{
  schema_version: 1;
  label: "Verified Sample Data (Read-Only, Not Live)";
  source: "perception.py";
  read_only: true;
  live: false;
  uncertainty_is_truth: false;
  observations: readonly SampleObservation[];
}>;

export async function mountApp(
  root: HTMLElement,
  reader: ReadOnlyTelemetryReader = new DisconnectedTelemetryReader(),
): Promise<void> {
  const shell = element("div", "app-shell");
  const header = element("header", "app-header");
  const title = element("h1");
  title.textContent = "Baby Brain AI — Phase 1";
  const intro = element("p");
  intro.textContent =
    "Browser આધારિત read-only brain foundation. આ UI Core Memory અથવા Database સુધી પહોંચતું નથી.";
  const modeBanner = element("p", "mode-banner");
  modeBanner.setAttribute("role", "status");
  header.append(title, intro, modeBanner);

  const content = element("div", "content-grid");
  const scenePanel = element("section", "panel");
  const sceneHeading = element("h2");
  sceneHeading.textContent = "Holographic module map";
  const sceneHost = element("div", "scene-host");
  sceneHost.setAttribute("aria-label", "Brain module visualization");
  const sceneHint = element("p", "scene-hint");
  sceneHint.textContent =
    "સ્થિર conceptual visualization · Drag: rotate · Scroll: zoom · પ્રકાશ અને રેખાઓ activity નથી.";
  const selected = element("p", "selected-module");
  selected.setAttribute("aria-live", "polite");
  selected.textContent = "Module પસંદ કરવા 3D node અથવા status row પસંદ કરો.";
  scenePanel.append(sceneHeading, sceneHost, sceneHint, selected);

  const statusPanel = element("section", "panel");
  const statusHeading = element("h2");
  statusHeading.textContent = "Module સ્થિતિ";
  const statusList = element("div");
  statusPanel.append(statusHeading, statusList);
  content.append(scenePanel, statusPanel);

  const statusView = element("section", "panel");
  const statusViewHeading = element("h2");
  statusViewHeading.textContent = "2D status view";
  const statusTable = element("div");
  statusView.append(statusViewHeading, statusTable);

  const connectionPanel = element("section", "panel");
  const connectionHeading = element("h2");
  connectionHeading.textContent = "નર્વસ-સિસ્ટમ જેવા contract connections";
  const connectionList = element("div");
  connectionPanel.append(connectionHeading, connectionList);

  const timelinePanel = element("section", "panel");
  const timelineHeading = element("h2");
  timelineHeading.textContent = "વાસ્તવિક Core activity";
  const timeline = element("div");
  timelinePanel.append(timelineHeading, timeline);

  const samplePanel = element("section", "panel sample-panel");
  const sampleHeading = element("h2");
  sampleHeading.textContent = "Verified Sample Data (Read-Only, Not Live)";
  const sampleData = element("div", "sample-data");
  samplePanel.append(sampleHeading, sampleData);

  let moduleStatuses: readonly ModuleStatus[] = disconnectedStatuses();
  let selectedModuleId: string | undefined;
  const updateSelection = (): void => {
    if (!selectedModuleId) {
      return;
    }
    const region = regionCatalog.find((item) => item.moduleId === selectedModuleId);
    const status = moduleStatuses.find((item) => item.module_id === selectedModuleId);
    const display = mapModuleStatus(status);
    selected.textContent = region
      ? `${region.labelGu} (${region.label}) — ${display.labelGu} (${display.labelEn}). ${region.descriptionGu}. ${display.reason} Evidence: ${status?.evidence_source ?? "unavailable"}.`
      : `${selectedModuleId} — ${display.labelGu} (${display.labelEn}). ${display.reason}`;
  };
  const sceneSelection = (moduleId: string): void => {
    selectedModuleId = moduleId;
    updateSelection();
  };
  const sceneResult = renderBrainScene(sceneHost, sceneSelection);
  if (sceneResult.kind === "unavailable") {
    showSceneFallback(sceneHost, sceneResult);
  }

  renderConnectionPanel(connectionList);
  let mode: UiMode = "STATIC_PREVIEW";
  let hasLiveSnapshot = false;
  let events: TelemetryEvent[] = [];
  updateModeBanner(modeBanner, mode);
  renderModuleStatusPanel(statusList, moduleStatuses, sceneSelection);
  renderStatusTable(statusTable, moduleStatuses);
  renderActivityTimeline(timeline, events);
  renderSampleOutput(sampleData, loadSampleOutput());

  shell.append(
    header,
    content,
    statusView,
    connectionPanel,
    timelinePanel,
    samplePanel,
  );
  root.replaceChildren(shell);

  // No approved mechanism currently verifies a live Core source.
  const trustedSourceAvailable = false;
  if (!trustedSourceAvailable) {
    updateModeBanner(
      modeBanner,
      "DISCONNECTED",
      "ચકાસાયેલ Core source ઉપલબ્ધ નથી; telemetry બંધ છે.",
    );
    return;
  }

  try {
    const [capabilityResult, snapshotResult] = await Promise.all([
      reader.readCapabilities(),
      reader.readSnapshot(),
    ]);
    if (capabilityResult.kind !== "ok" || snapshotResult.kind !== "ok") {
      const reasons = [capabilityResult, snapshotResult]
        .map((result) => result.kind === "ok" ? "" : result.reason)
        .filter((reason) => reason.length > 0);
      mode = "DISCONNECTED";
      updateModeBanner(modeBanner, mode, reasons.join(" "));
      return;
    }

    if (
      !isCapabilityManifest(capabilityResult.value) ||
      !isTelemetrySnapshot(snapshotResult.value) ||
      snapshotResult.value.freshness !== "FRESH" ||
      snapshotResult.value.stream_exhausted ||
      snapshotResult.value.sequence !== 0 ||
      snapshotResult.value.modules.some((status) =>
        ["ACTIVE", "COMPLETED", "FAILED"].includes(status.operational_status)
      ) ||
      !sameCapabilitiesAndSnapshot(
        capabilityResult.value,
        snapshotResult.value,
      )
    ) {
      mode = "DISCONNECTED";
      updateModeBanner(
        modeBanner,
        mode,
        snapshotResult.value.stream_exhausted
          ? "Stream exhausted છે; this snapshot has no event history, so live activity stays disconnected and no rollover is assumed."
          : "Core telemetry અપૂર્ણ, અમાન્ય, જૂની અથવા સંપૂર્ણ stream history વગર છે; live activity બંધ છે.",
      );
      return;
    }

    await subscribeToActualEvents(
      reader,
      capabilityResult.value,
      snapshotResult.value,
      modeBanner,
      statusList,
      statusTable,
      timeline,
      sceneSelection,
      (statuses) => {
        mode = "LIVE_READ_ONLY";
        hasLiveSnapshot = true;
        moduleStatuses = statuses;
        updateSelection();
        updateModeBanner(modeBanner, mode);
        renderModuleStatusPanel(statusList, moduleStatuses, sceneSelection);
        renderStatusTable(statusTable, moduleStatuses);
      },
      (statuses) => {
        moduleStatuses = statuses;
        updateSelection();
      },
    );
  } catch (error) {
    mode = "DISCONNECTED";
    if (hasLiveSnapshot) {
      moduleStatuses = markStatusesStale(moduleStatuses);
      updateSelection();
      renderModuleStatusPanel(statusList, moduleStatuses, sceneSelection);
      renderStatusTable(statusTable, moduleStatuses);
    }
    updateModeBanner(
      modeBanner,
      mode,
      "Telemetry વાંચી શકાયું નથી; static view ચાલુ છે.",
    );
    console.error("Telemetry initialization failed.", error);
  }
}

export function loadSampleOutput(candidate: unknown = sampleOutputJson):
  SampleOutput | undefined {
  if (!isRecord(candidate)) {
    return undefined;
  }
  if (
    candidate.schema_version !== 1 ||
    candidate.label !== "Verified Sample Data (Read-Only, Not Live)" ||
    candidate.source !== "perception.py" ||
    candidate.read_only !== true ||
    candidate.live !== false ||
    candidate.uncertainty_is_truth !== false ||
    !Array.isArray(candidate.observations) ||
    candidate.observations.length < 1 ||
    candidate.observations.length > 3 ||
    !candidate.observations.every(isSampleObservation)
  ) {
    return undefined;
  }
  return candidate as SampleOutput;
}

function isSampleObservation(candidate: unknown): candidate is SampleObservation {
  return (
    isRecord(candidate) &&
    typeof candidate.sample_id === "string" &&
    typeof candidate.original_text === "string" &&
    typeof candidate.normalized_text === "string" &&
    typeof candidate.modality === "string" &&
    typeof candidate.quality_status === "string" &&
    typeof candidate.uncertainty_detected === "boolean" &&
    (candidate.uncertainty === null ||
      typeof candidate.uncertainty === "string") &&
    candidate.truth_status === "NOT_VERIFIED"
  );
}

function isRecord(candidate: unknown): candidate is Record<string, unknown> {
  return typeof candidate === "object" && candidate !== null;
}

function renderSampleOutput(
  container: HTMLElement,
  sample: SampleOutput | undefined,
): void {
  if (!sample) {
    const unavailable = element("p", "sample-unavailable");
    unavailable.textContent =
      "Static sample unavailable; no live telemetry or inferred truth is shown.";
    container.replaceChildren(unavailable);
    return;
  }

  const list = element("ul", "sample-observation-list");
  for (const observation of sample.observations) {
    const item = element("li", "sample-observation");
    const text = element("p");
    text.textContent = observation.original_text;
    const status = element("small");
    status.textContent = `${
      observation.uncertainty_detected
        ? "Rule-based uncertainty signal detected"
        : "No rule-based uncertainty signal detected"
    }. Truth status: NOT VERIFIED.`;
    item.append(text, status);
    list.append(item);
  }
  const note = element("p", "sample-data-note");
  note.textContent =
    "Static perception samples only. Uncertainty is a rule-based signal, not truth.";
  container.replaceChildren(list, note);
}

async function subscribeToActualEvents(
  reader: ReadOnlyTelemetryReader,
  manifest: CapabilityManifest,
  snapshot: TelemetrySnapshot,
  modeBanner: HTMLElement,
  statusList: HTMLElement,
  statusTable: HTMLElement,
  timeline: HTMLElement,
  onSelect: (moduleId: string) => void,
  onReady: (statuses: ModuleStatus[]) => void,
  onStatusesChange: (statuses: ModuleStatus[]) => void,
): Promise<void> {
  const cursor: EventCursor = {
    schema_version: 1,
    stream_id: snapshot.stream_id,
    epoch_id: snapshot.epoch_id,
    sequence: snapshot.sequence,
  };
  let lastSequence = cursor.sequence;
  let currentStatuses = [...snapshot.modules];
  const events: TelemetryEvent[] = [];
  let droppedEvents = 0;
  const pending: { event: TelemetryEvent; deadline: number }[] = [];
  const eventIds = new Set<string>();
  const manifestById = new Map(
    manifest.modules.map((module) => [module.module_id, module] as const),
  );
  let state: "connecting" | "live" | "stopped" = "connecting";
  let unsubscribe: (() => void) | undefined;
  let streamExhausted = false;
  let streamExhaustionReason = "";
  type Cycle = {
    event: TelemetryEvent;
    deadline: number;
    invalidated: boolean;
    terminal?: TelemetryEvent;
  };
  const cycles = new Map<string, Map<string, Cycle>>();
  let timer: ReturnType<typeof setTimeout> | undefined;
  let proofDeadline = evidenceDeadline(snapshot.captured_at_utc);
  let proofTimestamp = Date.parse(snapshot.captured_at_utc);
  const proofExpired = (): boolean =>
    performance.now() >= proofDeadline ||
    Date.now() < proofTimestamp ||
    Date.now() - proofTimestamp >= 60_000;
  const renderStatuses = (): void => {
    onStatusesChange(currentStatuses);
    renderModuleStatusPanel(statusList, currentStatuses, onSelect);
    renderStatusTable(statusTable, currentStatuses);
  };
  const getCycleOutcomes = (moduleId?: string): CycleOutcome[] => {
    const outcomes: CycleOutcome[] = [];
    for (const [currentModuleId, records] of cycles) {
      if (moduleId !== undefined && currentModuleId !== moduleId) {
        continue;
      }
      for (const [correlationId, cycle] of records) {
        const evidence = cycle.terminal ?? cycle.event;
        const status: CycleOutcome["status"] = cycle.terminal
          ? cycle.terminal.status === "FAILED"
            ? "FAILED"
            : "COMPLETED"
          : cycle.invalidated ||
            cycle.deadline <= performance.now() ||
            state === "stopped"
            ? "STALE"
            : "ACTIVE";
        outcomes.push({
          module_id: currentModuleId,
          correlation_id: correlationId,
          status,
          event_id: evidence.event_id,
          sequence: evidence.sequence,
          occurred_at_utc: evidence.occurred_at_utc,
          reason: status === "STALE"
            ? "ACTIVE evidence expired or live telemetry stopped."
            : evidence.reason_code ?? "Actual Core event.",
        });
      }
    }
    return outcomes;
  };
  const renderTimeline = (): void => {
    renderActivityTimeline(timeline, events, droppedEvents, getCycleOutcomes());
  };
  const refreshModule = (moduleId: string): void => {
    const records = cycles.get(moduleId);
    const previous = currentStatuses.find((module) => module.module_id === moduleId);
    if (!records || !previous) {
      return;
    }
    const outcomes = getCycleOutcomes(moduleId);
    const summary = summarizeCycleOutcomes(outcomes);
    if (!summary) {
      return;
    }
    const evidenceOutcome = [...outcomes]
      .filter((outcome) => outcome.status === summary.status)
      .sort((a, b) => b.sequence - a.sequence)[0] ?? [...outcomes].sort(
        (a, b) => b.sequence - a.sequence,
      )[0]!;
    currentStatuses = currentStatuses.map((module) =>
      module.module_id === moduleId
        ? {
            ...module,
            operational_status: summary.status,
            evidence_source: evidenceOutcome.event_id,
            correlation_id: evidenceOutcome.correlation_id,
            last_observed_at_utc: evidenceOutcome.occurred_at_utc,
            reason: summary.reason,
          }
        : module,
    );
  };
  const scheduleFreshness = (): void => {
    if (timer !== undefined) {
      clearTimeout(timer);
    }
    if (state === "stopped") {
      return;
    }
    const now = performance.now();
    const deadlines = [proofDeadline];
    for (const records of cycles.values()) {
      for (const cycle of records.values()) {
        if (!cycle.terminal && !cycle.invalidated && cycle.deadline > now) {
          deadlines.push(cycle.deadline);
        }
      }
    }
    timer = setTimeout(() => {
      if (proofExpired()) {
        stopLive("60 seconds સુધી માન્ય પુરાવો મળ્યો નથી.");
        return;
      }
      for (const moduleId of cycles.keys()) {
        refreshModule(moduleId);
      }
      renderStatuses();
      renderTimeline();
      scheduleFreshness();
    }, Math.max(0, Math.min(...deadlines) - now));
  };
  const invalidateActive = (): void => {
    if (state === "stopped") {
      return;
    }
    if (proofExpired()) {
      stopLive("60 seconds સુધી માન્ય પુરાવો મળ્યો નથી.");
      return;
    }
    for (const [moduleId, records] of cycles) {
      for (const cycle of records.values()) {
        if (!cycle.terminal) {
          cycle.invalidated = true;
        }
      }
      refreshModule(moduleId);
    }
    renderStatuses();
    renderTimeline();
    scheduleFreshness();
  };
  const onVisibilityChange = (): void => invalidateActive();
  const onPageLifecycle = (): void => invalidateActive();
  const stopLive = (detail: string): void => {
    if (state === "stopped") {
      return;
    }
    const wasLive = state === "live";
    state = "stopped";
    if (timer !== undefined) {
      clearTimeout(timer);
    }
    document.removeEventListener("visibilitychange", onVisibilityChange);
    document.removeEventListener("resume", onPageLifecycle);
    window.removeEventListener("pageshow", onPageLifecycle);
    window.removeEventListener("pagehide", onPageLifecycle);
    try {
      unsubscribe?.();
    } catch (error) {
      console.error("Telemetry unsubscribe failed.", error);
    }
    currentStatuses = wasLive
      ? markStatusesStale(currentStatuses)
      : disconnectedStatuses();
    renderStatuses();
    renderTimeline();
    if (events.length > 0) {
      const history = element("p", "timeline-empty");
      history.textContent = "HISTORICAL — પહેલાં પ્રાપ્ત થયેલી events; હાલની activity નથી.";
      timeline.prepend(history);
    }
    updateModeBanner(modeBanner, "DISCONNECTED", detail);
  };
  const isStopped = (): boolean => state === "stopped";

  const applyEvent = (candidate: TelemetryEvent, deadline: number): void => {
    events.push(candidate);
    if (events.length > 100) {
      events.shift();
      droppedEvents += 1;
    }
    let records = cycles.get(candidate.module_id);
    if (candidate.status === "ACTIVE") {
      if (!records) {
        records = new Map();
        cycles.set(candidate.module_id, records);
      }
      records.set(candidate.correlation_id, {
        event: candidate,
        deadline,
        invalidated: document.visibilityState !== "visible",
      });
    } else if (candidate.status === "COMPLETED" || candidate.status === "FAILED") {
      if (!records) {
        records = new Map();
        cycles.set(candidate.module_id, records);
      }
      const previous = records.get(candidate.correlation_id);
      records.set(candidate.correlation_id, {
        event: previous?.event ?? candidate,
        deadline: previous?.deadline ?? deadline,
        invalidated: previous?.invalidated ?? false,
        terminal: candidate,
      });
    } else {
      currentStatuses = currentStatuses.map((module) =>
        module.module_id === candidate.module_id
          ? {
              ...module,
              operational_status: candidate.status,
              evidence_source: candidate.event_id,
              correlation_id: candidate.correlation_id,
              last_observed_at_utc: candidate.occurred_at_utc,
              reason: candidate.reason_code ?? "Actual Core event.",
            }
          : module,
      );
    }
    if (
      candidate.status === "ACTIVE" ||
      candidate.status === "COMPLETED" ||
      candidate.status === "FAILED"
    ) {
      refreshModule(candidate.module_id);
    }
    renderStatuses();
    renderTimeline();
    scheduleFreshness();
  };

  if (proofDeadline <= performance.now()) {
    stopLive("Snapshot freshness સાબિત થતી નથી.");
    return;
  }
  document.addEventListener("visibilitychange", onVisibilityChange);
  document.addEventListener("resume", onPageLifecycle);
  window.addEventListener("pageshow", onPageLifecycle);
  window.addEventListener("pagehide", onPageLifecycle);
  scheduleFreshness();
  let result: Awaited<ReturnType<ReadOnlyTelemetryReader["subscribe"]>>;
  try {
    result = await reader.subscribe(
      cursor,
      (candidate) => {
        if (state === "stopped") {
          return;
        }
        if (proofExpired()) {
          stopLive("60 seconds સુધી માન્ય પુરાવો મળ્યો નથી.");
          return;
        }
        if (
          !isTelemetryEvent(candidate) ||
          candidate.stream_id !== cursor.stream_id ||
          candidate.epoch_id !== cursor.epoch_id ||
          candidate.sequence !== lastSequence + 1 ||
          eventIds.has(candidate.event_id)
        ) {
          stopLive("Telemetry event invalid અથવા ક્રમબાહ્ય છે; live activity બંધ છે.");
          return;
        }
        if (Date.parse(candidate.occurred_at_utc) > Date.now()) {
          stopLive("Telemetry eventનો સમય ભવિષ્યમાં છે; freshness સાબિત થતી નથી.");
          return;
        }
        const capability = manifestById.get(candidate.module_id);
        if (
          !capability ||
          capability.implementation_status !== "IMPLEMENTED" ||
          candidate.status === "NOT_IMPLEMENTED"
        ) {
          stopLive("અપૂર્ણ અથવા અજ્ઞાત moduleની event અવગણાઈ છે.");
          return;
        }
        if (eventIds.size >= 50) {
          stopLive("Event identity મર્યાદા પૂર્ણ; telemetry ફરી શરૂ કરવી જરૂરી છે.");
          return;
        }
        lastSequence = candidate.sequence;
        eventIds.add(candidate.event_id);
        const deadline = evidenceDeadline(candidate.occurred_at_utc);
        if (deadline > proofDeadline) {
          proofDeadline = deadline;
          proofTimestamp = Date.parse(candidate.occurred_at_utc);
        }
        if (state === "connecting") {
          pending.push({ event: candidate, deadline });
          if (pending.length > 100) {
            stopLive("Handshake પહેલાં વધુ પડતી telemetry મળી; live activity બંધ છે.");
          }
        } else {
          applyEvent(candidate, deadline);
        }
        scheduleFreshness();
      },
      (
        freshness: FreshnessStatus,
        reason: string,
        exhausted: boolean,
      ) => {
        if (exhausted) {
          streamExhausted = true;
          streamExhaustionReason = reason;
          if (state === "live") {
            stopLive(
              streamExhaustionReason ||
                "Stream exhausted after retaining its final event evidence; no rollover.",
            );
          }
          return;
        }
        if (freshness !== "FRESH") {
          stopLive(reason || `Telemetry freshness ${freshness}.`);
        }
      },
    );
  } catch (error) {
    stopLive("Telemetry subscription નિષ્ફળ થઈ.");
    throw error;
  }

  if (result.kind !== "ok") {
    stopLive(result.reason);
    return;
  }
  const stopSubscription = result.value.unsubscribe;
  if (typeof stopSubscription !== "function") {
    stopLive("Telemetry subscription અમાન્ય છે.");
    return;
  }
  unsubscribe = stopSubscription;
  if (isStopped()) {
    unsubscribe();
    return;
  }
  if (proofExpired()) {
    stopLive("Telemetry handshakeનો પુરાવો જૂનો છે.");
    return;
  }
  if (
    !isEventCursor(result.value.ready_cursor) ||
    result.value.ready_cursor.stream_id !== cursor.stream_id ||
    result.value.ready_cursor.epoch_id !== cursor.epoch_id ||
    result.value.ready_cursor.sequence !== cursor.sequence
  ) {
    stopLive("Telemetry handshake અથવા stream identity અમાન્ય છે.");
    return;
  }
  state = "live";
  onReady(currentStatuses);
  for (const { event, deadline } of pending) {
    if (isStopped()) {
      break;
    }
    applyEvent(event, deadline);
  }
  if (streamExhausted) {
    stopLive(
      streamExhaustionReason ||
        "Stream exhausted after retaining its final event evidence; no rollover.",
    );
  }
}

function evidenceDeadline(timestamp: string): number {
  const now = performance.now();
  const age = Date.now() - Date.parse(timestamp);
  return age < 0 || !Number.isFinite(age) ? now : now + Math.max(0, 60_000 - age);
}

function sameCapabilitiesAndSnapshot(
  manifest: CapabilityManifest,
  snapshot: TelemetrySnapshot,
): boolean {
  const capabilities = new Map(
    manifest.modules.map((module) => [module.module_id, module] as const),
  );
  if (capabilities.size !== snapshot.modules.length) {
    return false;
  }
  const snapshotIds = new Set<string>();
  return snapshot.modules.every((module) => {
    const capability = capabilities.get(module.module_id);
    if (snapshotIds.has(module.module_id)) {
      return false;
    }
    snapshotIds.add(module.module_id);
    return (
      capability !== undefined &&
      capability.implementation_status === module.implementation_status
    );
  });
}

function renderConnectionPanel(container: HTMLElement): void {
  const list = element("ul", "connection-list");
  for (const connection of contractConnections) {
    const item = element("li");
    const label = element("strong");
    label.textContent = `${connection.source} → ${connection.target}`;
    const detail = element("span");
    detail.textContent = ` — ${connection.labelGu} (${connection.label})`;
    item.append(label, detail);
    if (connection.condition) {
      const condition = element("small");
      condition.textContent = ` ${connection.condition}`;
      item.append(condition);
    }
    list.append(item);
  }
  container.replaceChildren(list);
}

function disconnectedStatuses(): ModuleStatus[] {
  return regionCatalog
    .filter((region) => region.visualKind === "core-region")
    .map((region) => ({
      schema_version: 1,
      module_id: region.moduleId,
      implementation_status: "UNKNOWN",
      operational_status: "UNAVAILABLE",
      evidence_source: "No Core telemetry connected",
      reason: "સ્થિર પૂર્વાવલોકન: વાસ્તવિક Core status પ્રાપ્ત થયું નથી.",
    }));
}

function updateModeBanner(
  banner: HTMLElement,
  mode: UiMode,
  detail?: string,
): void {
  banner.dataset.mode = mode;
  if (mode === "LIVE_READ_ONLY") {
    banner.textContent = `LIVE_READ_ONLY — વાસ્તવિક Core telemetry, માત્ર વાંચન. ${
      detail ?? ""
    }`;
  } else if (mode === "DISCONNECTED") {
    banner.textContent = `DISCONNECTED — live activity બંધ. ${
      detail ?? "હાલ કોઈ વિશ્વસનીય Core telemetry ઉપલબ્ધ નથી."
    }`;
  } else {
    banner.textContent =
      "STATIC_PREVIEW — સ્થિર architecture view; કોઈ live activity બતાવવામાં આવતી નથી.";
  }
}

function showSceneFallback(container: HTMLElement, result: SceneResult): void {
  if (result.kind !== "unavailable") {
    return;
  }
  const message = element("p", "scene-fallback");
  message.textContent =
    "WebGL ઉપલબ્ધ નથી. નીચેનું 2D status view વાપરો. 3D renderer error browser consoleમાં નોંધાયો છે.";
  container.replaceChildren(message);
  console.warn("WebGL visualization unavailable.", result.reason);
}

function element<K extends keyof HTMLElementTagNameMap>(
  tagName: K,
  className?: string,
): HTMLElementTagNameMap[K] {
  const node = document.createElement(tagName);
  if (className) {
    node.className = className;
  }
  return node;
}
