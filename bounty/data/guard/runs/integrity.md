# Guarded run: integrity (2026-12-18T16:28:19Z)

## Input changes since last run (integrity)

Last run: 2026-12-18T16:24:37Z at code 7dab3b72. Inputs watched: 573 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/screen.csv (38,369 bytes, 39 rows)
- REMOVED bounty/inbox/screen-2026-12-18.csv (was 38,369 bytes, 39 rows)
- RESIZED bounty/inbox/evaluated.csv: 79,381 bytes, 154 rows -> 83,201 bytes, 159 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 154 -> 159 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
