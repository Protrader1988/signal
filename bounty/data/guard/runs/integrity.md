# Guarded run: integrity (2027-01-01T16:39:24Z)

## Input changes since last run (integrity)

Last run: 2027-01-01T16:30:51Z at code 5d927d76. Inputs watched: 729 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/market.csv: 9,302 bytes, 63 rows -> 10,597 bytes, 73 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
