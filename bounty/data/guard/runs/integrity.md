# Guarded run: integrity (2027-01-01T18:03:51Z)

## Input changes since last run (integrity)

Last run: 2027-01-01T16:40:21Z at code a7dca029. Inputs watched: 729 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 65,600 bytes, 93 rows -> 66,525 bytes, 94 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 785 -> 786 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
