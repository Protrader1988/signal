# Guarded run: hidden_potential (2026-12-18T01:57:48Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-17T20:56:55Z at code cd5f3c95. Inputs watched: 116 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/rules/expansion/towns/clifton_rules.json (7,606 bytes, 18 keys)
- ADDED bounty/rules/expansion/towns/fort-lee_rules.json (13,290 bytes, 18 keys)
- ADDED bounty/rules/expansion/towns/port-chester-geom_snapshot.json (352 bytes, 5 keys)
- ADDED bounty/rules/expansion/towns/yonkers-geom_snapshot.json (328 bytes, 5 keys)
- RESIZED bounty/rules/expansion/town_scope_draft.json: 39,343 bytes, 8 keys -> 40,004 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 11,884 bytes, 16 keys -> 12,771 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/danbury_snapshot.json: 1,126 bytes, 4 keys -> 1,157 bytes, 5 keys
- RESIZED bounty/rules/expansion/towns/edgewater_rules.json: 8,537 bytes, 23 keys -> 9,357 bytes, 23 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 9,992 bytes, 7 keys -> 11,576 bytes, 11 keys
- RESIZED bounty/rules/expansion/towns/weehawken_rules.json: 6,977 bytes, 21 keys -> 7,613 bytes, 22 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (hidden_potential)

OK: exit 0; outputs verified (1 declared)
