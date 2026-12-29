import { regionCatalog } from "../brain/regionCatalog";
import type { ModuleStatus } from "../telemetry/contracts";
import { mapModuleStatus } from "./statusMapping";

export function renderModuleStatusPanel(
  container: HTMLElement,
  statuses: readonly ModuleStatus[],
  onSelect?: (moduleId: string) => void,
): void {
  const statusById = new Map(
    statuses.map((status) => [status.module_id, status] as const),
  );
  const list = document.createElement("ul");
  list.className = "module-list";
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
    const display = mapModuleStatus(statusById.get(entry.moduleId));
    const item = document.createElement("li");
    item.className = "module-item";
    item.tabIndex = onSelect ? 0 : -1;
    if (onSelect) {
      item.setAttribute("role", "button");
    }

    const name = document.createElement("strong");
    name.textContent = entry.label;

    const status = document.createElement("span");
    status.className = "status-label";
    status.setAttribute("aria-label", `${display.labelGu} / ${display.labelEn}`);
    const shape = document.createElement("span");
    shape.className = "status-shape";
    shape.setAttribute("aria-hidden", "true");
    shape.textContent = display.shape;
    status.append(shape, document.createTextNode(display.labelGu));

    const reason = document.createElement("p");
    reason.className = "status-reason";
    reason.textContent = `${entry.description}. ${display.reason}`;
    const evidence = document.createElement("small");
    const moduleStatus = statusById.get(entry.moduleId);
    const source = moduleStatus?.evidence_source;
    const observed = moduleStatus?.last_observed_at_utc;
    evidence.textContent = [
      source ? `Evidence: ${source}` : "Evidence: unavailable",
      observed ? `છેલ્લે નોંધાયેલ: ${observed}` : "કોઈ runtime observation નથી",
    ].join(" · ");

    item.append(name, status, reason, evidence);
    if (onSelect) {
      item.addEventListener("click", () => onSelect(entry.moduleId));
      item.addEventListener("keydown", (event: KeyboardEvent) => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          onSelect(entry.moduleId);
        }
      });
    }
    list.append(item);
  }

  container.replaceChildren(list);
}
