# Guarded run: finder (2026-12-24T19:36:35Z)

## Input changes since last run (finder)

Last run: 2026-12-24T18:16:49Z at code bb189e184. Inputs watched: 30 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/snapshot/bx/corner_strip.csv: 620,669 bytes, 4,259 rows -> 644,475 bytes, 4,259 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
