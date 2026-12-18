# Legitimacy audit

Run on the rebuilt Finder data (TOTAL: 778 PASS / 2 FAIL (counted from the lines above; code a0fc79ebe). Nikko's standing rule, Dec 13: the whole system has to be legit, not a front that looks good over hollow data.

## Checks

- PASS: LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (White Plains 361, Mount Vernon 121, New Rochelle 576, Yonkers 3040, Peekskill 12, Port Chester 568)
- PASS: LA2 developers: the best-known names return their real records, sampled records re-found in the source files: LUMAJ: 35 names, 295 records (DOB filing (Bronx) 187; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 40; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 39; Owner of record (NYS 2025 roll, Yonkers) 12; Owner of record (MapPLUTO, Bronx) 11; Sub / team extraction (Muse, DOB records, Dec 12): GC 3; Sub / team extraction (Muse, DOB records, Dec 12): other trade 2; Owner of record (NYS 2025 roll, White Plains) 1); 6 of 6 sampled records re-found in source | TINAJ: 20 names, 90 records (DOB filing (Bronx) 30; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 21; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 20; Owner of record (NYS 2025 roll, Yonkers) 8; Owner of record (MapPLUTO, Bronx) 5; Sub / team extraction (Muse, DOB records, Dec 12): other trade 5; Owner of record (NYS 2025 roll, New Rochelle) 1); 6 of 6 sampled records re-found in source | RROKU: 7 names, 11 records (Owner of record (MapPLUTO, Bronx) 5; Owner of record (NYS 2025 roll, Yonkers) 3; DOB filing (Bronx) 3); 6 of 6 sampled records re-found in source | WESTORCHARD: 1 names, 276 records (DOB filing (Bronx) 256; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 10; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 10); 6 of 6 sampled records re-found in source
- PASS: LA3 prices: all 1 town acquisitions trace to their market source, a recorded arm's-length whole-parcel sale row or a listing ask (same price and date: 0 asks), and their $/BSF recomputes
- PASS: LA4 Bronx verdicts rest only on market prices (Nikko's ruling, Dec 13): price bases {'NO': 96, 'ask': 44, 'broker-confirmed': 2}; verdicts on the lot's own ceiling 0, on an offer letter 0; 96 lots NO ACTUAL PRICE with ceiling math only, no screen, no price
- PASS: LA5 gates: 1 READ labels each point at a logged session in live_map_reads.json; 45 NOT READ have none
- PASS: LA6 towns: every lot sits in a district its town's own code ledger reads and cites
- PASS: LB sample traced end to end: 72 lots (White Plains 12, Mount Vernon 12, New Rochelle 12, Yonkers 12, Peekskill 12, Port Chester 12); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on 72 (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)
- PASS: LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)
- PASS: LM-1 White Plains Envelope tab: governing rule and district basis present on 361 of 361 lots (was empty on all 361: the builder read the wrong column)
- PASS: LM-2 Bronx records: lot size missing 0, class missing 0, district not a real zoning district 0 of 142 (now read from MapPLUTO per BBL, summed or joined for assemblies)
- PASS: LM-3 lots with no address or owner: 2619 flagged 'searchable by print key only' with the reason (Bridgeport, Bronxville, Clifton, Edgewater, Fort Lee, Greenwich, Hoboken, Jersey City, Larchmont, Mamaroneck, Montclair, Mount Kisco, Mount Vernon, Newark, North Castle, Norwalk, Ossining, Rye, Scarsdale, Stamford, Weehawken, Yorktown); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged
- PASS: LM-4 build stamp reads the committed acceptance aggregate: "TOTAL: 778 PASS / 2 FAIL (counted from the lines above; code" (was '== ui_test.py': it read the last line of a file still being written)
- PASS: LM-5 Decide says plainly: "Bronx: 0 of 13 PURSUE lots can be decided today. All of them still need a live map read. The only lot read live so far (1720 BOONE AVENUE) is PASS."
- PASS: LN no-blanks gate: every field of all 17800 lots is populated from its source, or is a named open item with its route (2737 MISSING items, each with a route); blanks or placeholders: 0
- PASS: LD developer extraction wired into the index: 2 files (inbox/sub-extraction-2026-12-12/team.csv, inbox/sub-extraction-2026-12-12/projects.csv); 1,894 index records from it; 313 of 313 named firms / persons in the team file searchable

## Defects by name (count, then instances)

None.
