# Guarded run: integrity (2026-12-27T05:36:28Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T05:23:47Z at code 64bf306f. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 716,297 bytes, 658 rows -> 724,382 bytes, 662 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 658 -> 662 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
