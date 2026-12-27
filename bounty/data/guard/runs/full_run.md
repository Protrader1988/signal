# Guarded run: full_run (2026-12-27T15:49:07Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T15:25:56Z at code f7f4f00f3e. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 24,186 bytes -> 25,063 bytes
- RESIZED bounty/inbox/zoning.csv: 632,909 bytes, 121 rows -> 641,440 bytes, 122 rows
- RESIZED bounty/rules/expansion/towns/harrison_rules.json: 19,444 bytes, 18 keys -> 19,719 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/new-rochelle_pack.json: 17,039 bytes, 10 keys -> 16,851 bytes, 10 keys
- RESIZED bounty/rules/expansion/towns/rye_rules.json: 11,286 bytes, 18 keys -> 11,534 bytes, 18 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
