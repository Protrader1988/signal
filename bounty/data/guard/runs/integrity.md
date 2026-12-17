# Guarded run: integrity (2026-12-17T16:44:12Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T16:06:54Z at code e6bebbf1. Inputs watched: 539 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 57,589 bytes, 120 rows -> 63,108 bytes, 135 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 120 -> 135 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 61 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
