# Guarded run: full_run (2026-12-26T13:28:39Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T04:53:34Z at code 728bb1c421. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 610,364 bytes, 604 rows -> 649,996 bytes, 621 rows
- RESIZED bounty/inbox/work_queue.csv: 10,246 bytes, 41 rows -> 21,555 bytes, 26 rows
- RESIZED bounty/inbox/zoning.csv: 625,776 bytes, 121 rows -> 633,040 bytes, 121 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 604 -> 621 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
