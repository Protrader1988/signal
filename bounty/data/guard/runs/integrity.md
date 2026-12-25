# Guarded run: integrity (2026-12-25T19:00:05Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T18:20:36Z at code 6bd5f23b. Inputs watched: 722 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 250,359 bytes, 311 rows -> 260,376 bytes, 321 rows
- RESIZED bounty/inbox/work_queue.csv: 78,914 bytes, 350 rows -> 76,340 bytes, 340 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 311 -> 321 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
