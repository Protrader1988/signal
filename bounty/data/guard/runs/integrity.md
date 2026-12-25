# Guarded run: integrity (2026-12-25T20:32:05Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T20:27:53Z at code 5d841562. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 363,358 bytes, 417 rows -> 370,627 bytes, 420 rows
- RESIZED bounty/inbox/work_queue.csv: 58,767 bytes, 235 rows -> 56,892 bytes, 232 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 417 -> 420 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
