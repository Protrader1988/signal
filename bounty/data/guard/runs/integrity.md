# Guarded run: integrity (2026-12-19T18:37:57Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T18:34:35Z at code d767078b. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 144,107 bytes, 266 rows -> 165,045 bytes, 311 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 266 -> 311 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
