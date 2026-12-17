# Guarded run: full_run (2026-12-17T18:01:18Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T17:13:09Z at code 6a57f4f62. Inputs watched: 664 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/rules-norwalk-2026-12-16.csv (39,441 bytes, 12 rows)
- ADDED bounty/inbox/rules-stamford-2026-12-16.csv (121,915 bytes, 34 rows)
- RESIZED bounty/inbox/rules.csv: 206,530 bytes, 125 rows -> 367,332 bytes, 171 rows
- RESIZED bounty/rules/input_reasons.json: 297 bytes, 2 keys -> 521 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/rules.csv: 125 -> 171 rows; named reason (inbox_append (manifest), 2026-12-17): rules 2026-12-16: 46 rows appended through the chunked route (2 parts)
PASS: 181 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
