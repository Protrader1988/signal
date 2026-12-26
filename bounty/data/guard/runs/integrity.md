# Guarded run: integrity (2026-12-26T21:06:10Z)

## Input changes since last run (integrity)

Last run: 2026-12-26T20:56:44Z at code 6e07190c. Inputs watched: 725 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/underwriting.csv (252,617 bytes, 89 rows)
- REMOVED bounty/inbox/underwriting2.csv (was 252,562 bytes, 89 rows)

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
