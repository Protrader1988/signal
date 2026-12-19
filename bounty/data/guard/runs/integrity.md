# Guarded run: integrity (2026-12-19T15:33:44Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T14:34:35Z at code b5cec626. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 546,011 bytes, 107 rows -> 564,127 bytes, 110 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
