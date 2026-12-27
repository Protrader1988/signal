# Guarded run: listing_intake (2026-12-27T11:43:26Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-27T05:59:26Z at code 026771212d. Inputs watched: 30 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 61,919 bytes, 91 rows -> 63,343 bytes, 92 rows

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
