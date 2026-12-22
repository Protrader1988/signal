# Guarded run: full_run (2026-12-22T04:51:21Z)

## Input changes since last run (full_run)

Last run: 2026-12-21T21:46:26Z at code 6c313a4e2. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 230,413 bytes, 417 rows -> 240,314 bytes, 428 rows
- RESIZED bounty/inbox/listings.csv: 54,799 bytes, 92 rows -> 58,370 bytes, 95 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 417 -> 428 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
