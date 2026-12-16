# Guarded run: full_run (2026-12-16T21:48:34Z)

## Input changes since last run (full_run)

Last run: 2026-12-16T15:49:56Z at code c70986eac. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 5,281 bytes, 30 rows -> 6,182 bytes, 35 rows
- RESIZED bounty/inbox/evaluated.csv: 27,327 bytes, 89 rows -> 33,875 bytes, 102 rows
- RESIZED bounty/inbox/precedents.csv: 12,346 bytes, 29 rows -> 17,462 bytes, 39 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 89 -> 102 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
