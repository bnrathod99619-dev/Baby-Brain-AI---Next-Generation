import { regionCatalog } from "../brain/regionCatalog";
import type { ModuleStatus } from "../telemetry/contracts";
import { mapModuleStatus } from "../status/statusMapping";

export function renderStatusTable(
  container: HTMLElement,
  statuses: readonly ModuleStatus[],
): void {
  const statusById = new Map(
    statuses.map((status) => [status.module_id, status] as const),
  );
  const table = document.createElement("table");
  table.className = "fallback-table";

  const caption = document.createElement("caption");
  caption.textContent = "2D status view — live status માત્ર Core telemetryથી";
  const head = document.createElement("thead");
  const headerRow = document.createElement("tr");
  for (const label of [
    "Module",
    "સ્થિતિ",
    "કારણ",
    "Evidence source",
    "છેલ્લે નોંધાયેલ",
  ]) {
    const cell = document.createElement("th");
    cell.scope = "col";
    cell.textContent = label;
    headerRow.append(cell);
  }
  head.append(headerRow);

  const body = document.createElement("tbody");
  const knownIds = new Set<string>(
    regionCatalog.map((region) => region.moduleId),
  );
  const entries = [
    ...regionCatalog.map((region) => ({
      moduleId: region.moduleId,
      label: `${region.labelGu} (${region.label})`,
      description: region.descriptionGu,
    })),
    ...statuses
      .filter((status) => !knownIds.has(status.module_id))
      .map((status) => ({
        moduleId: status.module_id,
        label: status.module_id,
        description: "Manifest module; no Phase 1 3D region is mapped.",
      })),
  ];
  for (const entry of entries) {
    const moduleStatus = statusById.get(entry.moduleId);
    const display = mapModuleStatus(moduleStatus);
    const row = document.createElement("tr");
    const moduleCell = document.createElement("th");
    moduleCell.scope = "row";
    moduleCell.textContent = entry.label;
    const statusCell = document.createElement("td");
    statusCell.textContent = `${display.shape} ${display.labelGu}`;
    const reasonCell = document.createElement("td");
    reasonCell.textContent = `${entry.description}. ${display.reason}`;
    const evidenceCell = document.createElement("td");
    evidenceCell.textContent = moduleStatus?.evidence_source ?? "Unavailable";
    const observedCell = document.createElement("td");
    observedCell.textContent =
      moduleStatus?.last_observed_at_utc ?? "કોઈ runtime observation નથી";
    row.append(
      moduleCell,
      statusCell,
      reasonCell,
      evidenceCell,
      observedCell,
    );
    body.append(row);
  }
  table.append(caption, head, body);
  container.replaceChildren(table);
}
