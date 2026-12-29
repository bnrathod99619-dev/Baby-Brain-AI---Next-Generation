import type {
  ModuleStatus,
  OperationalStatus,
} from "../telemetry/contracts";

export interface DisplayStatus {
  readonly code: OperationalStatus;
  readonly labelGu: string;
  readonly labelEn: string;
  readonly reason: string;
  readonly shape: string;
}

const labels: Record<OperationalStatus, Omit<DisplayStatus, "code" | "reason">> = {
  IDLE: { labelGu: "નિષ્ક્રિય", labelEn: "Idle", shape: "○" },
  ACTIVE: { labelGu: "સક્રિય", labelEn: "Active", shape: "●" },
  COMPLETED: { labelGu: "પૂર્ણ", labelEn: "Completed", shape: "✓" },
  FAILED: { labelGu: "નિષ્ફળ", labelEn: "Failed", shape: "!" },
  NOT_IMPLEMENTED: {
    labelGu: "હજુ અમલમાં નથી",
    labelEn: "Not implemented",
    shape: "—",
  },
  UNKNOWN: { labelGu: "અજ્ઞાત", labelEn: "Unknown", shape: "?" },
  STALE: { labelGu: "માહિતી જૂની છે", labelEn: "Stale", shape: "↻" },
  UNAVAILABLE: {
    labelGu: "હાલ ઉપલબ્ધ નથી",
    labelEn: "Unavailable",
    shape: "×",
  },
};

export function mapModuleStatus(status?: ModuleStatus): DisplayStatus {
  if (!status) {
    return format("UNKNOWN", "Core સ્થિતિની વિશ્વસનીય માહિતી ઉપલબ્ધ નથી.");
  }

  const reason = status.reason?.trim();
  if (status.implementation_status === "NOT_IMPLEMENTED") {
    return format(
      "NOT_IMPLEMENTED",
      reason || "Core manifest મુજબ આ module અમલમાં નથી.",
    );
  }

  if (status.operational_status === "UNAVAILABLE") {
    return format("UNAVAILABLE", reason || "Core telemetry is unavailable.");
  }

  if (
    status.implementation_status !== "IMPLEMENTED" ||
    !status.evidence_source
  ) {
    return format("UNKNOWN", "Module status માટે પૂરતો પુરાવો નથી.");
  }

  return format(
    status.operational_status,
    reason || "Core તરફથી મળેલી સ્થિતિ.",
  );
}

export function markStatusesStale(
  statuses: readonly ModuleStatus[],
): ModuleStatus[] {
  return statuses.map((status) => {
    if (
      status.implementation_status === "NOT_IMPLEMENTED" ||
      !status.last_observed_at_utc ||
      status.operational_status === "UNKNOWN" ||
      status.operational_status === "UNAVAILABLE"
    ) {
      return status;
    }
    return {
      ...status,
      operational_status: "STALE",
      reason: "Telemetry freshness lost; prior live status is not current.",
    };
  });
}

function format(code: OperationalStatus, reason: string): DisplayStatus {
  return { code, ...labels[code], reason };
}
