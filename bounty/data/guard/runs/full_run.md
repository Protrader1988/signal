# Guarded run: full_run (2026-12-24T14:23:26Z)

## Input changes since last run (full_run)

Last run: 2026-12-23T23:01:16Z at code 7c3cbac80. Inputs watched: 727 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 377,160 bytes, 617 rows -> 398,529 bytes, 635 rows
- RESIZED bounty/inbox/listings.csv: 59,671 bytes, 95 rows -> 61,008 bytes, 96 rows
- RESIZED bounty/rules/expansion/towns/scarsdale_rules.json: 4,169 bytes, 17 keys -> 10,451 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/tarrytown_rules.json: 5,891 bytes, 16 keys -> 6,144 bytes, 16 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 617 -> 635 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
