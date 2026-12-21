# Guarded run: full_run (2026-12-21T03:17:14Z)

## Input changes since last run (full_run)

Last run: 2026-12-21T02:34:19Z at code c2dade0c5. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/towns/edgewater_rules.json: 9,019 bytes, 23 keys -> 9,547 bytes, 23 keys
- RESIZED bounty/rules/expansion/towns/weehawken_rules.json: 7,613 bytes, 22 keys -> 8,026 bytes, 22 keys
- RESIZED bounty/rules/expansion/towns/white-plains_envelope.json: 3,292 bytes, 4 keys -> 4,431 bytes, 4 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
