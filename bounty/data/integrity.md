# BOUNTY integrity — 2026-12-24T12:53:28Z

**CONFLICTS**: 92 named conflicts
ACRIS Open Data good through 2026-11-30. Snapshot manifest updated 2026-12-15T12:25:07Z.

## board (3)
- **board_export.csv** line 10 · 4638 White Plains Rd · BBL 2050870055: matched by alias only (geometry: the 4,388 SF lot, R7D + C2-4, MIH area (Options 1 and 2), on the 4626-4640 White Plains Rd blockface (block 5087); PLUTO addresses it 4636 White Plains Road); BBL not confirmed → confirm the BBL on the next verification pass
- **board_export.csv** line 11 · 4638 White Plains Rd (Rank 2, Bronx B1) · BBL 2050870055: matched by alias only (geometry: the 4,388 SF lot, R7D + C2-4, MIH area (Options 1 and 2), on the 4626-4640 White Plains Rd blockface (block 5087); PLUTO addresses it 4636 White Plains Road); BBL not confirmed → confirm the BBL on the next verification pass
- **board_export.csv** line 130 · 4638 White Plains Rd: both file gaps closed in the deal's favor · BBL 2050870055: matched by alias only (geometry: the 4,388 SF lot, R7D + C2-4, MIH area (Options 1 and 2), on the 4626-4640 White Plains Rd blockface (block 5087); PLUTO addresses it 4636 White Plains Road); BBL not confirmed → confirm the BBL on the next verification pass

## church (4)
- **listings.csv** line 77 · 690 & 698 E 166th St · BBL 2026400024: church-owned or religious-use lot (owner THE BOARD OF MANAGERS OF THE DIOCESAN MI SSIONARY A, class M1) filed as a target: CHURCH-HELD → hold out of targets unless buildability AND availability are verified in church_cleared.csv
- **screen.csv** line 34 · 690 & 698 E 166th St · BBL 2026400024: church-owned or religious-use lot (owner THE BOARD OF MANAGERS OF THE DIOCESAN MI SSIONARY A, class M1) filed as a target: CHURCH-HELD → hold out of targets unless buildability AND availability are verified in church_cleared.csv
- **underwriting.csv** line 57 · 690-698 E 166th St · BBL 2026400024: church-owned or religious-use lot (owner THE BOARD OF MANAGERS OF THE DIOCESAN MI SSIONARY A, class M1) filed as a target: CHURCH-HELD → hold out of targets unless buildability AND availability are verified in church_cleared.csv
- **zoning.csv** line 44 · 690-698 E 166th St · BBL 2026400024: church-owned or religious-use lot (owner THE BOARD OF MANAGERS OF THE DIOCESAN MI SSIONARY A, class M1) filed as a target: CHURCH-HELD → hold out of targets unless buildability AND availability are verified in church_cleared.csv

## duplicate (2)
- **offmarket.csv** line 235 · 1240 Edward L Grant Highway · BBL 2028710002: BBL 2028710002 appears on lines 203 and 235 → merge the rows or mark one superseded
- **offmarket.csv** line 254 · 2968 3 Avenue · BBL 2023620150: BBL 2023620150 appears on lines 25 and 254 → merge the rows or mark one superseded

## sale-price (9)
- **comps.csv** line 4 · 2302 Andrews Avenue North · BBL 2032180022: no ACRIS deed within 120 days of 2026-11-10 (last deed 2022-11-10) → verify the sale or drop the comp
- **comps.csv** line 5 · 1077 Intervale Avenue · BBL 2027000048: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 18 · 3022 Cruger Avenue · BBL 2045690011: no ACRIS deed within 120 days of 2026-11-18 (last deed 2026-07-17) → verify the sale or drop the comp
- **comps.csv** line 19 · 2449 Grand Avenue · BBL 2032130040: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 24 · 2795 Morris Avenue · BBL 2033180049: no ACRIS deed within 120 days of 2026-11-17 (last deed 2006-07-21) → verify the sale or drop the comp
- **comps.csv** line 25 · 457 Willis Avenue · BBL 2023070016: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 27 · 2789 Morris Avenue · BBL 2033180051: no ACRIS deed within 120 days of 2026-11-17 (last deed 2016-09-27) → verify the sale or drop the comp
- **comps.csv** line 32 · 3431A E. Tremont Avenue · BBL 2054190113: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 37 · 1814 Palisade Place · BBL 2028770552: BBL not in the ACRIS snapshot yet (added next weekly refresh)

