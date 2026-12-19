# Guarded run: integrity (2026-12-19T13:43:45Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T13:40:37Z at code a5abc1fa. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 98,029 bytes, 182 rows -> 103,139 bytes, 192 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 182 -> 192 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
