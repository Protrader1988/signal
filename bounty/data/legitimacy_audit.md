# Legitimacy audit

Run on the rebuilt Finder data (TOTAL: 291 PASS / 3 FAIL (counted from the lines above; code b63f2e6, ). Nikko's standing rule, Dec 13: the whole system has to be legit, not a front that looks good over hollow data.

## Checks

- PASS: LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (White Plains 361, Mount Vernon 121, New Rochelle 576, Yonkers 2857, Peekskill 12, Port Chester 1)
- PASS: LA2 developers: the best-known names return their real records, sampled records re-found in the source files: LUMAJ: 34 names, 211 records (DOB filing (Bronx) 187; Owner of record (NYS 2025 roll, Yonkers) 12; Owner of record (MapPLUTO, Bronx) 11; Owner of record (NYS 2025 roll, White Plains) 1); 6 of 6 sampled records re-found in source | TINAJ: 20 names, 44 records (DOB filing (Bronx) 30; Owner of record (NYS 2025 roll, Yonkers) 8; Owner of record (MapPLUTO, Bronx) 5; Owner of record (NYS 2025 roll, New Rochelle) 1); 6 of 6 sampled records re-found in source | RROKU: 7 names, 11 records (Owner of record (MapPLUTO, Bronx) 5; DOB filing (Bronx) 3; Owner of record (NYS 2025 roll, Yonkers) 3); 6 of 6 sampled records re-found in source | WESTORCHARD: 1 names, 256 records (DOB filing (Bronx) 256); 6 of 6 sampled records re-found in source
- PASS: LA3 prices: all 268 town acquisitions trace to a recorded arm's-length whole-parcel sale row (same price and date) and their $/BSF recomputes
- PASS: LA4 Bronx verdicts rest only on market prices (Nikko's ruling, Dec 13): price bases {'NO': 70, 'ask': 31, 'broker-confirmed': 2}; verdicts on the lot's own ceiling 0, on an offer letter 0; 70 lots NO ACTUAL PRICE with ceiling math only, no screen, no price
- PASS: LA5 gates: 1 READ labels each point at a logged session in live_map_reads.json; 24 NOT READ have none
- PASS: LA6 towns: every lot sits in a district its town's own code ledger reads and cites
- PASS: LB sample traced end to end: 61 lots (White Plains 12, Mount Vernon 12, New Rochelle 12, Yonkers 12, Peekskill 12, Port Chester 1); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on 61 (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)
- FAIL: LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)
- PASS: LM-1 White Plains Envelope tab: governing rule and district basis present on 361 of 361 lots (was empty on all 361: the builder read the wrong column)
- PASS: LM-2 Bronx records: lot size missing 0, class missing 0, district not a real zoning district 0 of 103 (now read from MapPLUTO per BBL, summed or joined for assemblies)
- PASS: LM-3 lots with no address or owner: 6 flagged 'searchable by print key only' with the reason (Mount Vernon); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged
- PASS: LM-4 build stamp reads the committed acceptance aggregate: "TOTAL: 291 PASS / 3 FAIL (counted from the lines above; code" (was '== ui_test.py': it read the last line of a file still being written)
- PASS: LM-5 Decide says plainly: "Bronx: 0 of 13 PURSUE lots can be decided today. All of them still need a live map read. The only lot read live so far (1720 BOONE AVENUE) is HOLD."
- PASS: LN no-blanks gate: every field of all 4031 lots is populated from its source, or is a named open item with its route (12 MISSING items, each with a route); blanks or placeholders: 0
- FAIL: LD developer extraction (318 firms, per Muse) present in the repo and wired into the index: NOT IN THE REPO (route: Muse commits it to bounty/inbox/; the index joins it on the next build)

## Defects by name (count, then instances)

### C2 VERIFIED label with no verification record in the repo (no commit hash, no verification file): 2

- Port Chester: "VERIFIED by Muse 2026-12-10 (5 of 5)"
- Peekskill: "verified by Muse in the Dec 12 round"

### C2 town released while its pack status still reads 'awaiting Muse verification': 1

- New Rochelle

### D1 the developer extraction (318 firms, per Muse) is not in the repo, so it is not wired in: 1

- developer index built from DOB filings, ACRIS recordings, owner-of-record rolls and YIMBY; the extraction joins it once committed to the repo

