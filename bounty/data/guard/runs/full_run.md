# Guarded run: full_run (2026-12-23T17:37:19Z)

## Input changes since last run (full_run)

Last run: 2026-12-23T05:03:05Z at code ee3be2dd4. Inputs watched: 711 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/offmarket/index.csv: 6,528,564 bytes, 12,852 rows -> 6,720,834 bytes, 12,852 rows
- RESIZED bounty/inbox/evaluated.csv: 332,357 bytes, 560 rows -> 368,069 bytes, 608 rows
- RESIZED bounty/inbox/offmarket.csv: 385,538 bytes, 311 rows -> 398,708 bytes, 319 rows
- RESIZED bounty/inbox/rules.csv: 367,511 bytes, 171 rows -> 476,503 bytes, 226 rows
- RESIZED bounty/rules/input_reasons.json: 1,350 bytes, 2 keys -> 1,637 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 560 -> 608 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/rules.csv: 171 -> 226 rows; named reason (Claude, recording the Dec 23 consolidated paste (Muse, relayed via Nikko), 2026-12-23): rules 2026-12-23: 55 rows appended (Westport CT 28, Darien CT 27), commit 83a62b35d
PASS: 191 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
