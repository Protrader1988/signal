# Guarded run: full_run (2027-01-02T15:18:49Z)

## Input changes since last run (full_run)

Last run: 2027-01-02T13:11:10Z at code 3065e0131c. Inputs watched: 859 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/finder_candidates.csv: 7,512,421 bytes, 13,017 rows -> 8,613,007 bytes, 13,017 rows
- RESIZED bounty/inbox/work_queue.csv: 143,594 bytes, 278 rows -> 147,447 bytes, 291 rows
- RESIZED bounty/rules/bronx.json: 2,808 bytes, 14 keys -> 2,743 bytes, 14 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 793 -> 795 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
