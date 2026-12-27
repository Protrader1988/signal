# Guarded run: integrity (2026-12-27T04:21:54Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T00:51:34Z at code d1f5a49a. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 6,681 bytes, 36 rows -> 7,470 bytes, 36 rows
- RESIZED bounty/inbox/work_queue.csv: 20,256 bytes, 15 rows -> 20,916 bytes, 16 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
