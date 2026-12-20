# Guarded run: full_run (2026-12-20T11:48:59Z)

## Input changes since last run (full_run)

Last run: 2026-12-19T18:47:43Z at code 50734f52b. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 186,109 bytes, 354 rows -> 206,431 bytes, 379 rows
- RESIZED bounty/inbox/listings.csv: 52,770 bytes, 90 rows -> 54,711 bytes, 92 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 354 -> 379 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
