# Guarded run: full_run (2026-12-27T04:52:46Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T04:37:49Z at code c0a59dc21c. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/comps.csv: 6,681 bytes, 36 rows -> 7,470 bytes, 36 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
