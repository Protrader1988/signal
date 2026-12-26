# Guarded run: full_run (2026-12-26T15:54:53Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T13:28:39Z at code 016fb60874. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 427,880 bytes, 337 rows -> 445,654 bytes, 347 rows
- RESIZED bounty/rules/expansion/towns/newark_rules.json: 8,830 bytes, 16 keys -> 53,206 bytes, 19 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 621 -> 628 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
