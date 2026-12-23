# Guarded run: nys_scan (2026-12-23T03:42:22Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-22T17:39:53Z at code 78518c06. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/jersey-city_rules.json: 26,837 bytes, 17 keys -> 34,295 bytes, 18 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
