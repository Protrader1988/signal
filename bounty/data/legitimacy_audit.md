# Legitimacy audit

Run on the rebuilt Finder data (TOTAL: 288 PASS / 2 FAIL (counted from the lines above; code 3d02b41, ). Nikko's standing rule, Dec 13: the whole system has to be legit, not a front that looks good over hollow data.

## Checks

- PASS: LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (White Plains 361, Mount Vernon 121, New Rochelle 576, Yonkers 2857, Peekskill 12, Port Chester 1)
- PASS: LA2 developers: the best-known names return their real records, sampled records re-found in the source files: LUMAJ: 34 names, 211 records (DOB filing (Bronx) 187; Owner of record (NYS 2025 roll, Yonkers) 12; Owner of record (MapPLUTO, Bronx) 11; Owner of record (NYS 2025 roll, White Plains) 1); 6 of 6 sampled records re-found in source | TINAJ: 20 names, 44 records (DOB filing (Bronx) 30; Owner of record (NYS 2025 roll, Yonkers) 8; Owner of record (MapPLUTO, Bronx) 5; Owner of record (NYS 2025 roll, New Rochelle) 1); 6 of 6 sampled records re-found in source | RROKU: 7 names, 11 records (Owner of record (MapPLUTO, Bronx) 5; DOB filing (Bronx) 3; Owner of record (NYS 2025 roll, Yonkers) 3); 6 of 6 sampled records re-found in source | WESTORCHARD: 1 names, 256 records (DOB filing (Bronx) 256); 6 of 6 sampled records re-found in source
- PASS: LA3 prices: all 268 town acquisitions trace to a recorded arm's-length whole-parcel sale row (same price and date) and their $/BSF recomputes
- FAIL: LA4 Bronx price bases behind verdicts: {'letter': 51, 'off-market': 19, 'ask': 31, 'broker-confirmed': 2}; verdicts resting on no actual price: 19 (off-market ceiling)
- PASS: LA5 gates: 1 READ labels each point at a logged session in live_map_reads.json; 91 NOT READ have none
- PASS: LA6 towns: every lot sits in a district its town's own code ledger reads and cites
- PASS: LB sample traced end to end: 61 lots (White Plains 12, Mount Vernon 12, New Rochelle 12, Yonkers 12, Peekskill 12, Port Chester 1); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on 61 (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)
- FAIL: LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)
- PASS: LM-1 White Plains Envelope tab: governing rule and district basis present on 361 of 361 lots (was empty on all 361: the builder read the wrong column)
- PASS: LM-2 Bronx records: lot size missing 0, class missing 0, district not a real zoning district 0 of 103 (now read from MapPLUTO per BBL, summed or joined for assemblies)
- PASS: LM-3 lots with no address or owner: 6 flagged 'searchable by print key only' with the reason (Mount Vernon); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged
- PASS: LM-4 build stamp reads the committed acceptance aggregate: "TOTAL: 288 PASS / 2 FAIL (counted from the lines above; code" (was '== ui_test.py': it read the last line of a file still being written)
- PASS: LM-5 Decide says plainly: "Bronx: 0 of 56 PURSUE lots can be decided today. All of them still need a live map read. The only lot read live so far (1720 BOONE AVENUE) is HOLD."
- PASS: LN no-blanks gate: every field of all 4031 lots is populated from its source, or is a named open item with its route (12 MISSING items, each with a route); blanks or placeholders: 0
- FAIL: LD developer extraction (318 firms, per Muse) present in the repo and wired into the index: NOT IN THE REPO (route: Muse commits it to bounty/inbox/; the index joins it on the next build)

## Defects by name (count, then instances)

### A4 Bronx verdict priced at Nikko's own offer-letter figure (an offer, not a recorded sale or an ask): 51

