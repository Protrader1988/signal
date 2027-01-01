# Guarded run: finder (2027-01-01T01:32:01Z)

## Input changes since last run (finder)

Last run: 2026-12-27T17:22:09Z at code dcde8c38f6. Inputs watched: 30 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 63,497 bytes, 92 rows -> 65,600 bytes, 93 rows
- RESIZED bounty/inbox/zoning.csv: 641,440 bytes, 122 rows -> 673,433 bytes, 130 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
