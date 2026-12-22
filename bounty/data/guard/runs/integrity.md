# Guarded run: integrity (2026-12-22T15:33:04Z)

## Input changes since last run (integrity)

Last run: 2026-12-22T13:01:19Z at code 236d9b1e. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 375,062 bytes, 305 rows -> 385,538 bytes, 311 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
