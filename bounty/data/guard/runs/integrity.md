# Guarded run: integrity (2026-12-25T17:29:32Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T16:38:52Z at code e96dc6d9. Inputs watched: 721 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/work_queue.csv (67,604 bytes, 319 rows)
- RESIZED bounty/inbox/evaluated.csv: 447,751 bytes, 674 rows -> 250,359 bytes, 311 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 674 -> 311 rows; named reason (Claude, recording Nikko's workability ruling (Dec 25, 2026), 2026-12-25): workability sweep: UNVERIFIABLE abolished as a verdict; 319 unfinished rows moved to bounty/inbox/work_queue.csv, 44 superseded rows removed (finished later rows exist), 311 rows remain under the five statuses; an intended move, not a truncation
PASS: 74 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
