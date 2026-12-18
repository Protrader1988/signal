# Guarded run: nys_scan (2026-12-18T14:28:30Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-18T02:44:26Z at code 716367c2. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/edgewater_rules.json: 9,357 bytes, 23 keys -> 9,019 bytes, 23 keys
- RESIZED bounty/rules/expansion/towns/fort-lee_rules.json: 13,290 bytes, 18 keys -> 56,923 bytes, 20 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
