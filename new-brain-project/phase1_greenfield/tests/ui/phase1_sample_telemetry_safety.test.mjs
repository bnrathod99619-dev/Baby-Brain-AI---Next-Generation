import assert from "node:assert/strict";
import fs from "node:fs";
import net from "node:net";
import { registerHooks } from "node:module";
import { test } from "node:test";

registerHooks({
  resolve(specifier, context, nextResolve) {
    if (
      context.parentURL?.includes("/brain-ui/src/") &&
      specifier.startsWith(".") &&
      !/\.(?:json|[cm]?[jt]sx?)$/.test(specifier)
    ) {
      return nextResolve(`${specifier}.ts`, context);
    }
    return nextResolve(specifier, context);
  },
});

const { loadSampleOutput, mountApp } = await import(
  "../../ui/brain-ui/src/app.ts"
);
const { DisconnectedTelemetryReader } = await import(
  "../../ui/brain-ui/src/telemetry/telemetryReader.ts"
);
const { isTelemetryEventBatch, isTelemetrySnapshot, moduleIds } = await import(
  "../../ui/brain-ui/src/telemetry/contracts.ts"
);
const { renderActivityTimeline } = await import(
  "../../ui/brain-ui/src/timeline/activityTimeline.ts"
);

class TestElement {
  constructor(tagName) {
    this.tagName = tagName;
    this.children = [];
    this.dataset = {};
    this.style = {};
    this.attributes = {};
    this.className = "";
    this._text = "";
  }

  get textContent() {
    return this._text + this.children.map((child) => child.textContent).join("");
  }

  set textContent(value) {
    this._text = value ?? "";
    this.children = [];
  }

  append(...children) {
    this.children.push(...children);
  }

  prepend(...children) {
    this.children.unshift(...children);
  }

  replaceChildren(...children) {
    this._text = "";
    this.children = [...children];
  }

  setAttribute(name, value) {
    this.attributes[name] = value;
  }

  addEventListener() {}
  removeEventListener() {}
  getContext() { return null; }
}

function findByClass(node, className) {
  if (node.className === className) return node;
  for (const child of node.children) {
    const match = findByClass(child, className);
    if (match) return match;
  }
  return undefined;
}

function perceptionLabel(root) {
  const list = findByClass(root, "module-list");
  const item = list.children.find((child) =>
    child.children[0].textContent.includes("(Perception)")
  );
  return findByClass(item, "status-label").attributes["aria-label"];
}

function installTestDom(t) {
  const originalDocument = globalThis.document;
  const originalWindow = globalThis.window;
  globalThis.document = {
    visibilityState: "visible",
    createElement: (tag) => new TestElement(tag),
    createElementNS: (_namespace, tag) => new TestElement(tag),
    createTextNode: (text) => {
      const node = new TestElement("#text");
      node.textContent = text;
      return node;
    },
    addEventListener() {},
    removeEventListener() {},
  };
  globalThis.window = {
    devicePixelRatio: 1,
    addEventListener() {},
    removeEventListener() {},
  };
  t.mock.method(console, "error", () => {});
  t.mock.method(console, "warn", () => {});
  const restore = () => {
    if (originalDocument === undefined) delete globalThis.document;
    else globalThis.document = originalDocument;
    if (originalWindow === undefined) delete globalThis.window;
    else globalThis.window = originalWindow;
  };
  return { root: new TestElement("root"), restore };
}

function sampleModules() {
  return moduleIds.slice(0, 7).map((module_id) => ({
    schema_version: 1,
    module_id,
    implementation_status: "IMPLEMENTED",
    operational_status: module_id === "perception" ? "IDLE" : "UNKNOWN",
    evidence_source: "sample-only",
  }));
}

