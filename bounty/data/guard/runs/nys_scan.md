# Guarded run: nys_scan (2026-12-17T20:56:53Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-17T18:51:38Z at code 1f41d405. Inputs watched: 112 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/edgewater_rules.json: 7,970 bytes, 21 keys -> 8,537 bytes, 23 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 112 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
