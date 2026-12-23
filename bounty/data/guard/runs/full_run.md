# Guarded run: full_run (2026-12-23T04:41:15Z)

## Input changes since last run (full_run)

Last run: 2026-12-23T04:03:37Z at code 8c0d974e2. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/finder_candidates.csv: 4,562,042 bytes, 13,014 rows -> 7,510,935 bytes, 13,014 rows
- RESIZED bounty/rules/expansion/towns/dobbs-ferry_rules.json: 6,321 bytes, 17 keys -> 9,306 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 16,470 bytes, 14 keys -> 18,932 bytes, 15 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
