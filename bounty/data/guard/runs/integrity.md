# Guarded run: integrity (2026-12-27T15:38:12Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T15:34:06Z at code b8a5094d. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 632,909 bytes, 121 rows -> 640,970 bytes, 122 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
