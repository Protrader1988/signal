# Guarded run: integrity (2026-12-20T14:34:39Z)

## Input changes since last run (integrity)

Last run: 2026-12-20T14:11:47Z at code ad11121a. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 346,691 bytes, 286 rows -> 359,733 bytes, 295 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
