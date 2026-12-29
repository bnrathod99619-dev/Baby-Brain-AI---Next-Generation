import assert from "node:assert/strict";
import { test } from "node:test";
import * as contracts from "../../ui/brain-ui/src/telemetry/contracts.ts";
import { DisconnectedTelemetryReader } from "../../ui/brain-ui/src/telemetry/telemetryReader.ts";
import * as statusMapping from "../../ui/brain-ui/src/status/statusMapping.ts";
import * as timeline from "../../ui/brain-ui/src/timeline/activityTimeline.ts";

function moduleStatuses() {
  return contracts.moduleIds.slice(0, 7).map((module_id) => ({
    schema_version: 1,
    module_id,
    implementation_status: "IMPLEMENTED",
    operational_status: "UNKNOWN",
    evidence_source: "test",
  }));
}

function telemetryEvent(sequence, event_id = `event-${sequence}`) {
  return {
    schema_version: 1,
    event_id,
    event_type: "PERCEPTION_OBSERVED",
    module_id: "perception",
    correlation_id: "cycle-1",
    occurred_at_utc: "2026-01-01T00:00:00Z",
    status: "IDLE",
    stream_id: "stream-1",
    epoch_id: "epoch-1",
    sequence,
  };
}

test("snapshot requires schema v2 and an explicit exhaustion flag", () => {
  const snapshot = {
    schema_version: 2,
    stream_id: "stream-1",
    epoch_id: "epoch-1",
    sequence: 0,
    captured_at_utc: "2026-01-01T00:00:00Z",
    freshness: "FRESH",
    stream_exhausted: false,
    modules: moduleStatuses(),
  };

  assert.equal(contracts.isTelemetrySnapshot(snapshot), true);
  assert.equal(
    contracts.isTelemetrySnapshot({ ...snapshot, schema_version: 1 }),
    false,
  );
  assert.equal(
    contracts.isTelemetrySnapshot({ ...snapshot, stream_exhausted: "false" }),
    false,
  );
});

test("event batch validates stream identity, unique IDs, and sequence order", () => {
  const eventBatch = {
    schema_version: 2,
    events: [telemetryEvent(1), telemetryEvent(2)],
    next_cursor: {
      schema_version: 1,
      stream_id: "stream-1",
      epoch_id: "epoch-1",
      sequence: 2,
    },
    freshness: "FRESH",
    reason: null,
    stream_exhausted: true,
  };

  assert.equal(contracts.isTelemetryEventBatch(eventBatch), true);
  assert.equal(
    contracts.isTelemetryEventBatch({
      ...eventBatch,
      events: [telemetryEvent(1, "duplicate"), telemetryEvent(2, "duplicate")],
    }),
    false,
  );
  assert.equal(
    contracts.isTelemetryEventBatch({
      ...eventBatch,
      events: [telemetryEvent(1), telemetryEvent(3)],
    }),
    false,
  );
  assert.equal(
    contracts.isTelemetryEventBatch({
      ...eventBatch,
      stream_exhausted: 1,
    }),
    false,
  );
});

test("multiple cycle outcomes remain separate instead of selecting an aggregate", () => {
  const outcomes = [
    {
      module_id: "perception",
      correlation_id: "cycle-success",
      status: "COMPLETED",
      event_id: "event-success",
      sequence: 2,
      occurred_at_utc: "2026-01-01T00:00:02Z",
      reason: "completed",
    },
    {
      module_id: "perception",
      correlation_id: "cycle-failure",
      status: "FAILED",
      event_id: "event-failure",
      sequence: 4,
      occurred_at_utc: "2026-01-01T00:00:04Z",
      reason: "failed",
    },
  ];

  assert.deepEqual(timeline.summarizeCycleOutcomes(outcomes), {
    status: "UNKNOWN",
    reason:
      "Multiple cycle outcomes are shown separately; no aggregate is selected.",
  });
  assert.equal(
    timeline.summarizeCycleOutcomes([
      outcomes[0],
      { ...outcomes[1], status: "ACTIVE" },
    ]).status,
    "UNKNOWN",
  );
});

test("UNKNOWN and UNAVAILABLE stay distinct; only prior evidence becomes STALE", () => {
  const statuses = [
    {
      schema_version: 1,
      module_id: "perception",
      implementation_status: "IMPLEMENTED",
      operational_status: "COMPLETED",
      evidence_source: "event-1",
      correlation_id: "cycle-1",
      last_observed_at_utc: "2026-01-01T00:00:00Z",
    },
    {
      schema_version: 1,
      module_id: "attention",
      implementation_status: "IMPLEMENTED",
      operational_status: "UNKNOWN",
      evidence_source: "manifest",
    },
    {
      schema_version: 1,
      module_id: "memory_foundation",
      implementation_status: "IMPLEMENTED",
      operational_status: "UNAVAILABLE",
      evidence_source: "persistence-policy",
    },
    {
      schema_version: 1,
      module_id: "curiosity",
      implementation_status: "NOT_IMPLEMENTED",
      operational_status: "NOT_IMPLEMENTED",
      evidence_source: "manifest",
      last_observed_at_utc: "2026-01-01T00:00:00Z",
    },
  ];

  const stale = statusMapping.markStatusesStale(statuses);

  assert.equal(stale[0].operational_status, "STALE");
  assert.equal(stale[0].correlation_id, "cycle-1");
  assert.equal(stale[0].evidence_source, "event-1");
  assert.equal(statusMapping.mapModuleStatus(stale[0]).code, "STALE");
  assert.equal(stale[1].operational_status, "UNKNOWN");
  assert.equal(stale[2].operational_status, "UNAVAILABLE");
  assert.equal(stale[3].operational_status, "NOT_IMPLEMENTED");
  assert.equal(statusMapping.mapModuleStatus(stale[1]).code, "UNKNOWN");
  assert.equal(statusMapping.mapModuleStatus(stale[2]).code, "UNAVAILABLE");
  assert.equal(statusMapping.mapModuleStatus(undefined).code, "UNKNOWN");
});

test("blank telemetry reasons use the display fallback", () => {
  const display = statusMapping.mapModuleStatus({
    schema_version: 1,
    module_id: "perception",
    implementation_status: "IMPLEMENTED",
    operational_status: "COMPLETED",
    evidence_source: "event-1",
    reason: "   ",
  });

  assert.equal(display.code, "COMPLETED");
  assert.equal(display.reason, "Core તરફથી મળેલી સ્થિતિ.");
});

test("default telemetry reader fails disconnected without exposing writes", async () => {
  const reader = new DisconnectedTelemetryReader();
  const statuses = [];
  const cursor = {
    schema_version: 1,
    stream_id: "stream-1",
    epoch_id: "epoch-1",
    sequence: 0,
  };

  assert.equal((await reader.readSnapshot()).kind, "unavailable");
  assert.equal((await reader.readCapabilities()).kind, "unavailable");
  const subscription = await reader.subscribe(
    cursor,
    () => {},
    (...status) => statuses.push(status),
  );
  assert.equal(subscription.kind, "unavailable");
  assert.deepEqual(statuses, [[
    "UNAVAILABLE",
    "No approved Core telemetry transport is configured.",
    false,
  ]]);
  assert.equal("writeSnapshot" in reader, false);
});
