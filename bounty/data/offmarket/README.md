# Off-market decision briefs

**Data as of:** city snapshot 2026-12-15 (oldest layer 2026-12-06) · ACRIS recordings through 2026-11-30 · rents per rent_schedule.csv vintages printed in block 5

Generated 2026-12-18. 12862 briefs for off-market finder candidates (no ask on file), taken in finder rank order and ranked here by the economics: PURSUE first, then by break-even room over the $200 floor (best of the bank-route recycle and the best market stack), then finder rank. The DOF proxy only selected the rows; it never prices or ranks. 0 errors. Lots already carrying a live brief are skipped; 0 lots whose brief found a real price (our letter, a listing ask, a broker figure) were promoted to the live brief set (promote.txt); duplicate finder rows were briefed once.

Each brief computes our offer on the two lines (Dec 18): opening offers start at $80-$100/BSF of governing floor area and negotiate up toward the ceiling ($125/BSF max, $120/BSF standard: the most payable, not offers); the open / settle / walk ladder comes from the break-evens and never exceeds the $125 ceiling. DOF assessed value does not select, rank or price any row.

- index.csv: every row with verdict, the $125 / $120 ceilings, the opening band, ladder, break-evens, route, lane and blockers
- top/: full briefs for ranks 1-500
- all ranks: GitHub release "offmarket-briefs" (asset offmarket-briefs.tar.gz, batches of 500)

Nothing here feeds a letter until Muse verifies it against its test.
