# Guarded run: nys_scan (2026-12-24T14:18:32Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-23T21:45:01Z at code 0bc30f1d. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 41,611 bytes, 8 keys -> 42,071 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/bedford_rules.json: 5,002 bytes, 16 keys -> 29,271 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 1,785,657 bytes, 21 keys -> 1,659,022 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 4,169 bytes, 17 keys -> 10,451 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 5,891 bytes, 16 keys -> 6,144 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 35,841 bytes, 17 keys -> 28,219 bytes, 18 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
