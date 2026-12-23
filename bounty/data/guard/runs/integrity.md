# Guarded run: integrity (2026-12-23T20:37:05Z)

## Input changes since last run (integrity)

Last run: 2026-12-23T19:54:54Z at code a4d4b40b. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 6,182 bytes, 35 rows -> 7,033 bytes, 39 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
