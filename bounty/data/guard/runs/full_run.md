# Guarded run: full_run (2026-12-27T16:34:31Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T15:49:07Z at code 20e82afc3a. Inputs watched: 858 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/maps/hoboken/c3-brief-points-2026-12-27.png (182,026 bytes)
- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 25,063 bytes -> 36,176 bytes
- RESIZED bounty/inbox/work_queue.csv: 27,018 bytes, 26 rows -> 25,925 bytes, 25 rows
- RESIZED bounty/rules/expansion/towns/clifton_rules.json: 7,777 bytes, 18 keys -> 8,377 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/fort-lee_rules.json: 57,882 bytes, 20 keys -> 58,541 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/greenwich_rules.json: 11,659 bytes, 17 keys -> 12,738 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/harrison_rules.json: 19,719 bytes, 18 keys -> 20,198 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/hoboken_rules.json: 22,782 bytes, 18 keys -> 28,099 bytes, 20 keys
- RESIZED bounty/rules/expansion/towns/jersey-city_rules.json: 104,017 bytes, 22 keys -> 105,456 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/new-rochelle_pack.json: 16,851 bytes, 10 keys -> 17,041 bytes, 10 keys
- RESIZED bounty/rules/expansion/towns/newark_rules.json: 81,025 bytes, 22 keys -> 84,323 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/rye_rules.json: 11,534 bytes, 18 keys -> 11,712 bytes, 18 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 671 -> 672 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
