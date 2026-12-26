# Guarded run: full_run (2026-12-26T19:42:20Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T19:04:27Z at code 788d131efb. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/input_reasons.json: 3,715 bytes, 2 keys -> 9,888 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
