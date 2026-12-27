# Guarded run: full_run (2026-12-27T04:37:49Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T22:23:38Z at code 758a1e1ef7. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 7,140 bytes -> 8,042 bytes
- RESIZED bounty/inbox/work_queue.csv: 20,256 bytes, 15 rows -> 20,916 bytes, 16 rows
- RESIZED bounty/rules/expansion/towns/darien_rules.json: 1,994 bytes, 17 keys -> 2,185 bytes, 17 keys
- RESIZED bounty/rules/expansion/towns/newark_rules.json: 70,837 bytes, 20 keys -> 81,025 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/weehawken_rules.json: 8,026 bytes, 22 keys -> 8,112 bytes, 22 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 657 -> 658 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
