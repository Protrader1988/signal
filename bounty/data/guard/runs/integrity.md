# Guarded run: integrity (2026-12-25T20:03:58Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T19:54:26Z at code c3563eda. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 309,141 bytes, 368 rows -> 316,007 bytes, 373 rows
- RESIZED bounty/inbox/work_queue.csv: 65,087 bytes, 287 rows -> 64,214 bytes, 282 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 368 -> 373 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
