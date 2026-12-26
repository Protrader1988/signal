# Guarded run: integrity (2026-12-26T21:58:36Z)

## Input changes since last run (integrity)

Last run: 2026-12-26T21:52:50Z at code b7e6080c. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/work_queue.csv: 17,517 bytes, 14 rows -> 20,256 bytes, 15 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
