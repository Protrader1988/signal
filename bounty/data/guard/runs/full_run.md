# Guarded run: full_run (2026-12-18T02:50:41Z)

## Input changes since last run (full_run)

Last run: 2026-12-18T02:36:16Z at code ef7f497d2. Inputs watched: 681 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 40,004 bytes, 8 keys -> 40,540 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/port-chester-geom_snapshot.json: 745 bytes, 5 keys -> 790 bytes, 5 keys
- RESIZED bounty/rules/expansion/towns/town_release.json: 11,576 bytes, 11 keys -> 12,308 bytes, 11 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 188 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
