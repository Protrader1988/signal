# Guarded run: full_run (2026-12-18T23:55:42Z)

## Input changes since last run (full_run)

Last run: 2026-12-18T22:15:48Z at code 09c988928. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/offmarket/index.csv: 6,151,096 bytes, 12,862 rows -> 6,342,341 bytes, 12,862 rows
- RESIZED bounty/rules/input_reasons.json: 1,381 bytes, 2 keys -> 1,350 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
