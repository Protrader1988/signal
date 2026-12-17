# Guarded run: full_run (2026-12-17T12:09:52Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T12:02:57Z at code cbd477b36. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 33,875 bytes, 102 rows -> 38,446 bytes, 112 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 102 -> 112 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
