# Guarded run: integrity (2026-12-23T22:42:56Z)

## Input changes since last run (integrity)

Last run: 2026-12-23T21:43:14Z at code 0bc30f1d. Inputs watched: 585 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/pipeline.csv: 12,891 bytes, 38 rows -> 13,720 bytes, 40 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
