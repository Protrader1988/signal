# Guarded run: full_run (2026-12-25T16:18:03Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T05:14:08Z at code b17c81a637. Inputs watched: 850 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 406,537 bytes, 638 rows -> 421,538 bytes, 650 rows
- RESIZED bounty/inbox/maps/darien/pa25-1-priced-set-2026-12-24.md: 247,899 bytes -> 296,631 bytes
- RESIZED bounty/inbox/maps/darien/pa25-1-qualifying-2026-12-24.tsv: 4,855 bytes, 93 rows -> 5,694 bytes, 93 rows
- RESIZED bounty/inbox/offmarket.csv: 413,990 bytes, 328 rows -> 427,880 bytes, 337 rows
- RESIZED bounty/inbox/pa25-1-ruling-run-2026-12-24.md: 24,066 bytes -> 25,414 bytes

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 638 -> 650 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 198 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
