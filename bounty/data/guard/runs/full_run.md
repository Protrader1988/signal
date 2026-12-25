# Guarded run: full_run (2026-12-25T21:54:50Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T19:26:33Z at code 3b096b13b8. Inputs watched: 853 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/bronx-identity-closures-2026-12-25.md (984 bytes)
- RESIZED bounty/inbox/evaluated.csv: 275,789 bytes, 333 rows -> 576,318 bytes, 593 rows
- RESIZED bounty/inbox/work_queue.csv: 73,987 bytes, 327 rows -> 12,426 bytes, 51 rows
- RESIZED bounty/rules/expansion/towns/new-canaan_rules.json: 6,071 bytes, 16 keys -> 9,139 bytes, 19 keys
- RESIZED bounty/rules/input_reasons.json: 2,464 bytes, 2 keys -> 2,994 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 333 -> 593 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/work_queue.csv: 327 -> 51 rows; named reason (Claude, recording the Dec 25 queue burn-down waves (Muse, relayed via Nikko), 2026-12-25): work queue burn-down Dec 25: entries cleared as their finished rows were filed to evaluated.csv (Bronx, Brooklyn, Queens/Manhattan/Staten Island, Westchester, Fairfield County, North Jersey waves) and three identity closures recorded; the queue holds only unfinished work, so the shrink is the work done, not a truncation
PASS: 200 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
