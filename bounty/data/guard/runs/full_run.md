# Guarded run: full_run (2027-01-02T15:36:21Z)

## Input changes since last run (full_run)

Last run: 2027-01-02T15:18:49Z at code b126a92d5e. Inputs watched: 860 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/offer-ladder-2027-01-02.md (2,025 bytes)
- RESIZED bounty/inbox/offmarket.csv: 537,987 bytes, 400 rows -> 550,830 bytes, 407 rows
- RESIZED bounty/inbox/zoning.csv: 672,075 bytes, 130 rows -> 687,091 bytes, 133 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
