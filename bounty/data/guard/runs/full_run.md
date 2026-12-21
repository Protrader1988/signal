# Guarded run: full_run (2026-12-21T04:19:09Z)

## Input changes since last run (full_run)

Last run: 2026-12-21T03:27:37Z at code 774181574. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 4,974 bytes, 16 keys -> 5,511 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/pelham_rules.json: 3,183 bytes, 16 keys -> 3,546 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/pleasantville_rules.json: 3,424 bytes, 16 keys -> 3,772 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 3,625 bytes, 17 keys -> 4,169 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/stamford_rules.json: 12,452 bytes, 20 keys -> 13,670 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 5,585 bytes, 16 keys -> 5,891 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/yorktown_rules.json: 2,846 bytes, 16 keys -> 3,256 bytes, 16 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
