# Guarded run: integrity (2027-01-02T16:43:05Z)

## Input changes since last run (integrity)

Last run: 2027-01-02T15:29:43Z at code c403e4bd. Inputs watched: 730 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/work_queue.csv: 147,447 bytes, 291 rows -> 155,029 bytes, 314 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
