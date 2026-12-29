import type {
  CapabilityManifest,
  EventCursor,
  FreshnessStatus,
  ReadOnlyTelemetryReader,
  ReadResult,
  TelemetryEvent,
  TelemetrySnapshot,
  TelemetrySubscription,
} from "./contracts";

export class DisconnectedTelemetryReader implements ReadOnlyTelemetryReader {
  async readSnapshot(): Promise<ReadResult<TelemetrySnapshot>> {
    return {
      kind: "unavailable",
      reason: "No approved Core telemetry transport is configured.",
    };
  }

  async readCapabilities(): Promise<ReadResult<CapabilityManifest>> {
    return {
      kind: "unavailable",
      reason: "No Core capability manifest is connected.",
    };
  }

  async subscribe(
    _after: EventCursor,
    _onEvent: (event: TelemetryEvent) => void,
    onStatus: (
      status: FreshnessStatus,
      reason: string,
      streamExhausted: boolean,
    ) => void,
  ): Promise<ReadResult<TelemetrySubscription>> {
    onStatus(
      "UNAVAILABLE",
      "No approved Core telemetry transport is configured.",
      false,
    );
    return {
      kind: "unavailable",
      reason: "No approved Core telemetry transport is configured.",
    };
  }
}
