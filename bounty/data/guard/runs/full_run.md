# Guarded run: full_run (2027-01-02T19:05:24Z)

## Input changes since last run (full_run)

Last run: 2027-01-02T15:36:21Z at code c403e4bd71. Inputs watched: 860 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/work_queue.csv: 147,447 bytes, 291 rows -> 155,029 bytes, 314 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
