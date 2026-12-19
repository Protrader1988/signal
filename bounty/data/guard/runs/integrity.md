# Guarded run: integrity (2026-12-19T11:39:53Z)

## Input changes since last run (integrity)

Last run: 2026-12-19T11:38:32Z at code 72b928f3. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 85,090 bytes, 160 rows -> 90,668 bytes, 172 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 160 -> 172 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
