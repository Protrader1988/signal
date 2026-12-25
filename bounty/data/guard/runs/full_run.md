# Guarded run: full_run (2026-12-25T17:28:33Z)

## Input changes since last run (full_run)

Last run: 2026-12-25T16:18:03Z at code 4e3318cdd2. Inputs watched: 851 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/work_queue.csv (67,604 bytes, 319 rows)
- RESIZED bounty/inbox/evaluated.csv: 421,538 bytes, 650 rows -> 250,359 bytes, 311 rows
- RESIZED bounty/rules/input_reasons.json: 2,025 bytes, 2 keys -> 2,464 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 650 -> 311 rows; named reason (Claude, recording Nikko's workability ruling (Dec 25, 2026), 2026-12-25): workability sweep: UNVERIFIABLE abolished as a verdict; 319 unfinished rows moved to bounty/inbox/work_queue.csv, 44 superseded rows removed (finished later rows exist), 311 rows remain under the five statuses; an intended move, not a truncation
PASS: 199 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