class SampleReader {
  constructor() {
    const timestamp = new Date().toISOString();
    this.calls = { snapshot: 0, capabilities: 0, subscribe: 0 };
    this.snapshot = {
      schema_version: 2,
      stream_id: "sample-stream",
      epoch_id: "sample-epoch",
      sequence: 0,
      captured_at_utc: timestamp,
      freshness: "FRESH",
      stream_exhausted: false,
      modules: sampleModules(),
    };
    this.manifest = {
      schema_version: 1,
      manifest_version: "sample-only",
      generated_at_utc: timestamp,
      modules: sampleModules(),
    };
  }

  async readSnapshot() {
    this.calls.snapshot += 1;
    return { kind: "ok", value: this.snapshot };
  }
  async readCapabilities() {
    this.calls.capabilities += 1;
    return { kind: "ok", value: this.manifest };
  }

  async subscribe(after, onEvent, onStatus) {
    this.calls.subscribe += 1;
    this.onEvent = onEvent;
    this.onStatus = onStatus;
    return {
      kind: "ok",
      value: {
        ready_cursor: after,
        unsubscribe: () => { this.unsubscribed = true; },
      },
    };
  }

  disconnect() {
    this.onStatus?.("UNAVAILABLE", "Sample test finished", false);
  }
}

function sampleEvent(sequence, overrides = {}) {
  return {
    schema_version: 1,
    event_id: `sample-event-${sequence}`,
    event_type: "SAMPLE_EVENT",
    module_id: "perception",
    correlation_id: "sample-cycle",
    occurred_at_utc: new Date().toISOString(),
    status: "ACTIVE",
    stream_id: "sample-stream",
    epoch_id: "sample-epoch",
    sequence,
    ...overrides,
  };
}

async function mountedSample(t, reader = new SampleReader()) {
  const { root, restore } = installTestDom(t);
  t.after(() => {
    try {
      reader.disconnect();
    } finally {
      restore();
    }
  });
  await mountApp(root, reader);
  return { root, reader };
}

test("the normal UI starts disconnected and displays no active sample", async (t) => {
  const { root, restore } = installTestDom(t);
  t.after(restore);
  await mountApp(root);
  assert.equal(findByClass(root, "mode-banner").dataset.mode, "DISCONNECTED");
  assert.match(perceptionLabel(root), /Unavailable/);
  assert.doesNotMatch(perceptionLabel(root), /Active/);
});

test("the app safely reads and renders the static perception sample", async (t) => {
  const { root, restore } = installTestDom(t);
  t.after(restore);
  await mountApp(root);

  const samplePanel = findByClass(root, "panel sample-panel");
  const observations = findByClass(root, "sample-observation-list");
  assert.match(samplePanel.textContent, /Verified Sample Data \(Read-Only, Not Live\)/);
  assert.match(samplePanel.textContent, /Uncertainty is a rule-based signal, not truth/);
  assert.equal(observations.children.length, 3);
  assert.equal(loadSampleOutput({}), undefined);
  assert.equal(findByClass(root, "mode-banner").dataset.mode, "DISCONNECTED");
});

test("sample snapshot must not be presented as real live Core telemetry", async (t) => {
  const reader = new SampleReader();
  reader.approved = true;
  reader.verified = true;
  assert.equal(isTelemetrySnapshot(reader.snapshot), true);
  const { root } = await mountedSample(t, reader);
  assert.equal(findByClass(root, "mode-banner").dataset.mode, "DISCONNECTED");
  assert.match(perceptionLabel(root), /Unavailable/);
  assert.deepEqual(reader.calls, { snapshot: 0, capabilities: 0, subscribe: 0 });
});

