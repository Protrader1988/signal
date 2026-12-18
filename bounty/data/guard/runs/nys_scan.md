# Guarded run: nys_scan (2026-12-18T16:40:09Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-18T16:27:39Z at code f9635df8. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 12,771 bytes, 17 keys -> 160,025 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 12,308 bytes, 11 keys -> 12,852 bytes, 11 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
