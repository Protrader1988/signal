# Guarded run: full_run (2026-12-26T04:44:59Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T22:13:44Z at code ce59f2b343. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 576,318 bytes, 593 rows -> 610,364 bytes, 604 rows
- RESIZED bounty/inbox/screen.csv: 38,686 bytes, 39 rows -> 48,653 bytes, 52 rows
- RESIZED bounty/inbox/work_queue.csv: 12,426 bytes, 51 rows -> 10,246 bytes, 41 rows
- RESIZED bounty/rules/expansion/towns/greenwich_rules.json: 11,201 bytes, 17 keys -> 11,659 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/new-canaan_rules.json: 9,139 bytes, 19 keys -> 9,445 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/westport_rules.json: 57,334 bytes, 20 keys -> 59,671 bytes, 20 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 593 -> 604 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
