# Guarded run: full_run (2026-12-26T18:23:46Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T18:16:14Z at code 9aa8f977a9. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 674,417 bytes, 635 rows -> 711,554 bytes, 658 rows
- RESIZED bounty/inbox/listings.csv: 62,493 bytes, 96 rows -> 61,086 bytes, 94 rows
- RESIZED bounty/inbox/work_queue.csv: 43,598 bytes, 30 rows -> 17,517 bytes, 14 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 635 -> 658 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
