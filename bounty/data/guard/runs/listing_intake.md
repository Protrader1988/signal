# Guarded run: listing_intake (2026-12-24T19:36:27Z)

## Input changes since last run (listing_intake)

Last run: 2026-12-24T18:16:41Z at code bb189e184. Inputs watched: 30 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/standing_corrections.json: 7,651 bytes, 2 keys -> 8,562 bytes, 2 keys
- RESIZED bounty/snapshot/bx/corner_strip.csv: 620,669 bytes, 4,259 rows -> 644,475 bytes, 4,259 rows

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
