# Guarded run: full_run (2026-12-19T15:39:28Z)

## Input changes since last run (full_run)

Last run: 2026-12-19T13:43:53Z at code acc6eb151. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 90,668 bytes, 172 rows -> 103,139 bytes, 192 rows
- RESIZED bounty/inbox/offmarket.csv: 317,831 bytes, 267 rows -> 330,596 bytes, 276 rows
- RESIZED bounty/inbox/zoning.csv: 546,011 bytes, 107 rows -> 564,935 bytes, 110 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 172 -> 192 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
