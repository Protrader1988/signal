# Guarded run: integrity (2026-12-27T16:35:39Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T15:38:12Z at code 20e82afc. Inputs watched: 728 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/maps/hoboken/c3-brief-points-2026-12-27.png (182,026 bytes)
- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 25,063 bytes -> 38,181 bytes
- RESIZED bounty/inbox/work_queue.csv: 27,018 bytes, 26 rows -> 25,925 bytes, 25 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 671 -> 672 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
