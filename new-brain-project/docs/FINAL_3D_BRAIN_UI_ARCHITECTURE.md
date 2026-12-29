STATUS: DRAFT / NOT APPROVED
APPROVAL: HUMAN OWNER REQUIRED

# Final 3D Brain UI Architecture — Review Draft

UI, GLB model, server અને bridge હાલ implemented નથી. તેમનું creation, dependency installation અને execution અલગ approval હેઠળ.

## Visual અને interaction

નવો human-brain model બનાવવો; creator, origin, license અને source નોંધવા. જૂનો અથવા અજાણ્યો GLB નહીં. Black background અને purple/blue/cyan holographic static appearance; 360° rotation, zoom અને conceptual region selection. પ્રદેશો biological equivalence દર્શાવતા નથી.

Gujarati dashboard: experience input, observation/memory/knowledge inspection, event timeline, curiosity/reasoning/experiment status અને errors. Keyboard navigation, non-color labels, reduced motion અને 2D fallback.

## Core separation

Core UI framework import નહીં કરે. UI read-only snapshot/event channel consume કરે; experience input અલગ validated, human-initiated command path મારફતે. સીધી SQLite write, safety change કે device action નહીં. Persistent write અને server શરૂ કરવા જરૂરી human approval અલગ.

Region activity માત્ર actual recent Core event અથવા authoritative snapshot પરથી. Static decorative effectને live activityથી સ્પષ્ટ અલગ બતાવવું. `NOT_IMPLEMENTED`, `IDLE`, `ACTIVE`, `COMPLETED`, `FAILED`, `UNKNOWN`, `STALE`, `UNAVAILABLE` વચ્ચે ભેદ. Unknown zero નહીં; mock/test fixture actual production event તરીકે નહીં.

## State recovery અને input [H01, H05, H06, M03]

Core-origin `stream_id`/`epoch_id`, contiguous sequence અને consistent `checkpoint_sequence` consume કરવાં. [R02] Snapshot પહેલાં read-only subscription register/buffer કરો; checkpoint `C` પછી Core-confirmed watermark `H` સુધી `C+1 ... H` સતત buffer/replayથી મેળવો અને પછી live `H+1`થી ચાલુ કરો. Gap, conflicting duplicate, out-of-order, overflow અથવા epoch change પર `STALE`; fresh subscription/snapshotથી ફરી મેળવો. જરૂરી replay, coverage અથવા snapshot consistency ઉપલબ્ધ ન હોય તો `STALE` અથવા `UNKNOWN`/`UNAVAILABLE`, સફળ handoff નહીં. ચોક્કસ handoff અને filtered-stream rules [contracts](FINAL_CONTRACTS_AND_EVENTS.md)માં. Freshness threshold **OPEN HUMAN DECISION — NOT APPROVED**; જૂની સ્થિતિ અનંત સમય fresh નહીં. કોઈ event ન આવવો `IDLE`નો પુરાવો નથી. `NOT_IMPLEMENTED` trusted capability manifest પરથી જ; manifest unavailable → `UNKNOWN`. Heartbeatને neural activity ન ગણવી. આ પ્રસ્તાવિત design છે, bridge/server નથી.

Gujarati free-text display original/provenance રાખે; supported claim માટે અલગ bounded human annotation અને uncertainty, unsupported input `UNKNOWN`/`NEEDS_ANNOTATION`. UI `approved=true`થી action authorize ન કરે: અલગ trusted approval service અને execution-time recheck જોઈએ; authentication **OPEN HUMAN DECISION — NOT APPROVED**. Sensor capture consent-gated; internal heartbeat silent, unchanged warning repeat નહીં; safety-critical suppression **OPEN HUMAN DECISION — NOT APPROVED**.

## Technology અને offline

React, TypeScript, Three.js અને React Three Fiber પ્રસ્તાવિત; availability, dependency licenses અને local build હજી verify કરવાના છે. Runtimeમાં local assets/fonts; external AI API અથવા key નહીં. Local bridge માટે origin validation, authorization, bounded requests, privacy અને reconnect/gap handling જરૂરી. Bridge, server, dependencies અને WAL **OPEN HUMAN DECISION — NOT APPROVED**; network access/server માટે અલગ approval.

## Tests

Event IDથી region activity trace, no event/no invented activity, reconnect/stale, UI disconnected હોય ત્યારે Core unaffected, input authorization, Gujarati labels, accessible controls અને actual WebGL rotation/zoom. Browser/server permission અથવા dependencies ન મળે તો સંબંધિત tests `PENDING`, સફળ નહીં.
