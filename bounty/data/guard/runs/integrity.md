# Guarded run: integrity (2026-12-17T16:52:43Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T16:46:58Z at code a3d87fe0. Inputs watched: 539 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 63,108 bytes, 135 rows -> 64,707 bytes, 135 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 61 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
