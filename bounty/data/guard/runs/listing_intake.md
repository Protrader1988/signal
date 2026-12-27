# Guarded run: listing_intake (2026-12-27T15:41:15Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-27T15:20:50Z at code f7f4f00f3e. Inputs watched: 30 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 632,909 bytes, 121 rows -> 641,440 bytes, 122 rows

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
