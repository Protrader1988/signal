# Guarded run: finder (2026-12-16T15:44:16Z)

## Input changes since last run (finder)

Last run: 2026-12-16T15:32:15Z at code 85cdfab63. Inputs watched: 29 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 525,354 bytes, 105 rows -> 545,194 bytes, 108 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
