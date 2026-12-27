# Guarded run: full_run (2026-12-27T05:42:33Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T05:29:04Z at code 64bf306fdf. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 716,297 bytes, 658 rows -> 724,382 bytes, 662 rows
- RESIZED bounty/rules/expansion/towns/jersey-city_rules.json: 97,318 bytes, 22 keys -> 98,472 bytes, 22 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 658 -> 662 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
