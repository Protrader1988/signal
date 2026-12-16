# Guarded run: full_run (2026-12-16T15:24:20Z)

## Input changes since last run (full_run)

Last run: 2026-12-16T12:08:01Z at code b0938a54e. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 9,534 bytes, 39 rows -> 27,327 bytes, 89 rows
- RESIZED bounty/inbox/offmarket.csv: 240,825 bytes, 249 rows -> 251,059 bytes, 257 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 39 -> 89 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
