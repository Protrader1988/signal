# Guarded run: integrity (2026-12-16T18:45:26Z)

## Input changes since last run (integrity)

Last run: 2026-12-16T16:27:08Z at code de1c25bc. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/precedents.csv: 12,346 bytes, 29 rows -> 17,462 bytes, 39 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
