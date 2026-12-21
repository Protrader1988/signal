# Guarded run: hidden_potential (2026-12-21T04:07:19Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-21T03:12:17Z at code e1d1cc7d. Inputs watched: 116 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 4,974 bytes, 16 keys -> 5,511 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/pelham_rules.json: 3,183 bytes, 16 keys -> 3,546 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/pleasantville_rules.json: 3,424 bytes, 16 keys -> 3,772 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 3,625 bytes, 17 keys -> 4,169 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/stamford_rules.json: 12,452 bytes, 20 keys -> 13,670 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 5,585 bytes, 16 keys -> 5,891 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/yorktown_rules.json: 2,846 bytes, 16 keys -> 3,256 bytes, 16 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (hidden_potential)

OK: exit 0; outputs verified (1 declared)
