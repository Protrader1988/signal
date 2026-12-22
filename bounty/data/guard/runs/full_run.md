# Guarded run: full_run (2026-12-22T16:19:53Z)

## Input changes since last run (full_run)

Last run: 2026-12-22T13:01:25Z at code 0bfb60b08. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/offmarket/index.csv: 6,338,887 bytes, 12,855 rows -> 6,528,564 bytes, 12,852 rows
- RESIZED bounty/data/offmarket/promote.txt: 66 bytes -> 0 bytes
- RESIZED bounty/inbox/offmarket.csv: 375,062 bytes, 305 rows -> 385,538 bytes, 311 rows
- RESIZED bounty/inbox/zoning.csv: 599,239 bytes, 117 rows -> 612,300 bytes, 119 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
