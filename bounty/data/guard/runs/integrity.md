# Guarded run: integrity (2026-12-25T21:05:31Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T21:04:34Z at code 70fde065. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 395,438 bytes, 466 rows -> 431,311 bytes, 487 rows
- RESIZED bounty/inbox/work_queue.csv: 44,957 bytes, 181 rows -> 37,469 bytes, 160 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 466 -> 487 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
