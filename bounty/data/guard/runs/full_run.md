# Guarded run: full_run (2026-12-26T20:02:24Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T19:42:20Z at code 29c7d7e07b. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 7,033 bytes, 39 rows -> 6,681 bytes, 36 rows
- RESIZED bounty/rules/input_reasons.json: 9,888 bytes, 2 keys -> 11,905 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
