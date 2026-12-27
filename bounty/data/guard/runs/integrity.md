# Guarded run: integrity (2026-12-27T15:21:02Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T14:59:37Z at code 24e5661b. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 17,128 bytes -> 24,186 bytes
- RESIZED bounty/inbox/work_queue.csv: 26,495 bytes, 26 rows -> 27,018 bytes, 26 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
