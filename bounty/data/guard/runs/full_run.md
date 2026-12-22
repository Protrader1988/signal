# Guarded run: full_run (2026-12-22T12:26:51Z)

## Input changes since last run (full_run)

Last run: 2026-12-22T12:13:37Z at code b85fa920d. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/finder_candidates.csv: 3,848,134 bytes, 13,014 rows -> 4,562,029 bytes, 13,014 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
