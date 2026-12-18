# Guarded run: hidden_potential (2026-12-18T18:35:22Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-18T16:40:11Z at code f44cd204. Inputs watched: 116 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 160,025 bytes, 19 keys -> 180,859 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 12,852 bytes, 11 keys -> 13,076 bytes, 11 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 116 inputs within the rule

## Result (hidden_potential)

OK: exit 0; outputs verified (1 declared)
