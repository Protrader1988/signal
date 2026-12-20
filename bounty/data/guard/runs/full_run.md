# Guarded run: full_run (2026-12-20T20:50:30Z)

## Input changes since last run (full_run)

Last run: 2026-12-20T18:36:43Z at code 4c0a326a2. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/town_release.json: 13,172 bytes, 11 keys -> 14,474 bytes, 13 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 416 -> 417 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
