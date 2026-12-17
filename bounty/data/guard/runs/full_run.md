# Guarded run: full_run (2026-12-17T14:24:42Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T13:58:07Z at code 8572a8cbc. Inputs watched: 661 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/finder_candidates.csv: 3,903,668 bytes, 12,674 rows -> 3,486,034 bytes, 12,677 rows
- RESIZED bounty/inbox/listings.csv: 41,510 bytes, 82 rows -> 42,346 bytes, 82 rows
- RESIZED bounty/inbox/zoning.csv: 545,194 bytes, 108 rows -> 524,818 bytes, 104 rows
- RESIZED bounty/rules/standing_corrections.json: 796 bytes, 2 keys -> 1,635 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 178 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
