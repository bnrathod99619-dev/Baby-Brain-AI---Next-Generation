# Core–UI Telemetry: સરળ નિર્ણય સારાંશ

**STATUS: DRAFT — NOT APPROVED**  
**તારીખ:** 2026-12-04. નીચેના બધા નિર્ણયો **ભલામણ** છે; Human Ownerએ હજી મંજૂર કર્યા નથી. [Project Lock v4](../../PROJECT_LOCK_Gujarati_Master_v4.md) સર્વોચ્ચ છે.

## ચાર મુખ્ય ભલામણો

1. **એકસાથે ચાલતાં કામ:** દરેક કામને અલગ correlation ઓળખ આપવી. એક કામ પૂરું થાય એટલે બીજું પૂરું થયું માનવું નહીં. સમય પૂરો થયેલું પણ અધૂરું કામ `STALE` રહેશે, `COMPLETED` નહીં.
2. **પૂરું થવાનો પુરાવો:** `COMPLETED` અથવા `FAILED` સાથે મૂળ Core eventની ઓળખ, કામ, module, સમય અને ક્રમ સરખા હોવા જોઈએ. માત્ર લખેલું status કે ખાલી ID પૂરતું નથી.
3. **Snapshotની સંપૂર્ણતા:** સંપૂર્ણતા, આંતરિક સુસંગતતા અને તાજગી અલગ તપાસવી. તાજું પરંતુ અધૂરું snapshot સંપૂર્ણ નહીં ગણાય. બધા ચાલુ/સમયસર પુરાવા વગર અધૂરા થયેલાં કામ દેખાવાં જોઈએ; જૂના પૂર્ણ કામનો આખો ઇતિહાસ હોવાનો દાવો નહીં.
4. **સંદેશ ખોવાય ત્યારે:** activity રોકીને `STALE` બતાવવું; શંકાસ્પદ buffer કાઢવો અને મંજૂર ભવિષ્યની read-only પ્રક્રિયામાં નવા snapshot અને સતત event ક્રમથી જ જોડાણ ફરી ચકાસવું. પુરાવો ન મળે તો `UNKNOWN`/`UNAVAILABLE`; ખૂટતા events ઘડવા નહીં.

## D1–D7: ભલામણ, મંજૂરી બાકી

| નિર્ણય | ભલામણ |
|---|---|
| D1 | ચાલુ અને expired અધૂરાં cycles અલગ રાખો; પુરાવા ઉપલબ્ધ હોય એવા મર્યાદિત terminal cycles પણ દર્શાવો. |
| D2 | Terminal status સાથે આખો સંબંધિત વાસ્તવિક event રાખો અને તેની ઓળખ ચકાસો. |
| D3 | Coreનો versioned manifest: સાત મંજૂર implemented modules ફરજિયાત; જાણીતા planned modules હોય તો માત્ર `NOT_IMPLEMENTED`. |
| D4 | Module/cycle completeness, consistency અને freshness અલગ રાખો; producerનો વિશ્વસનીય પુરાવો પણ જરૂરી. |
| D5 | ખામી વખતે જૂનો buffer કાઢો; નવું subscription, snapshot અને સતત checkpoint ક્રમ ચકાસો. |
| D6 | પ્રતિ stream વધુમાં વધુ 50 event IDs યાદ રાખો; duplicate ફરી activity ન બને અને strict policy હેઠળ view `STALE` થાય. |
| D7 | ઉપલબ્ધતા, વિશ્વાસ, completeness અને freshness પછી જ વાસ્તવિક સ્થિતિ બતાવો; ACTIVE સાથે બીજા cycleની FAILED માહિતી છુપાવશો નહીં. |

અહીં D6ની strict duplicate ભલામણ એક જૂના draftની identical duplicate અવગણવાની ભલામણથી જુદી છે; માલિકનો નિર્ણય જરૂરી છે. સંપૂર્ણ વિગત [D1–D7](ARCHITECTURE_DECISION_RECORDS_TELEMETRY_v1.md) અને [Contract v2](SHARED_CORE_UI_TELEMETRY_CONTRACT_PROPOSAL_v2.md)માં છે.

## યથાવત્ મર્યાદા અને આગળનું પગલું

Coreનું ACTIVE expiry તેના monotonic clockથી 60 seconds, UIનો અલગ 60-second/tab નિયમ, વધુમાં વધુ 10 અધૂરા correlations અને 50 IDs પ્રતિ stream યથાવત્ છે. મર્યાદા ઓળંગાય ત્યારે સ્પષ્ટ ભૂલ સાથે fail-closed. Memory persistence `DISABLED`; Attention routing `UNKNOWN`; UI read-only અને બનાવટી activity નહીં.

હાલ Core snapshotમાં terminal correlationનો પૂરતો પુરાવો નથી અને live bridge મંજૂર/અમલમાં નથી. એટલે આ દસ્તાવેજથી live system તૈયાર થયો નથી અને Phase 1 પૂર્ણ થયો નથી. સંપૂર્ણ ઇતિહાસ માટે ભવિષ્યમાં અલગ storage/retention નિર્ણય જરૂરી છે.

માલિકે D1–D7, eventનો વિશ્વસનીય સ્ત્રોત, manifest version, recovery અને privacy નક્કી કરવાના છે. Project Lockમાં persistent writes અંગેના બે શબ્દપ્રયોગની પણ માનવીય સ્પષ્ટતા બાકી છે. પછી પણ code, database, bridge, test, build, server, browser અને Phase 2 માટે લાગુ અલગ મંજૂરી જરૂરી રહેશે. [Consistency review](PROJECT_LOCK_AND_BLUEPRINT_CONSISTENCY_REVIEW.md) બધી મર્યાદાઓ નોંધે છે.
