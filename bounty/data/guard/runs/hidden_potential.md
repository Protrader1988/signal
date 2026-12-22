# Guarded run: hidden_potential (2026-12-22T12:06:35Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-22T05:14:04Z at code 23205003. Inputs watched: 116 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 5,511 bytes, 16 keys -> 5,802 bytes, 16 keys
- RESIZED bounty/rules/expansion/towns/pleasantville_rules.json: 3,772 bytes, 16 keys -> 3,934 bytes, 16 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (hidden_potential)

OK: exit 0; outputs verified (1 declared)
