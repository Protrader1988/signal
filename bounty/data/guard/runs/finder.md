# Guarded run: finder (2027-01-02T15:30:27Z)

## Input changes since last run (finder)

Last run: 2027-01-02T13:03:29Z at code 3065e0131c. Inputs watched: 30 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/rules/claimed_zoning_lots.json, bounty/inbox/listings.csv, bounty/inbox/zoning.csv.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 672,075 bytes, 130 rows -> 687,091 bytes, 133 rows

## Input-size guard (finder)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 23 inputs within the rule

## Result (finder)

OK: exit 0; outputs verified (4 declared)
