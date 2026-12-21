# Guarded run: region_scan (2026-12-21T02:13:54Z)

## Input changes since last run (region_scan)

Last run: 2026-12-20T21:21:38Z at code 9e3f474a. Inputs watched: 115 files under bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/town_release.json: 14,801 bytes, 13 keys -> 16,470 bytes, 14 keys

## Input-size guard (region_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 115 inputs within the rule

## Result (region_scan)

OK: exit 0; outputs verified (3 declared)
