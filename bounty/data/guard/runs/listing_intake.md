# Guarded run: listing_intake (2026-12-22T04:52:49Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-21T21:40:27Z at code 6c313a4e2. Inputs watched: 29 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 54,799 bytes, 92 rows -> 57,582 bytes, 95 rows
- RESIZED bounty/inbox/zoning.csv: 588,626 bytes, 115 rows -> 599,238 bytes, 117 rows

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
