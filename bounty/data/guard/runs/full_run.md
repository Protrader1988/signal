# Guarded run: full_run (2026-12-20T17:56:20Z)

## Input changes since last run (full_run)

Last run: 2026-12-20T15:42:40Z at code 9027d6109. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/offmarket/promote.txt: 0 bytes -> 66 bytes
- RESIZED bounty/inbox/evaluated.csv: 222,887 bytes, 412 rows -> 225,775 bytes, 416 rows
- RESIZED bounty/inbox/listings.csv: 54,718 bytes, 92 rows -> 55,799 bytes, 93 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 412 -> 416 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
