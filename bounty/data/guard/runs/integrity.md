# Guarded run: integrity (2026-12-26T20:56:44Z)

## Input changes since last run (integrity)

Last run: 2026-12-26T20:54:47Z at code 3fe0dfd1. Inputs watched: 725 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- REMOVED bounty/inbox/underwriting.csv (was 247,075 bytes, 89 rows)

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
