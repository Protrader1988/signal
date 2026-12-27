# Guarded run: full_run (2026-12-27T15:07:16Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T14:42:33Z at code ea8e32af1b. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 13,240 bytes -> 17,128 bytes
- RESIZED bounty/rules/expansion/towns/harrison_rules.json: 15,167 bytes, 18 keys -> 19,444 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 21,672 bytes, 18 keys -> 22,782 bytes, 18 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
