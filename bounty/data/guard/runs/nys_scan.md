# Guarded run: nys_scan (2026-12-23T21:45:01Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-23T17:30:59Z at code 4ad8a12d. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 438,037 bytes, 19 keys -> 1,785,657 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 22,723 bytes, 16 keys -> 35,841 bytes, 17 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
