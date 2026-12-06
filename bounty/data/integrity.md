# BOUNTY integrity — 2026-12-06T22:10:30Z

**CONFLICTS**: 22 named conflicts
ACRIS Open Data good through 2026-10-31. Snapshot manifest updated 2026-12-06T17:30:46Z.

## board (9)
- **board_export.csv** line 10 · 4638 White Plains Rd: board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 11 · 4638 White Plains Rd (Rank 2, Bronx B1): board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 75 · 2210 + 2212 Aqueduct Ave East (pair): board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 76 · 1505 / 1507 / 1515 Morris Ave (lots and trio): board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 130 · 4638 White Plains Rd: both file gaps closed in the deal's favor: board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 132 · 28 parcels: wide street upside the file had not counted: board row does not resolve to a Bronx BBL (exact or DOF-range address match) → add the BBL to the board row
- **board_export.csv** line 164 · 2116 Crotona Ave: envelope dead as computed · BBL 2030960051: board reads KILLED; status.csv has no row for this BBL → add the status to status.csv with its evidence
- **board_export.csv** line 165 · 716-722 E 181 St: envelope dead as computed · BBL 2030960056: board reads KILLED; status.csv has no row for this BBL → add the status to status.csv with its evidence
- **board_export.csv** line 168 · 1925 Grand Concourse · BBL 2028080021: board reads KILLED, status.csv reads SOLD → reconcile in the Space

## church (1)
- **zoning.csv** line 46 · 690-698 E 166th St · BBL 2026400024: church-owned or religious-use lot (owner THE BOARD OF MANAGERS OF THE DIOCESAN MI SSIONARY A, class M1) filed as a target: CHURCH-HELD → hold out of targets unless buildability AND availability are verified in church_cleared.csv

## duplicate (2)
- **zoning.csv** line 44 · 1074 University Ave · BBL 2025260048: BBL 2025260048 appears on lines 42 and 44 → merge the rows or mark one superseded
- **zoning.csv** line 70 · 1331-1343 Intervale Ave · BBL 2029650225: BBL 2029650225 appears on lines 39 and 70 → merge the rows or mark one superseded

## sale-price (8)
- **comps.csv** line 4 · 2302 Andrews Avenue North · BBL 2032180022: sale 2026-11-10 is after ACRIS Open Data good-through 2026-10-31: UNVERIFIABLE until published
- **comps.csv** line 5 · 1077 Intervale Avenue · BBL 2027000048: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 16 · 721 Saint Ouen Street · BBL 2051130011: no ACRIS deed within 120 days of 2026-10-30 (last deed 2002-03-08) → verify the sale or drop the comp
- **comps.csv** line 18 · 3022 Cruger Avenue · BBL 2045690011: sale 2026-11-18 is after ACRIS Open Data good-through 2026-10-31: UNVERIFIABLE until published
- **comps.csv** line 19 · 2449 Grand Avenue · BBL 2032130040: BBL not in the ACRIS snapshot yet (added next weekly refresh)
- **comps.csv** line 20 · 2923 Bruckner Boulevard · BBL 2053090047: sale 2026-11-23 is after ACRIS Open Data good-through 2026-10-31: UNVERIFIABLE until published
- **comps.csv** line 24 · 2795 Morris Avenue · BBL 2033180049: sale 2026-11-17 is after ACRIS Open Data good-through 2026-10-31: UNVERIFIABLE until published
- **comps.csv** line 25 · 457 Willis Avenue · BBL 2023070016: BBL not in the ACRIS snapshot yet (added next weekly refresh)

## status (2)
- **board_export.csv** line 168 · 1925 Grand Concourse · BBL 2028080021: ledger says SOLD (2026-10-21) but board_export.csv line 168 still carries it as CLOSED. NY ATTORNEY GENERAL APPROVAL DATED APRIL 22, 2026 (OAG NO. NYC-2026-911) AUTHORIZED NEW COVENANT FAITH AND MIRACLE ARENA, INC. TO SELL BLOCK 2808 LOT 21 TO 1925 GRAND CONCOURSE NY LLC FOR $8,250,000, AND REALTY.COM NOW READS THE PROPERTY CLOSED, NO LONGER ON THE MARKET. IT HAD BEEN CARRIED AS PENDING SINCE JAN 2026 AT A $7,500,000 LIST. → mark SOLD in board_export.csv (or remove from targets)
- **status.csv** line 5 · 2917 Bruckner Boulevard · BBL 2053090050: CONFLICTED: Two reads, unresolved. (1) Muse December 5 gate: sale recorded Oct 28, 2026 at $1,600,000. (2) Claude ACRIS pull: NYC Open Data ACRIS Real Property Legals / Master / Parties (8h5j-fqxa, bnx9-e6tj, 636b-3b5g), full document history for BBL 2053090050, extracted → Muse to settle at deed level

