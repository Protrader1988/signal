# Guarded run: full_run (2026-12-22T04:57:34Z)

## Input changes since last run (full_run)

Last run: 2026-12-21T21:46:26Z at code 6c313a4e2. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 230,413 bytes, 417 rows -> 252,560 bytes, 449 rows
- RESIZED bounty/inbox/listings.csv: 54,799 bytes, 92 rows -> 58,370 bytes, 95 rows
- RESIZED bounty/inbox/offmarket.csv: 359,733 bytes, 295 rows -> 375,042 bytes, 305 rows
- RESIZED bounty/inbox/zoning.csv: 588,626 bytes, 115 rows -> 599,238 bytes, 117 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 417 -> 449 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
