# Guarded run: listing_intake (2026-12-17T16:39:12Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-17T16:37:52Z at code d1415a442. Inputs watched: 29 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 43,230 bytes, 82 rows -> 46,434 bytes, 82 rows
- RESIZED bounty/rules/standing_corrections.json: 6,606 bytes, 2 keys -> 7,651 bytes, 2 keys

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
