import type { TelemetryEvent } from "../telemetry/contracts";

export interface CycleOutcome {
  readonly module_id: string;
  readonly correlation_id: string;
  readonly status: "ACTIVE" | "COMPLETED" | "FAILED" | "STALE";
  readonly event_id: string;
  readonly sequence: number;
  readonly occurred_at_utc: string;
  readonly reason: string;
}

export function summarizeCycleOutcomes(
  outcomes: readonly CycleOutcome[],
): { readonly status: CycleOutcome["status"] | "UNKNOWN"; readonly reason: string } | undefined {
  if (outcomes.length === 0) {
    return undefined;
  }
  if (outcomes.length === 1) {
    return {
      status: outcomes[0]!.status,
      reason: outcomes[0]!.reason,
    };
  }
  return {
    status: "UNKNOWN",
    reason: "Multiple cycle outcomes are shown separately; no aggregate is selected.",
  };
}

export function renderActivityTimeline(
  container: HTMLElement,
  events: readonly TelemetryEvent[],
  droppedCount = 0,
  cycleOutcomes: readonly CycleOutcome[] = [],
): void {
  const content: HTMLElement[] = [];
  if (droppedCount > 0) {
    const warning = document.createElement("p");
    warning.className = "timeline-empty";
    warning.setAttribute("role", "status");
    warning.textContent =
      `આંશિક timeline: ${droppedCount} જૂની events દર્શાવવામાં આવતી નથી.`;
    content.push(warning);
  }

  if (events.length === 0) {
    const empty = document.createElement("p");
    empty.className = "timeline-empty";
    empty.textContent =
      "વાસ્તવિક Core telemetry event ઉપલબ્ધ નથી. અહીં કોઈ activity બનાવવામાં આવતી નથી.";
    content.push(empty);
  } else {
    const list = document.createElement("ol");
    list.className = "timeline-list";
    for (const event of [...events].sort((a, b) => b.sequence - a.sequence)) {
      const item = document.createElement("li");
      item.className = "timeline-item";
      const title = document.createElement("strong");
      title.textContent = `${event.module_id}: ${event.event_type} — ${event.status}`;
      const provenance = document.createElement("span");
      provenance.textContent = `Event ${event.event_id}; correlation ${event.correlation_id}`;
      const time = document.createElement("time");
      time.dateTime = event.occurred_at_utc;
      time.textContent = event.occurred_at_utc;
      item.append(title, provenance, time);
      list.append(item);
    }
    content.push(list);
  }

  if (cycleOutcomes.length > 0) {
    const heading = document.createElement("h3");
    heading.textContent = "દરેક correlation માટે અલગ cycle પરિણામ";
    const cycles = document.createElement("ol");
    cycles.className = "timeline-list";
    for (const outcome of [...cycleOutcomes].sort(
      (a, b) => b.sequence - a.sequence,
    )) {
      const item = document.createElement("li");
      item.className = "timeline-item";
      const title = document.createElement("strong");
      title.textContent =
        `${outcome.module_id}: ${outcome.status} — ${outcome.correlation_id}`;
      const provenance = document.createElement("span");
      provenance.textContent = `Evidence ${outcome.event_id}; ${outcome.reason}`;
      const time = document.createElement("time");
      time.dateTime = outcome.occurred_at_utc;
      time.textContent = outcome.occurred_at_utc;
      item.append(title, provenance, time);
      cycles.append(item);
    }
    content.push(heading, cycles);
  }
  container.replaceChildren(...content);
}
