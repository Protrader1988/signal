# Guarded run: full_run (2026-12-17T16:51:44Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T16:45:22Z at code d1415a442. Inputs watched: 662 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 57,589 bytes, 120 rows -> 63,108 bytes, 135 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 120 -> 135 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 179 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
