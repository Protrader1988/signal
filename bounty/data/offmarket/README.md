# Off-market decision briefs

**Data as of:** city snapshot 2026-12-07 (oldest layer 2026-12-06) · ACRIS recordings through 2026-10-31 · rents per rent_schedule.csv vintages printed in block 5

Generated 2026-12-08. 8507 briefs for finder candidates whose only price is the DOF market-value proxy and that pass the $120/BSF screen on it, ranked by the economics: PURSUE first, then by break-even room over the $200 floor (best of the bank-route recycle and the best market stack), then finder rank. The DOF proxy only selected the rows; it never prices or ranks. 0 errors. Lots already carrying a live brief are skipped; 0 lots whose brief found a real price (our letter, a listing ask, a broker figure) were promoted to the live brief set (promote.txt); duplicate finder rows were briefed once.

Each brief computes our offer. The ceiling is $120/BSF of governing floor area, and the open / settle / walk ladder comes from the break-evens. The DOF proxy is the filter that selected the row, never a price basis.

- index.csv: every row with verdict, ceiling, ladder, break-evens, route, lane and blockers
- top/: full briefs for ranks 1-500
- all ranks: GitHub release "offmarket-briefs" (asset offmarket-briefs.tar.gz, batches of 500)

Nothing here feeds a letter until Muse verifies it against its test.
