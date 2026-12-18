# Guarded run: full_run (2026-12-18T02:36:16Z)

## Input changes since last run (full_run)

Last run: 2026-12-18T02:01:42Z at code 5b04fd7bc. Inputs watched: 681 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/port-chester-geom_snapshot.json: 352 bytes, 5 keys -> 745 bytes, 5 keys
- RESIZED bounty/rules/expansion/towns/yonkers-geom_snapshot.json: 328 bytes, 5 keys -> 743 bytes, 5 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 188 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
