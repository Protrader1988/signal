# Guarded run: full_run (2026-12-25T19:26:33Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T17:35:40Z at code dfdb13e3de. Inputs watched: 852 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/coverage-audit-2026-12-25-staged.csv (55,998 bytes, 102 rows)
- RESIZED bounty/inbox/evaluated.csv: 250,359 bytes, 311 rows -> 275,789 bytes, 333 rows
- RESIZED bounty/inbox/work_queue.csv: 67,604 bytes, 319 rows -> 73,987 bytes, 327 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 311 -> 333 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
