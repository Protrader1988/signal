# Guarded run: integrity (2026-12-17T15:31:31Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T14:49:47Z at code 1653ad96. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/deal_inputs.csv: 1,173 bytes, 5 rows -> 1,540 bytes, 6 rows
- RESIZED bounty/inbox/evaluated.csv: 43,060 bytes, 120 rows -> 57,589 bytes, 120 rows
- RESIZED bounty/inbox/listings.csv: 42,346 bytes, 82 rows -> 43,230 bytes, 82 rows
- RESIZED bounty/inbox/offmarket.csv: 263,372 bytes, 266 rows -> 298,696 bytes, 257 rows
- RESIZED bounty/inbox/zoning.csv: 524,818 bytes, 104 rows -> 540,098 bytes, 107 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
