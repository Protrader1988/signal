# Guarded run: integrity (2026-12-27T05:23:47Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T05:09:22Z at code 2786d8e5. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 9,569 bytes -> 10,108 bytes
- RESIZED bounty/inbox/work_queue.csv: 20,916 bytes, 16 rows -> 21,486 bytes, 17 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
