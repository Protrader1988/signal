# Guarded run: full_run (2026-12-17T12:02:57Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T02:20:47Z at code c77788c53. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/listings.csv: 39,280 bytes, 79 rows -> 41,262 bytes, 82 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
