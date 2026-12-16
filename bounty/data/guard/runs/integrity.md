# Guarded run: integrity (2026-12-16T16:27:08Z)

## Input changes since last run (integrity)

Last run: 2026-12-16T15:43:58Z at code c70986ea. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 27,327 bytes, 89 rows -> 33,875 bytes, 102 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 89 -> 102 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
