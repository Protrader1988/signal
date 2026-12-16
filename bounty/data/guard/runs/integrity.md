# Guarded run: integrity (2026-12-16T22:49:48Z)

## Input changes since last run (integrity)

Last run: 2026-12-16T20:26:20Z at code 5bd6193d. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/pipeline.csv: 11,049 bytes, 33 rows -> 12,891 bytes, 38 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
