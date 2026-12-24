# Guarded run: nj_scan (2026-12-24T17:25:27Z)

## Input changes since last run (nj_scan)

Last run: 2026-12-24T14:18:35Z at code 5d1916b3. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 10,451 bytes, 18 keys -> 11,533 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 6,144 bytes, 16 keys -> 6,502 bytes, 17 keys

## Input-size guard (nj_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nj_scan)

OK: exit 0; outputs verified (3 declared)
