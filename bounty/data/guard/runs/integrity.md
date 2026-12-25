# Guarded run: integrity (2026-12-25T20:49:46Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T20:40:02Z at code 8db7cf73. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 374,452 bytes, 420 rows -> 395,623 bytes, 468 rows
- RESIZED bounty/inbox/work_queue.csv: 56,892 bytes, 232 rows -> 44,957 bytes, 181 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 420 -> 468 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
