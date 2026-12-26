# Guarded run: full_run (2026-12-26T21:01:35Z)

## Input changes since last run (full_run)

Last run: 2026-12-26T20:26:54Z at code 4097132a45. Inputs watched: 856 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/rerun-wave2-town-rules-2026-12-26/corrections.csv (23,442 bytes, 115 rows)
- ADDED bounty/inbox/rerun-wave2-town-rules-2026-12-26/memo.md (189,392 bytes)
- ADDED bounty/inbox/underwriting2.csv (252,562 bytes, 89 rows)
- RESIZED bounty/inbox/underwriting.csv: 241,502 bytes, 89 rows -> 247,075 bytes, 89 rows

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
