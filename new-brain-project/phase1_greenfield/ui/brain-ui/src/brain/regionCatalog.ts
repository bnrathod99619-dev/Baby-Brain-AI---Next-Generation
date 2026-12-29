import type { ModuleId } from "../telemetry/contracts";

export interface RegionDescriptor {
  readonly moduleId: ModuleId;
  readonly label: string;
  readonly labelGu: string;
  readonly descriptionGu: string;
  readonly position: readonly [number, number, number];
  readonly visualKind: "core-region" | "external-shell";
}

export const regionCatalog: readonly RegionDescriptor[] = [
  {
    moduleId: "perception",
    label: "Perception",
    labelGu: "સંવેદન",
    descriptionGu: "માનવી દ્વારા આપેલા લખાણનું અવલોકન",
    position: [-3.55, 1.35, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "attention",
    label: "Attention",
    labelGu: "ધ્યાન",
    descriptionGu: "હાલમાં નક્કી ન થયેલી પ્રાથમિકતા નીતિ",
    position: [-1.7, 2.65, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "innate_core",
    label: "Innate Core",
    labelGu: "જન્મજાત મૂળ નિયમો",
    descriptionGu: "અપરિવર્તિત મૂળભૂત નિયમો",
    position: [1.2, 2.7, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "safety_governor",
    label: "Safety Governor",
    labelGu: "સુરક્ષા નિયંત્રણ",
    descriptionGu: "ક્રિયા કરતાં પહેલાં સુરક્ષા નિર્ણય",
    position: [3.45, 1.35, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "memory_foundation",
    label: "Memory Foundation",
    labelGu: "મેમરી આધાર",
    descriptionGu: "Phase 1માં ડેટાબેઝ persistence બંધ",
    position: [3.45, -1.25, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "coordinator",
    label: "Brain Coordinator",
    labelGu: "મગજ સંકલન",
    descriptionGu: "એક મર્યાદિત intake ચક્રનું સંકલન",
    position: [1.15, -2.55, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "event_telemetry",
    label: "Event and Telemetry",
    labelGu: "ઘટના અને ટેલિમેટ્રી",
    descriptionGu: "વાસ્તવિક Core ઘટનાઓનો read-only પ્રવાહ",
    position: [-1.7, -2.55, 0],
    visualKind: "core-region",
  },
  {
    moduleId: "ui_foundation",
    label: "3D UI Foundation",
    labelGu: "3D UI આધાર",
    descriptionGu: "Coreથી અલગ, માત્ર વાંચન માટેનું દૃશ્ય",
    position: [-3.55, -1.25, 0],
    visualKind: "external-shell",
  },
];
