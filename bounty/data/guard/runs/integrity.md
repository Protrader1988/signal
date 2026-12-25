# Guarded run: integrity (2026-12-25T18:20:36Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T18:15:52Z at code 11143b7f. Inputs watched: 722 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/work_queue.csv: 77,923 bytes, 349 rows -> 78,914 bytes, 350 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
