# Guarded run: integrity (2026-12-24T17:19:43Z)

## Input changes since last run (integrity)

Last run: 2026-12-24T17:08:43Z at code c837c191. Inputs watched: 600 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 618,451 bytes, 120 rows -> 625,306 bytes, 121 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
