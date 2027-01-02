# Off-market decision briefs

**Data as of:** city snapshot 2026-12-26 (oldest layer 2026-12-06) · ACRIS recordings through 2026-11-30 · rents per rent_schedule.csv vintages printed in block 5

Generated 2027-01-02. 12852 briefs for off-market finder candidates (no ask on file), taken in finder rank order and ranked here by the economics: PURSUE first, then by break-even room over the $200 floor (best of the bank-route recycle and the best market stack), then finder rank. The DOF proxy only selected the rows; it never prices or ranks. 0 errors. Lots already carrying a live brief are skipped; 0 lots whose brief found a real price (our letter, a listing ask, a broker figure) were promoted to the live brief set (promote.txt); duplicate finder rows were briefed once.

Each brief prints the offer ladder (Nikko, Jan 2, 2027; no ceiling): what each offer from $80 to $150/BSF of governing floor area means in dollars; the offer range is $80-$120/BSF and $150/BSF is the screen line; the open / settle / walk comes from the break-evens and never exceeds the $120/BSF top of the offer range. DOF assessed value does not select, rank or price any row.

- index.csv: every row with verdict, the offer ladder ($80-$150/BSF in dollars), open / settle / walk, break-evens, route, lane and blockers
- top/: full briefs for ranks 1-500
- all ranks: GitHub release "offmarket-briefs" (asset offmarket-briefs.tar.gz, batches of 500)

Nothing here feeds a letter until Muse verifies it against its test.
