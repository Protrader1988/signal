# Guarded run: full_run (2026-12-22T05:18:47Z)

## Input changes since last run (full_run)

Last run: 2026-12-22T05:08:56Z at code 921e21e5e. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/underwriting.csv: 234,807 bytes, 89 rows -> 242,182 bytes, 89 rows
- RESIZED bounty/rules/expansion/towns/yorktown_rules.json: 3,256 bytes, 16 keys -> 3,452 bytes, 16 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
