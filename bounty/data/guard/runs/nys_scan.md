# Guarded run: nys_scan (2026-12-18T02:44:26Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-18T01:57:47Z at code 5b04fd7b. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 40,004 bytes, 8 keys -> 40,540 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/port-chester-geom_snapshot.json: 352 bytes, 5 keys -> 790 bytes, 5 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 11,576 bytes, 11 keys -> 12,308 bytes, 11 keys
- RESIZED bounty/rules/expansion/towns/yonkers-geom_snapshot.json: 328 bytes, 5 keys -> 743 bytes, 5 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
