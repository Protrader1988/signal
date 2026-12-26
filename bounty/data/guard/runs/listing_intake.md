# Guarded run: listing_intake (2026-12-26T13:21:50Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-26T04:46:10Z at code 728bb1c421. Inputs watched: 30 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 625,776 bytes, 121 rows -> 633,040 bytes, 121 rows

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
