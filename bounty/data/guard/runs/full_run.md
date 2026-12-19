# Guarded run: full_run (2026-12-19T16:55:05Z)

## Input changes since last run (full_run)

Last run: 2026-12-19T15:39:28Z at code 9b572ae8c. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 103,139 bytes, 192 rows -> 108,485 bytes, 201 rows
- RESIZED bounty/inbox/listings.csv: 50,422 bytes, 85 rows -> 51,225 bytes, 86 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 192 -> 201 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
