# Guarded run: integrity (2026-12-24T13:46:47Z)

## Input changes since last run (integrity)

Last run: 2026-12-24T13:21:25Z at code 1bf6a3cf. Inputs watched: 597 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 386,919 bytes, 627 rows -> 393,235 bytes, 631 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 627 -> 631 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
