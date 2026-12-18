# Guarded run: full_run (2026-12-18T16:44:31Z)

## Input changes since last run (full_run)

Last run: 2026-12-18T16:36:36Z at code 830b4c3e3. Inputs watched: 703 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 79,381 bytes, 154 rows -> 83,201 bytes, 159 rows
- RESIZED bounty/inbox/screen.csv: 35,989 bytes, 39 rows -> 38,369 bytes, 39 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 154 -> 159 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
