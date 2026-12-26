# Guarded run: integrity (2026-12-26T18:58:48Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T21:05:31Z at code b4aa8b59. Inputs watched: 723 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 431,311 bytes, 487 rows -> 714,446 bytes, 658 rows
- RESIZED bounty/inbox/listings.csv: 62,428 bytes, 96 rows -> 61,380 bytes, 94 rows
- RESIZED bounty/inbox/offmarket.csv: 427,880 bytes, 337 rows -> 445,778 bytes, 347 rows
- RESIZED bounty/inbox/screen.csv: 38,686 bytes, 39 rows -> 48,653 bytes, 52 rows
- RESIZED bounty/inbox/work_queue.csv: 37,469 bytes, 160 rows -> 17,517 bytes, 14 rows
- RESIZED bounty/inbox/zoning.csv: 625,776 bytes, 121 rows -> 633,040 bytes, 121 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 487 -> 658 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/work_queue.csv: 160 -> 14 rows; named reason (Claude, re-baselining the integrity guard (Muse, relayed via Nikko), 2026-12-26): integrity baseline re-set to the committed queue: the 160-row baseline is from the last successful integrity run (Dec 25, code b4aa8b59) and predates the Dec 25-26 burn-down (waves 1 and 2, document-items and NCNDA-elsewhere resolutions, Staten Island scope removals), each step committed and verified; the queue holds only unfinished work, so 14 rows is the work done, not a wipe. Matches only 14 rows; once this run succeeds the guard pins 14 as the new baseline and the 25% fail-closed rule applies from there
PASS: 75 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
