# Guarded run: full_run (2026-12-16T02:59:21Z)

## Input changes since last run (full_run)

Last run: 2026-12-15T13:01:38Z at code eef2aeae7. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/evaluated.csv (9,534 bytes, 39 rows)
- RESIZED bounty/data/watch_flags.json: 8,722,816 bytes -> 9,345,123 bytes
- RESIZED bounty/inbox/_schema.json: 2,668 bytes, 11 keys -> 2,909 bytes, 12 keys
- RESIZED bounty/inbox/offmarket.csv: 230,864 bytes, 241 rows -> 240,825 bytes, 249 rows
- RESIZED bounty/rules/expansion/town_scope_draft.json: 19,654 bytes, 8 keys -> 37,814 bytes, 8 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
