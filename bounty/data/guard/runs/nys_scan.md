# Guarded run: nys_scan (2026-12-20T21:21:36Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-18T19:54:11Z at code 75cd3383. Inputs watched: 116 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/town_release.json: 13,172 bytes, 11 keys -> 14,801 bytes, 13 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
