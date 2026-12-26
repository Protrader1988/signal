# Guarded run: full_run (2026-12-26T16:27:30Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T16:10:24Z at code a01519ce2f. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/bronxville_rules.json: 3,582 bytes, 15 keys -> 5,774 bytes, 18 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 146,441 bytes, 44 keys -> 148,197 bytes, 45 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
