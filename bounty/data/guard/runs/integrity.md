# Guarded run: integrity (2026-12-25T16:12:25Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T05:22:08Z at code 7f0b2e56. Inputs watched: 720 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 406,537 bytes, 638 rows -> 421,538 bytes, 650 rows
- RESIZED bounty/inbox/offmarket.csv: 413,990 bytes, 328 rows -> 427,880 bytes, 337 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 638 -> 650 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 73 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
