# Guarded run: full_run (2026-12-25T22:13:44Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T22:01:12Z at code 7bafdbcbd3. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/larchmont_rules.json: 3,951 bytes, 19 keys -> 4,250 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/pleasantville_rules.json: 31,667 bytes, 18 keys -> 32,403 bytes, 19 keys
- RESIZED bounty/rules/expansion/towns/somers_rules.json: 5,503 bytes, 19 keys -> 5,866 bytes, 19 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
