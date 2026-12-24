# Guarded run: integrity (2026-12-24T14:16:47Z)

## Input changes since last run (integrity)

Last run: 2026-12-24T13:53:10Z at code d71a17b0. Inputs watched: 597 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 59,671 bytes, 95 rows -> 61,008 bytes, 96 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 632 -> 635 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
