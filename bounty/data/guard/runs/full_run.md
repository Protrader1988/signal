# Guarded run: full_run (2026-12-20T15:42:40Z)

## Input changes since last run (full_run)

Last run: 2026-12-20T14:16:53Z at code ad11121a9. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 346,691 bytes, 286 rows -> 359,733 bytes, 295 rows
- RESIZED bounty/inbox/zoning.csv: 564,935 bytes, 110 rows -> 592,873 bytes, 115 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