- 2022770050 102 BRUCKNER BOULEVARD PURSUE
- 2022960026 85 BRUCKNER BOULEVARD PURSUE
- 2024830045 62 EAST 161 STREET PURSUE
- 2024840005 51 EAST 161 STREET PURSUE
- 2025330118 1339 UNIVERSITY AVENUE PURSUE
- 2026100001 3524 3 AVENUE PURSUE
- 2027420003 940 SOUTHERN BOULEVARD PURSUE
- 2027900052 1695 CLAY AVENUE HOLD
- 2027900053 1693 CLAY AVENUE PURSUE
- 2027900054 1691 CLAY AVENUE HOLD
- 2028000049 243 EAST 175 STREET HOLD
- 2028000050 241 EAST 175 STREET HOLD
- 2028200056 1515 MORRIS AVENUE PASS
- 2028200060 1507 MORRIS AVENUE PASS
- 2028200061 1505 MORRIS AVENUE PASS
- 2028390081 121 EAST 169 STREET PURSUE
- 2028460006 1510 JEROME AVENUE HOLD
- 2028550045 1275 JEROME AVENUE PURSUE
- 2028570021 1446 CROMWELL AVENUE HOLD
- 2028570022 1448 CROMWELL AVENUE HOLD
- 2028640021 1337 INWOOD AVENUE PURSUE
- 2029800004 1288 SOUTHERN BOULEVARD PURSUE
- 2029850045 918 EAST TREMONT AVENUE PURSUE
- 2030870014 632 CRESCENT AVENUE PURSUE
- 2030960008 747 EAST 180 STREET PURSUE
- 2031120018 771 EAST 182 STREET PURSUE
- 2031580016 2262 GRAND CONCOURSE PURSUE
- 2032480046 2717 RESERVOIR AVENUE PURSUE
- 2033550136 WEBSTER AVENUE PURSUE
- 2036610001 1701 STORY AVENUE PURSUE
- 2039520017 1603 UNIONPORT ROAD PURSUE
- 2040620023 2411 POPLAR STREET HOLD
- 2053090050 2917 BRUCKNER BOULEVARD HOLD
- 2057080093 3121 KINGSBRIDGE AVENUE PURSUE
- 2057760609 4572 MANHATTAN COLLEGE PY PURSUE
- 2025330116+2025330118+2025330120 UNIVERSITY AVENUE + 1339 UNIVERSITY AVENUE +  DR M L KING JR BLVD PURSUE
- 2027900051+2027900052+2027900053+2027900054 1697 CLAY AVENUE + 1695 CLAY AVENUE + 1693 CLAY AVENUE + 1691 CLAY AVENUE HOLD
- 2028000047+2028000048+2028000049+2028000050+2028000051+2028000053 249 EAST 175 STREET + 247 EAST 175 STREET + 243 EAST 175 STREET + 241 EAST 175 STREET + 237 EAST 175 STREET + 235 EAST 175 STREET HOLD
- 2028200055+2028200056+2028200057 1517 MORRIS AVENUE + 1515 MORRIS AVENUE + 1513 MORRIS AVENUE PURSUE
- 2028200059+2028200060+2028200061 1509 MORRIS AVENUE + 1507 MORRIS AVENUE + 1505 MORRIS AVENUE PURSUE
- … 11 more

### A4 Bronx verdict priced at its own ceiling (off-market ceiling: no actual price, so the screen passes by construction): 19

- 2023450014 356 WALTON AVENUE PURSUE
- 2023680002 481 EAST 163 STREET PURSUE
- 2023680048 499 EAST 163 STREET PURSUE
- 2024630040 112 EAST 167 STREET HOLD
- 2030170060 1428 EDGEWATER ROAD HOLD
- 2031190037 2136 CROTONA PARKWAY HOLD
- 2032730085 2742 WEBSTER AVENUE HOLD
- 2036270010 STORY AVENUE HOLD
- 2036270036 LAFAYETTE AVENUE HOLD
- 2042350045 3151 WESTCHESTER AVENUE HOLD
- 2046700002 801 EAST GUN HILL ROAD HOLD
- 2022760050+2022760054 541 EAST 149 STREET + 501 EAST 149 STREET PURSUE
- 2029080031+2029080033+2029080034+2029080035+2029080037 1847 WASHINGTON AVENUE + 1837 WASHINGTON AVENUE + 1835 WASHINGTON AVENUE + 1833 WASHINGTON AVENUE + 1827 WASHINGTON AVENUE HOLD
- 2033110144+2033110146+2033110149 253 EAST 204 STREET + 243 EAST 204 STREET + 241 EAST 204 STREET PURSUE
- 2028630030+2028630032+2028630035 14 WEST BURNSIDE AVENUE + 2 WEST BURNSIDE AVENUE + 2021 JEROME AVENUE PURSUE
- 2028140075+2028140077+2028140078+2028140080 286 EAST BURNSIDE AVENUE + 292 EAST BURNSIDE AVENUE + 294 EAST BURNSIDE AVENUE + 1969 RYER AVENUE HOLD
- 2033290045+2033290048+2033290049+2033290050+2033290052+2033290054 3562 JEROME AVENUE + 3566 JEROME AVENUE + 3568 JEROME AVENUE + 3570 JEROME AVENUE + 3578 JEROME AVENUE + 3584 JEROME AVENUE HOLD
- 2028490054+2028490055+2028490056+2028490058+2028490060+2028490061+2028490062 1710 TOWNSEND AVENUE + 1712 TOWNSEND AVENUE + 1714 TOWNSEND AVENUE + 1716 TOWNSEND AVENUE + 1720 TOWNSEND AVENUE + 1722 TOWNSEND AVENUE + 1724 TOWNSEND AVENUE PURSUE
- 2030260047+2030260050+2030260053+2030260055 2477 WEBSTER AVENUE + 2475 WEBSTER AVENUE + 2473 WEBSTER AVENUE + 2469 WEBSTER AVENUE HOLD

### C2 VERIFIED label with no verification record in the repo (no commit hash, no verification file): 2

- Port Chester: "VERIFIED by Muse 2026-12-10 (5 of 5)"
- Peekskill: "verified by Muse in the Dec 12 round"

### C2 town released while its pack status still reads 'awaiting Muse verification': 1

- New Rochelle

### D1 the developer extraction (318 firms, per Muse) is not in the repo, so it is not wired in: 1

- developer index built from DOB filings, ACRIS recordings, owner-of-record rolls and YIMBY; the extraction joins it once committed to the repo

