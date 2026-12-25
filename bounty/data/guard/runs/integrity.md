# Guarded run: integrity (2026-12-25T20:26:22Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T20:22:39Z at code e095dc30. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/work_queue.csv: 54,129 bytes, 236 rows -> 59,214 bytes, 236 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
