# Guarded run: integrity (2026-12-25T19:01:46Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T19:00:05Z at code ff58fea3. Inputs watched: 722 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 260,376 bytes, 321 rows -> 275,903 bytes, 333 rows
- RESIZED bounty/inbox/work_queue.csv: 76,340 bytes, 340 rows -> 73,987 bytes, 327 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 321 -> 333 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
