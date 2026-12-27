# Guarded run: integrity (2026-12-27T00:51:34Z)

## Input changes since last run (integrity)

Last run: 2026-12-26T22:05:29Z at code a2a06286. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- No input file added, removed or resized.

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 657 -> 658 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
