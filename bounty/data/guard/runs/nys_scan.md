# Guarded run: nys_scan (2026-12-23T17:30:59Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-23T03:45:09Z at code afdcf50b. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 41,274 bytes, 8 keys -> 41,687 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/dobbs-ferry_rules.json: 6,321 bytes, 17 keys -> 9,657 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 16,470 bytes, 14 keys -> 22,723 bytes, 16 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
