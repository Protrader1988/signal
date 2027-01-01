# Guarded run: integrity (2027-01-01T15:43:48Z)

## Input changes since last run (integrity)

Last run: 2027-01-01T14:36:15Z at code 677d2ca6. Inputs watched: 729 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/screen.csv: 48,047 bytes, 51 rows -> 51,673 bytes, 55 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
