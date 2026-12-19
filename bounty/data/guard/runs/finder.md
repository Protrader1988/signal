# Guarded run: finder (2026-12-19T18:12:44Z)

## Input changes since last run (finder)

Last run: 2026-12-19T17:44:48Z at code 4fb3d2489. Inputs watched: 29 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 51,224 bytes, 86 rows -> 51,744 bytes, 88 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
