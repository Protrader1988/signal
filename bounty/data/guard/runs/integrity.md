# Guarded run: integrity (2026-12-22T04:44:14Z)

## Input changes since last run (integrity)

Last run: 2026-12-21T20:28:19Z at code b134ea7e. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 230,413 bytes, 417 rows -> 240,314 bytes, 428 rows
- RESIZED bounty/inbox/listings.csv: 54,799 bytes, 92 rows -> 57,582 bytes, 95 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 417 -> 428 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
