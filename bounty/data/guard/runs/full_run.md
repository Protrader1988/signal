# Guarded run: full_run (2026-12-26T18:16:14Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T16:40:15Z at code f9f1948948. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 659,963 bytes, 629 rows -> 674,417 bytes, 635 rows
- RESIZED bounty/inbox/work_queue.csv: 32,466 bytes, 25 rows -> 43,598 bytes, 30 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 629 -> 635 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
