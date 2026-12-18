# Guarded run: full_run (2026-12-18T21:10:38Z)

## Input changes since last run (full_run)

Last run: 2026-12-18T20:33:43Z at code e1a9de662. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/offmarket/index.csv: 4,044,997 bytes, 8,507 rows -> 6,151,096 bytes, 12,862 rows
- RESIZED bounty/data/offmarket/promote.txt: 0 bytes -> 44 bytes
- RESIZED bounty/rules/input_reasons.json: 862 bytes, 2 keys -> 1,381 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/data/offmarket/index.csv: 8,507 -> 12,862 rows; named reason (Claude, two-lines conversion (Nikko, Dec 18), 2026-12-18): off-market batch re-run on the two lines: every off-market finder candidate re-briefed with the $125 offer and $120 standard alongside; the batch's promote test now reads the brief row's price basis (the old text match matched no brief), so the index holds every off-market lot set (12,862) instead of the 8,507 of the last Sunday run
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
