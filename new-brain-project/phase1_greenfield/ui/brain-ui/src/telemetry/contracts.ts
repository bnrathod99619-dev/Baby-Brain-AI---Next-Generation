export const moduleIds = [
  "perception",
  "attention",
  "innate_core",
  "safety_governor",
  "memory_foundation",
  "coordinator",
  "event_telemetry",
  "curiosity",
  "reasoning",
  "experiment",
  "verification",
  "learning",
  "consolidation",
  "body_interface",
] as const;

const implementedModuleIds: readonly string[] = moduleIds.slice(0, 7);
const plannedModuleIds: readonly string[] = moduleIds.slice(7);

export type ModuleId = (typeof moduleIds)[number] | "ui_foundation";

export type OperationalStatus =
  | "IDLE"
  | "ACTIVE"
  | "COMPLETED"
  | "FAILED"
  | "NOT_IMPLEMENTED"
  | "UNKNOWN"
  | "STALE"
  | "UNAVAILABLE";

export type ImplementationStatus =
  | "IMPLEMENTED"
  | "NOT_IMPLEMENTED"
  | "UNKNOWN";

export type FreshnessStatus = "FRESH" | "STALE" | "UNKNOWN" | "UNAVAILABLE";

export interface ModuleStatus {
  readonly schema_version: number;
  readonly module_id: ModuleId | string;
  readonly implementation_status: ImplementationStatus;
  readonly operational_status: OperationalStatus;
  readonly evidence_source: string;
  readonly correlation_id?: string | null;
  readonly last_observed_at_utc?: string | null;
  readonly reason?: string | null;
}

export interface CapabilityManifest {
  readonly schema_version: number;
  readonly manifest_version: string;
  readonly generated_at_utc: string;
  readonly modules: readonly ModuleStatus[];
}

export interface EventCursor {
  readonly schema_version: number;
  readonly stream_id: string;
  readonly epoch_id: string;
  readonly sequence: number;
}

export interface TelemetryEvent {
  readonly schema_version: number;
  readonly event_id: string;
  readonly event_type: string;
  readonly module_id: ModuleId | string;
  readonly correlation_id: string;
  readonly occurred_at_utc: string;
  readonly status: OperationalStatus;
  readonly reason_code?: string | null;
  readonly stream_id: string;
  readonly epoch_id: string;
  readonly sequence: number;
}

export interface TelemetrySnapshot {
  readonly schema_version: 2;
  readonly stream_id: string;
  readonly epoch_id: string;
  readonly sequence: number;
  readonly captured_at_utc: string;
  readonly freshness: FreshnessStatus;
  readonly stream_exhausted: boolean;
  readonly modules: readonly ModuleStatus[];
}

export interface TelemetryEventBatch {
  readonly schema_version: 2;
  readonly events: readonly TelemetryEvent[];
  readonly next_cursor: EventCursor;
  readonly freshness: FreshnessStatus;
  readonly reason?: string | null;
  readonly stream_exhausted: boolean;
}

export type ReadResult<T> =
  | { readonly kind: "ok"; readonly value: T }
  | {
      readonly kind: "unavailable" | "invalid" | "stale";
      readonly reason: string;
    };

export interface TelemetrySubscription {
  readonly ready_cursor: EventCursor;
  readonly unsubscribe: () => void;
}

export interface ReadOnlyTelemetryReader {
  readSnapshot(): Promise<ReadResult<TelemetrySnapshot>>;
  readCapabilities(): Promise<ReadResult<CapabilityManifest>>;
  subscribe(
    after: EventCursor,
    onEvent: (event: TelemetryEvent) => void,
    onStatus: (
      status: FreshnessStatus,
      reason: string,
      streamExhausted: boolean,
    ) => void,
  ): Promise<ReadResult<TelemetrySubscription>>;
}

export type UiMode = "STATIC_PREVIEW" | "LIVE_READ_ONLY" | "DISCONNECTED";

const operationalStatuses: readonly OperationalStatus[] = [
  "IDLE", "ACTIVE", "COMPLETED", "FAILED",
  "NOT_IMPLEMENTED", "UNKNOWN", "STALE", "UNAVAILABLE",
];
const freshnessStatuses: readonly FreshnessStatus[] = [
  "FRESH", "STALE", "UNKNOWN", "UNAVAILABLE",
];

export function isCapabilityManifest(value: unknown): value is CapabilityManifest {
  if (
    !isRecord(value) ||
    value.schema_version !== 1 ||
    !isNonEmptyString(value.manifest_version) ||
    !isTimestamp(value.generated_at_utc) ||
    !Array.isArray(value.modules)
  ) {
    return false;
  }
  return hasCompleteModuleStatuses(value.modules);
}

