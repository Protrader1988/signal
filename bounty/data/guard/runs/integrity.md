# Guarded run: integrity (2026-12-19T16:47:10Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T16:04:31Z at code 293383d4. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 103,139 bytes, 192 rows -> 108,485 bytes, 201 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 192 -> 201 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
