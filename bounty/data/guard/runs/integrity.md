# Guarded run: integrity (2026-12-18T16:24:37Z)

## Input changes since last run (integrity)

Last run: 2026-12-18T16:23:40Z at code cb045118. Inputs watched: 573 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- REMOVED bounty/inbox/screen.csv (was 35,989 bytes, 39 rows)

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
