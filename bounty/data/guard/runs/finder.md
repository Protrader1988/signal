# Guarded run: finder (2026-12-25T16:13:18Z)

## Input changes since last run (finder)

Last run: 2026-12-25T02:54:25Z at code b0df3125e. Inputs watched: 30 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 61,441 bytes, 96 rows -> 62,256 bytes, 96 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
