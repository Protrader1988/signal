# Guarded run: full_run (2026-12-17T15:37:35Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T15:05:58Z at code 158ee9209. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 525,869 bytes, 104 rows -> 540,113 bytes, 107 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
