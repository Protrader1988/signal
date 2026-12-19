# Guarded run: integrity (2026-12-19T11:38:32Z)

## Input changes since last run (integrity)

Last run: 2026-12-18T19:47:17Z at code 41b4ac63. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 47,670 bytes, 82 rows -> 48,591 bytes, 83 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
