# Guarded run: full_run (2026-12-17T02:04:08Z)

## Input changes since last run (full_run)

Last run: 2026-12-16T21:48:34Z at code 7e38c92bc. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/pipeline.csv: 11,049 bytes, 33 rows -> 12,891 bytes, 38 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
