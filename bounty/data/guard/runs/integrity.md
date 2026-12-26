# Guarded run: integrity (2026-12-26T19:36:33Z)

## Input changes since last run (integrity)

Last run: 2026-12-26T19:35:10Z at code e8a00b99. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 7,033 bytes, 39 rows -> 6,681 bytes, 36 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
