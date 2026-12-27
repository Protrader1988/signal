# Guarded run: full_run (2026-12-27T11:50:51Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T06:05:28Z at code 026771212d. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 724,382 bytes, 662 rows -> 736,244 bytes, 671 rows
- RESIZED bounty/inbox/listings.csv: 61,919 bytes, 91 rows -> 63,497 bytes, 92 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 662 -> 671 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
