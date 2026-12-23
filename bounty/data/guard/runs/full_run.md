# Guarded run: full_run (2026-12-23T22:05:27Z)

## Input changes since last run (full_run)

Last run: 2026-12-23T21:48:06Z at code 0bc30f1dc. Inputs watched: 715 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/danbury_rules.json: 1,785,657 bytes, 21 keys -> 1,658,454 bytes, 21 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 35,841 bytes, 17 keys -> 26,362 bytes, 17 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
