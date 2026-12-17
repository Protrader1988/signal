# Guarded run: full_run (2026-12-17T16:45:22Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T15:50:22Z at code 84574a039. Inputs watched: 662 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/polygon-2047050060.json (361 bytes, 1 keys)
- RESIZED bounty/inbox/listings.csv: 43,230 bytes, 82 rows -> 46,434 bytes, 82 rows
- RESIZED bounty/rules/standing_corrections.json: 6,606 bytes, 2 keys -> 7,651 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 179 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
