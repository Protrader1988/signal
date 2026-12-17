# Guarded run: integrity (2026-12-17T12:00:42Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T11:58:30Z at code cbd477b3. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 33,875 bytes, 102 rows -> 38,446 bytes, 112 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 102 -> 112 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
