# Guarded run: integrity (2026-12-25T20:40:02Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T20:32:05Z at code b19f0a9c. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 370,627 bytes, 420 rows -> 374,452 bytes, 420 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
