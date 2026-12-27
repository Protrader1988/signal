# Guarded run: integrity (2026-12-27T16:39:40Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T16:35:39Z at code dcde8c38. Inputs watched: 728 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 446,137 bytes, 346 rows -> 462,057 bytes, 356 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
