# Guarded run: integrity (2026-12-27T11:44:16Z)

## Input changes since last run (integrity)

Last run: 2026-12-27T11:42:41Z at code feae185f. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 61,919 bytes, 91 rows -> 63,343 bytes, 92 rows
- RESIZED bounty/inbox/work_queue.csv: 21,486 bytes, 17 rows -> 25,847 bytes, 24 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
