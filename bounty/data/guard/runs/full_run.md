# Guarded run: full_run (2026-12-26T22:23:38Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T22:12:30Z at code a2a06286fb. Inputs watched: 857 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/watch_flags.json: 5,719,965 bytes -> 7,578,054 bytes
- RESIZED bounty/rules/expansion/towns/newark_rules.json: 53,206 bytes, 19 keys -> 70,837 bytes, 20 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