export function isTelemetrySnapshot(value: unknown): value is TelemetrySnapshot {
  return (
    isRecord(value) &&
    value.schema_version === 2 &&
    isNonEmptyString(value.stream_id) &&
    isNonEmptyString(value.epoch_id) &&
    isNonNegativeInteger(value.sequence) &&
    isTimestamp(value.captured_at_utc) &&
    freshnessStatuses.includes(value.freshness as FreshnessStatus) &&
    typeof value.stream_exhausted === "boolean" &&
    Array.isArray(value.modules) &&
    hasCompleteModuleStatuses(value.modules)
  );
}

export function isTelemetryEventBatch(
  value: unknown,
): value is TelemetryEventBatch {
  if (
    !isRecord(value) ||
    value.schema_version !== 2 ||
    !freshnessStatuses.includes(value.freshness as FreshnessStatus) ||
    typeof value.stream_exhausted !== "boolean" ||
    (value.reason != null && typeof value.reason !== "string") ||
    !Array.isArray(value.events)
  ) {
    return false;
  }
  const cursor = value.next_cursor;
  if (!isEventCursor(cursor)) {
    return false;
  }
  let previousSequence: number | undefined;
  const eventIds = new Set<string>();
  return value.events.every((event: unknown) => {
    if (
      !isTelemetryEvent(event) ||
      event.stream_id !== cursor.stream_id ||
      event.epoch_id !== cursor.epoch_id ||
      event.sequence > cursor.sequence ||
      eventIds.has(event.event_id) ||
      (previousSequence !== undefined &&
        event.sequence !== previousSequence + 1)
    ) {
      return false;
    }
    eventIds.add(event.event_id);
    previousSequence = event.sequence;
    return true;
  }) &&
    (previousSequence === undefined ||
      previousSequence === cursor.sequence);
}

export function isEventCursor(value: unknown): value is EventCursor {
  return (
    isRecord(value) &&
    value.schema_version === 1 &&
    isNonEmptyString(value.stream_id) &&
    isNonEmptyString(value.epoch_id) &&
    isNonNegativeInteger(value.sequence)
  );
}

export function isTelemetryEvent(value: unknown): value is TelemetryEvent {
  return (
    isRecord(value) &&
    value.schema_version === 1 &&
    isNonEmptyString(value.event_id) &&
    isNonEmptyString(value.event_type) &&
    isNonEmptyString(value.module_id) &&
    isNonEmptyString(value.correlation_id) &&
    isNonEmptyString(value.stream_id) &&
    isNonEmptyString(value.epoch_id) &&
    isTimestamp(value.occurred_at_utc) &&
    operationalStatuses.includes(value.status as OperationalStatus) &&
    isPositiveInteger(value.sequence) &&
    (value.reason_code == null || typeof value.reason_code === "string")
  );
}

function hasCompleteModuleStatuses(modules: readonly unknown[]): boolean {
  const ids = new Set<string>();
  const valid = modules.every((module) => {
    if (!isModuleStatus(module) || ids.has(module.module_id)) {
      return false;
    }
    if (
      implementedModuleIds.includes(module.module_id)
        ? module.implementation_status !== "IMPLEMENTED" ||
          module.operational_status === "NOT_IMPLEMENTED"
        : !plannedModuleIds.includes(module.module_id) ||
          module.implementation_status !== "NOT_IMPLEMENTED" ||
          module.operational_status !== "NOT_IMPLEMENTED"
    ) {
      return false;
    }
    ids.add(module.module_id);
    return true;
  });
  return valid && implementedModuleIds.every((id) => ids.has(id));
}

function isModuleStatus(value: unknown): value is ModuleStatus {
  return (
    isRecord(value) &&
    value.schema_version === 1 &&
    isNonEmptyString(value.module_id) &&
    (value.implementation_status === "IMPLEMENTED" ||
      value.implementation_status === "NOT_IMPLEMENTED" ||
      value.implementation_status === "UNKNOWN") &&
    operationalStatuses.includes(value.operational_status as OperationalStatus) &&
    (value.operational_status !== "ACTIVE" ||
      value.implementation_status === "IMPLEMENTED") &&
    isNonEmptyString(value.evidence_source) &&
    (value.correlation_id == null || isNonEmptyString(value.correlation_id)) &&
    (value.reason == null || typeof value.reason === "string") &&
    (value.last_observed_at_utc == null ||
      isTimestamp(value.last_observed_at_utc)) &&
    (!["ACTIVE", "COMPLETED", "FAILED"].includes(value.operational_status as string) ||
      isTimestamp(value.last_observed_at_utc)) &&
    (!["ACTIVE", "COMPLETED", "FAILED"].includes(value.operational_status as string) ||
      isNonEmptyString(value.correlation_id))
  );
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function isNonEmptyString(value: unknown): value is string {
  return typeof value === "string" && value.trim().length > 0;
}

function isTimestamp(value: unknown): value is string {
  return (
    typeof value === "string" &&
    Number.isFinite(Date.parse(value)) &&
    /(?:Z|\+00:00)$/.test(value)
  );
}

function isPositiveInteger(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value > 0;
}

function isNonNegativeInteger(value: unknown): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= 0;
}
