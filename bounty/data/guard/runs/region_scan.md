# Guarded run: region_scan (2026-12-23T03:42:24Z)

## Input changes since last run (region_scan)

Last run: 2026-12-22T17:39:56Z at code 78518c06. Inputs watched: 115 files under bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/jersey-city_rules.json: 26,837 bytes, 17 keys -> 34,295 bytes, 18 keys

## Input-size guard (region_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 115 inputs within the rule

## Result (region_scan)

OK: exit 0; outputs verified (3 declared)