## schema (10)
- **evaluated.csv** line 203: blank line at line 203 → delete the blank line
- **listings.csv** line 72: blank line at line 72 → delete the blank line
- **listings.csv** line 74: blank line at line 74 → delete the blank line
- **listings.csv** line 87: blank line at line 87 → delete the blank line
- **market.csv** line 42: blank line at line 42 → delete the blank line
- **offmarket.csv** line 278: blank line at line 278 → delete the blank line
- **pipeline.csv** line 35: line 35 has 9 fields, header has 8 → quote any value containing a comma
- **pipeline.csv** line 36: line 36 has 9 fields, header has 8 → quote any value containing a comma
- **pipeline.csv** line 37: line 37 has 9 fields, header has 8 → quote any value containing a comma
- **screen.csv**: expected columns missing: price_per_potential_unit, comp_price_per_unit_median, discount_vs_comps_pct, score → restore the columns (downstream readers use them)

## snapshot (2)
- **manifest.json**: acris_master is 9 days old (cadence 7) → snapshot refresh is failing
- **manifest.json**: dob is 10 days old (cadence 7) → snapshot refresh is failing

## stale (59)
- **listings.csv** line 2 · 1815 Schieffelin Ave: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 3 · 1716 Barnes Ave: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 4 · 1831 Paulding Avenue: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 5 · 2468 St Raymonds Avenue: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 6 · 129 E 233rd Street: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 7 · 524 N Terrace Avenue: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 8 · 652-654 Noble Ave: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 9 · 111 Calhoun Pl: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 10 · 203-205 Lenox Ave: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 11 · 556 Westside Ave: status unstated not re-checked since 2026-11-21 (33 days) → re-check listing status
- **listings.csv** line 12 · 145 Beverly Rd: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 13 · 89 Neptune Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 14 · 753 Den Rd: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 15 · 3729 Paulding Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 16 · 182-184 Lincoln Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 17 · 1001 Summit Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 18 · 1730 Hunt Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 19 · 1074 University Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 20 · 4165 Laconia Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 21 · 1148 E 211th St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 22 · 113 Old Bay St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 23 · 120 Smith St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 24 · 931 2nd St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 25 · 298 Bleloch Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 26 · 806 Bay St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 27 · 527 Union Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 28 · 26 Pratt St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 29 · 83 Horton Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 30 · 1 Bayview Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 31 · 17 3rd St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 32 · 59 Crescent Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 33 · 1 Lemke Pl: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 34 · 292 5th Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 35 · 27 High St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 36 · 73 Melrose Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 37 · 6029 Huxley Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 38 · 2808 Palisade Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 39 · 528 Undercliff Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 40 · 107 Old Palisade Rd: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 41 · 408 E 154th St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 42 · 757 Warburton Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 43 · 143 Oliver Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 44 · 127 Downing St: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status
- **listings.csv** line 45 · 2889 Zulette Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 46 · 1865 Barnes Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 47 · 2819 Roebling Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 48 · 127 Park Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 49 · 526 N Terrace Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 50 · 32 Terrace Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 51 · 187 Old Mamaroneck Rd: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 52 · 1347-1351 Intervale Ave (3-lot package: 1347, 1349, 1351): status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 53 · 1720 Boone Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 54 · 458 Southern Boulevard: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 55 · 1767 Topping Avenue: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 56 · 4638 White Plains Rd: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 57 · 675 East 223rd Street: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 58 · 2769 Reservoir Ave: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 59 · 742 East 214th Street: status unstated not re-checked since 2026-11-23 (31 days) → re-check listing status
- **listings.csv** line 62 · 1331-1343 Intervale Ave: status unstated not re-checked since 2026-11-22 (32 days) → re-check listing status

## status (3)
- **evaluated.csv** line 157 · 2800 Webster Avenue · BBL 2032730109: ledger says SOLD (2026-06-11) but evaluated.csv line 157 still carries it → mark SOLD in evaluated.csv (or remove from targets)
- **status.csv** line 5 · 2917 Bruckner Boulevard · BBL 2053090050: CONFLICTED: Two reads, unresolved. (1) Muse December 5 gate: sale recorded Oct 28, 2026 at $1,600,000. (2) Claude ACRIS pull: NYC Open Data ACRIS Real Property Legals / Master / Parties (8h5j-fqxa, bnx9-e6tj, 636b-3b5g), full document history for BBL 2053090050, extracted → Muse to settle at deed level
- **evaluated.csv** line 197 · 3817 Bailey Ave · BBL 2032710079: ledger says UNDER CONTRACT (date ?) but evaluated.csv line 197 still carries it → mark UNDER CONTRACT in evaluated.csv (or remove from targets)

## accepted exceptions (4, not conflicts)
- board_export.csv line 129: Holland Ave Lot 78: the title cloud does not exist: verdict/group row, exempt from the BBL check (Muse 2026-12-06 §6.5)
- board_export.csv line 131: All 28 R6 parcels: envelopes restated (2.43 was wrong): verdict/group row, exempt from the BBL check (Muse 2026-12-06 §6.5)
- board_export.csv line 132: 28 parcels: wide street upside the file had not counted: verdict/group row, exempt from the BBL check (Muse 2026-12-06 §6.5)
- board_export.csv line 133: Bronx flagged addresses: 6 of 8 closed owner direct: verdict/group row, exempt from the BBL check (Muse 2026-12-06 §6.5)

