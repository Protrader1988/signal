# Guarded run: nys_scan (2026-12-21T03:12:14Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-21T02:13:52Z at code 57fd266a. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/edgewater_rules.json: 9,019 bytes, 23 keys -> 9,547 bytes, 23 keys
- RESIZED bounty/rules/expansion/towns/weehawken_rules.json: 7,613 bytes, 22 keys -> 8,026 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/white-plains_envelope.json: 3,292 bytes, 4 keys -> 4,431 bytes, 4 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
