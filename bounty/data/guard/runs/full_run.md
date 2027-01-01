# Guarded run: full_run (2027-01-01T16:48:32Z)

## Input changes since last run (full_run)

Last run: 2027-01-01T01:37:40Z at code 75378d1464. Inputs watched: 859 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/watch_flags.json: 7,578,272 bytes -> 2,491,300 bytes, 90 keys
- RESIZED bounty/inbox/market.csv: 9,302 bytes, 63 rows -> 10,597 bytes, 73 rows
- RESIZED bounty/inbox/market_rents.csv: 2,447 bytes, 27 rows -> 4,000 bytes, 43 rows
- RESIZED bounty/inbox/offmarket.csv: 517,672 bytes, 389 rows -> 537,987 bytes, 400 rows
- RESIZED bounty/inbox/screen.csv: 48,047 bytes, 51 rows -> 49,616 bytes, 52 rows
- RESIZED bounty/inbox/work_queue.csv: 129,719 bytes, 227 rows -> 143,751 bytes, 282 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 776 -> 785 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
