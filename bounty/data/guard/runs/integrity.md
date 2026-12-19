# Guarded run: integrity (2026-12-19T18:13:37Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T18:11:40Z at code fcd4d570. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 51,224 bytes, 86 rows -> 51,737 bytes, 88 rows
- RESIZED bounty/inbox/offmarket.csv: 330,592 bytes, 276 rows -> 346,690 bytes, 286 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
