# Guarded run: integrity (2026-12-25T20:22:39Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T20:05:35Z at code d03dbbba. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 315,649 bytes, 373 rows -> 361,326 bytes, 417 rows
- RESIZED bounty/inbox/work_queue.csv: 64,214 bytes, 282 rows -> 54,129 bytes, 236 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 373 -> 417 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
