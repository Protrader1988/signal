# Guarded run: full_run (2026-12-27T15:25:56Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T15:07:16Z at code 24e5661b77. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 17,128 bytes -> 24,186 bytes
- RESIZED bounty/inbox/work_queue.csv: 26,495 bytes, 26 rows -> 27,018 bytes, 26 rows
- RESIZED bounty/rules/expansion/towns/mamaroneck_rules.json: 17,915 bytes, 19 keys -> 21,704 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/new-rochelle_pack.json: 16,220 bytes, 10 keys -> 17,039 bytes, 10 keys
- RESIZED bounty/rules/expansion/towns/rye_rules.json: 9,949 bytes, 18 keys -> 11,286 bytes, 18 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