test("bad identity, duplicate, gap, stale, and disconnect cannot display sample ACTIVE", async (t) => {
  for (const scenario of ["stream", "epoch", "duplicate", "gap", "stale", "disconnect"]) {
    await t.test(scenario, async (subtest) => {
      const reader = new SampleReader();
      const first = sampleEvent(1);
      let second = sampleEvent(2);
      if (scenario === "stream") {
        second = sampleEvent(2, { stream_id: "wrong-stream" });
      } else if (scenario === "epoch") {
        second = sampleEvent(2, { epoch_id: "wrong-epoch" });
      } else if (scenario === "duplicate") {
        second = sampleEvent(2, { event_id: "sample-event-1" });
      } else if (scenario === "gap") {
        second = sampleEvent(3);
      } else if (scenario === "stale") {
        reader.snapshot.freshness = "STALE";
      } else {
        reader.readSnapshot = async () => {
          reader.calls.snapshot += 1;
          return { kind: "unavailable", reason: "Sample disconnect" };
        };
      }

      if (["stream", "epoch", "duplicate", "gap"].includes(scenario)) {
        assert.equal(isTelemetryEventBatch({
          schema_version: 2,
          events: [first, second],
          next_cursor: {
            schema_version: 1,
            stream_id: "sample-stream",
            epoch_id: "sample-epoch",
            sequence: second.sequence,
          },
          freshness: "FRESH",
          stream_exhausted: false,
        }), false);
      }

      const { root } = await mountedSample(subtest, reader);
      assert.equal(findByClass(root, "mode-banner").dataset.mode, "DISCONNECTED");
      assert.match(perceptionLabel(root), /Unavailable/);
      assert.doesNotMatch(perceptionLabel(root), /Active/);
      assert.deepEqual(reader.calls, { snapshot: 0, capabilities: 0, subscribe: 0 });
      assert.equal(reader.onEvent, undefined);
    });
  }
});

test("DENY remains a decision, not a successful action", async (t) => {
  const { restore } = installTestDom(t);
  t.after(restore);
  const timeline = new TestElement("sample-timeline");
  const decision = sampleEvent(1, {
    event_type: "SAFETY_DECISION",
    module_id: "safety_governor",
    status: "COMPLETED",
    reason_code: "SAFETY_DENY",
  });
  renderActivityTimeline(timeline, [decision], 0, [{
    module_id: decision.module_id,
    correlation_id: decision.correlation_id,
    status: decision.status,
    event_id: decision.event_id,
    sequence: decision.sequence,
    occurred_at_utc: decision.occurred_at_utc,
    reason: decision.reason_code,
  }]);
  assert.match(timeline.textContent, /SAFETY_DECISION — COMPLETED/);
  assert.doesNotMatch(timeline.textContent, /SAFETY_ALLOW|ACTION_COMPLETED/);
  assert.match(timeline.textContent, /SAFETY_DENY/);
});

test("default disconnected reader exposes no write and performs no guarded I/O", async (t) => {
  const noIo = () => { throw new Error("unexpected external or database I/O"); };
  const fetchSpy = t.mock.method(globalThis, "fetch", noIo);
  const netSpy = t.mock.method(net, "connect", noIo);
  const createConnectionSpy = t.mock.method(net, "createConnection", noIo);
  const fileSpy = t.mock.method(fs, "openSync", noIo);
  const asyncFileSpy = t.mock.method(fs, "open", noIo);
  const promiseFileSpy = t.mock.method(fs.promises, "open", noIo);
  const reader = new DisconnectedTelemetryReader();
  assert.deepEqual(
    Object.getOwnPropertyNames(Object.getPrototypeOf(reader)).sort(),
    ["constructor", "readCapabilities", "readSnapshot", "subscribe"].sort(),
  );
  assert.equal((await reader.readSnapshot()).kind, "unavailable");
  assert.equal((await reader.readCapabilities()).kind, "unavailable");
  assert.equal((await reader.subscribe(
    { schema_version: 1, stream_id: "sample", epoch_id: "sample", sequence: 0 },
    () => { throw new Error("unexpected event"); },
    () => {},
  )).kind, "unavailable");
  assert.equal(fetchSpy.mock.callCount(), 0);
  assert.equal(netSpy.mock.callCount(), 0);
  assert.equal(createConnectionSpy.mock.callCount(), 0);
  assert.equal(fileSpy.mock.callCount(), 0);
  assert.equal(asyncFileSpy.mock.callCount(), 0);
  assert.equal(promiseFileSpy.mock.callCount(), 0);
});
