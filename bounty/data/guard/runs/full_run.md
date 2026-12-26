# Guarded run: full_run (2026-12-26T21:24:22Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T21:01:35Z at code 5f4c36726f. Inputs watched: 856 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/wave2-rules-applied-2026-12-26.md (7,140 bytes)
- REMOVED bounty/inbox/underwriting2.csv (was 252,562 bytes, 89 rows)
- RESIZED bounty/inbox/underwriting.csv: 247,075 bytes, 89 rows -> 252,617 bytes, 89 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
