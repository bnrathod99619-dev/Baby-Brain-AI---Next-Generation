import type { ModuleId } from "../telemetry/contracts";

export interface ContractConnection {
  readonly id: string;
  readonly source: ModuleId;
  readonly target: ModuleId;
  readonly label: string;
  readonly labelGu: string;
  readonly condition?: string;
}

export const contractConnections: readonly ContractConnection[] = [
  {
    id: "perception-to-coordinator",
    source: "perception",
    target: "coordinator",
    label: "Observation",
    labelGu: "અવલોકન",
  },
  {
    id: "coordinator-to-attention",
    source: "coordinator",
    target: "attention",
    label: "Assessment request",
    labelGu: "મૂલ્યાંકન વિનંતી",
  },
  {
    id: "attention-to-coordinator",
    source: "attention",
    target: "coordinator",
    label: "Assessment result",
    labelGu: "મૂલ્યાંકન પરિણામ",
  },
  {
    id: "memory-to-attention",
    source: "memory_foundation",
    target: "attention",
    label: "Optional read-only snapshot",
    labelGu: "વૈકલ્પિક read-only snapshot",
  },
  {
    id: "innate-to-safety",
    source: "innate_core",
    target: "safety_governor",
    label: "Immutable policy",
    labelGu: "અપરિવર્તિત નીતિ",
  },
  {
    id: "coordinator-to-safety",
    source: "coordinator",
    target: "safety_governor",
    label: "Gated operation request",
    labelGu: "સુરક્ષા તપાસની વિનંતી",
  },
  {
    id: "safety-to-coordinator",
    source: "safety_governor",
    target: "coordinator",
    label: "Decision",
    labelGu: "સુરક્ષા નિર્ણય",
  },
  {
    id: "coordinator-to-memory",
    source: "coordinator",
    target: "memory_foundation",
    label: "Write only after Safety allow",
    labelGu: "Safety મંજૂરી પછી જ write",
    condition: "Phase 1 persistence is disabled; no write occurs.",
  },
  {
    id: "perception-to-telemetry",
    source: "perception",
    target: "event_telemetry",
    label: "Actual events",
    labelGu: "વાસ્તવિક ઘટનાઓ",
  },
  {
    id: "attention-to-telemetry",
    source: "attention",
    target: "event_telemetry",
    label: "Actual events",
    labelGu: "વાસ્તવિક ઘટનાઓ",
  },
  {
    id: "innate-to-telemetry",
    source: "innate_core",
    target: "event_telemetry",
    label: "Conditional event contract",
    labelGu: "શરતી event contract",
    condition: "Innate Core does not currently emit a runtime event.",
  },
  {
    id: "safety-to-telemetry",
    source: "safety_governor",
    target: "event_telemetry",
    label: "Actual decisions",
    labelGu: "વાસ્તવિક નિર્ણયો",
  },
  {
    id: "memory-to-telemetry",
    source: "memory_foundation",
    target: "event_telemetry",
    label: "Conditional status contract",
    labelGu: "શરતી status contract",
    condition: "Memory Foundation does not currently emit a runtime event.",
  },
  {
    id: "coordinator-to-telemetry",
    source: "coordinator",
    target: "event_telemetry",
    label: "Actual cycle events",
    labelGu: "વાસ્તવિક ચક્ર ઘટનાઓ",
  },
  {
    id: "telemetry-to-ui",
    source: "event_telemetry",
    target: "ui_foundation",
    label: "Read-only projection",
    labelGu: "માત્ર વાંચન દૃશ્ય",
    condition: "Conceptual contract only; no Phase 1 live bridge exists.",
  },
];
