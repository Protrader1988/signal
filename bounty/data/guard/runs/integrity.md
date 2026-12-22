# Guarded run: integrity (2026-12-22T05:03:00Z)

## Input changes since last run (integrity)

Last run: 2026-12-22T04:44:14Z at code b322646d. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 240,314 bytes, 428 rows -> 258,882 bytes, 449 rows
- RESIZED bounty/inbox/listings.csv: 57,582 bytes, 95 rows -> 58,370 bytes, 95 rows
- RESIZED bounty/inbox/offmarket.csv: 359,733 bytes, 295 rows -> 375,042 bytes, 305 rows
- RESIZED bounty/inbox/zoning.csv: 588,626 bytes, 115 rows -> 599,238 bytes, 117 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 428 -> 449 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
