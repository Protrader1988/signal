# Legitimacy audit

Run on the rebuilt Finder data (TOTAL: 292 PASS / 2 FAIL (counted from the lines above; code 98e2050, ). Nikko's standing rule, Dec 13: the whole system has to be legit, not a front that looks good over hollow data.

## Checks

- PASS: LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (White Plains 361, Mount Vernon 121, New Rochelle 576, Yonkers 2857, Peekskill 12, Port Chester 1)
- PASS: LA2 developers: the best-known names return their real records, sampled records re-found in the source files: LUMAJ: 35 names, 248 records (DOB filing (Bronx) 187; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 16; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 16; Owner of record (NYS 2025 roll, Yonkers) 12; Owner of record (MapPLUTO, Bronx) 11; Sub / team extraction (Muse, DOB records, Dec 12): GC 3; Sub / team extraction (Muse, DOB records, Dec 12): other trade 2; Owner of record (NYS 2025 roll, White Plains) 1); 6 of 6 sampled records re-found in source | TINAJ: 20 names, 52 records (DOB filing (Bronx) 30; Owner of record (NYS 2025 roll, Yonkers) 8; Owner of record (MapPLUTO, Bronx) 5; Sub / team extraction (Muse, DOB records, Dec 12): other trade 5; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 2; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 1; Owner of record (NYS 2025 roll, New Rochelle) 1); 6 of 6 sampled records re-found in source | RROKU: 7 names, 11 records (Owner of record (MapPLUTO, Bronx) 5; DOB filing (Bronx) 3; Owner of record (NYS 2025 roll, Yonkers) 3); 6 of 6 sampled records re-found in source | WESTORCHARD: 1 names, 276 records (DOB filing (Bronx) 256; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 10; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 10); 6 of 6 sampled records re-found in source
- PASS: LA3 prices: all 270 town acquisitions trace to their market source, a recorded arm's-length whole-parcel sale row or a listing ask (same price and date: 2 asks), and their $/BSF recomputes
- PASS: LA4 Bronx verdicts rest only on market prices (Nikko's ruling, Dec 13): price bases {'NO': 70, 'ask': 31, 'broker-confirmed': 2}; verdicts on the lot's own ceiling 0, on an offer letter 0; 70 lots NO ACTUAL PRICE with ceiling math only, no screen, no price
- PASS: LA5 gates: 1 READ labels each point at a logged session in live_map_reads.json; 24 NOT READ have none
- PASS: LA6 towns: every lot sits in a district its town's own code ledger reads and cites
- PASS: LB sample traced end to end: 61 lots (White Plains 12, Mount Vernon 12, New Rochelle 12, Yonkers 12, Peekskill 12, Port Chester 1); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on 61 (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)
- PASS: LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)
- PASS: LM-1 White Plains Envelope tab: governing rule and district basis present on 361 of 361 lots (was empty on all 361: the builder read the wrong column)
- PASS: LM-2 Bronx records: lot size missing 0, class missing 0, district not a real zoning district 0 of 103 (now read from MapPLUTO per BBL, summed or joined for assemblies)
- PASS: LM-3 lots with no address or owner: 6 flagged 'searchable by print key only' with the reason (Mount Vernon); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged
- PASS: LM-4 build stamp reads the committed acceptance aggregate: "TOTAL: 292 PASS / 2 FAIL (counted from the lines above; code" (was '== ui_test.py': it read the last line of a file still being written)
- PASS: LM-5 Decide says plainly: "Bronx: 0 of 13 PURSUE lots can be decided today. All of them still need a live map read. The only lot read live so far (1720 BOONE AVENUE) is HOLD."
- PASS: LN no-blanks gate: every field of all 4031 lots is populated from its source, or is a named open item with its route (12 MISSING items, each with a route); blanks or placeholders: 0
- PASS: LD developer extraction wired into the index: 2 files (inbox/sub-extraction-2026-12-12/team.csv, inbox/sub-extraction-2026-12-12/projects.csv); 1,799 index records from it; 306 of 306 named firms / persons in the team file searchable

## Defects by name (count, then instances)

### D2 extraction row carries a placeholder name ('NA' / 'N/A'): kept out of the index, needs the real owner: 59

- team.csv job 200874991 1928 HOLLAND AVENUE
- team.csv job 200907947 2468 GLEBE AVENUE
- team.csv job 200907956 2470 GLEBE AVENUE
- team.csv job 200907965 2470A GLEBE AVENUE
- team.csv job 200934686 1942 FOWLER AVENUE
- team.csv job 200936853 1732 VAN BUREN STREET
- team.csv job 200949073 1940 FOWLER AVENUE
- team.csv job 200949082 1938 FOWLER AVENUE
- team.csv job 200949162 2552 MATTHEWS AVENUE
- team.csv job 200949199 1561 ZEREGA AVENUE
- team.csv job 200949215 1559 ZEREGA AVENUE
- team.csv job 200970262 1732 VAN BUREN STREET
- team.csv job 200991819 2355 POWELL AVENUE
- team.csv job 201050904 1815 PAULDING AVENUE
- team.csv job 201073140 505 TAYLOR AVENUE
- team.csv job 201098819 780 WARING AVENUE
- team.csv job 201104893 2735 MORGAN AVENUE
- team.csv job 201128216 1728 MELVILLE STREET
- team.csv job 210001923 624 BAKER AVENUE
- team.csv job 210075979 620 MEAD STREET
- team.csv job 210075988 618 MEAD STREET
- team.csv job 220022696 2344 QUIMBY AVENUE
- team.csv job 220052939 156 MORTON PLACE
- team.csv job 220173336 3527 BRUCKNER BLVD
- team.csv job 220173345 3529 BRUCKNER BLVD
- team.csv job 220402026 2760 DECATUR AVENUE
- team.csv job 220682688 1916 LONGFELLOW AVE
- team.csv job 220734276 2040 MCGRAW AVENUE
- team.csv job 240292795 637 EAST 223 STREET
- team.csv job X00481378 + BIS 240299431 2001 CRESTON AVENUE
- projects.csv job 200949215 1559 ZEREGA AVENUE
- projects.csv job 220052939 156 MORTON PLACE
- projects.csv job 200949199 1561 ZEREGA AVENUE
- projects.csv job 201128216 1728 MELVILLE STREET
- projects.csv job 200936853 1732 VAN BUREN STREET
- projects.csv job 200970262 1732 VAN BUREN STREET
- projects.csv job 220682688 1916 LONGFELLOW AVE
- projects.csv job 200874991 1928 HOLLAND AVENUE
- projects.csv job 220734276 2040 MCGRAW AVENUE
- projects.csv job 200991819 2355 POWELL AVENUE
- … 19 more

