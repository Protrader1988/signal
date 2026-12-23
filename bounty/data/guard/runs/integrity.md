# Guarded run: integrity (2026-12-23T19:54:54Z)

## Input changes since last run (integrity)

Last run: 2026-12-23T18:15:30Z at code 7d5652c4. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/precedents.csv: 17,462 bytes, 39 rows -> 21,326 bytes, 46 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
