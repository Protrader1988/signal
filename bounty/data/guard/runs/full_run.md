# Guarded run: full_run (2026-12-19T18:31:33Z)

## Input changes since last run (full_run)

Last run: 2026-12-19T18:19:10Z at code e15efcc11. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 120,986 bytes, 220 rows -> 123,238 bytes, 222 rows
- RESIZED bounty/inbox/offmarket.csv: 330,592 bytes, 276 rows -> 346,691 bytes, 286 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 220 -> 222 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
