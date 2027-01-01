# Guarded run: full_run (2027-01-01T01:37:40Z)

## Input changes since last run (full_run)

Last run: 2026-12-27T17:29:17Z at code dcde8c38f6. Inputs watched: 859 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/audit-fixes-2026-12-31.md (20,910 bytes)
- RESIZED bounty/inbox/comps.csv: 7,470 bytes, 36 rows -> 8,764 bytes, 43 rows
- RESIZED bounty/inbox/evaluated.csv: 738,283 bytes, 672 rows -> 857,389 bytes, 776 rows
- RESIZED bounty/inbox/listings.csv: 63,497 bytes, 92 rows -> 65,600 bytes, 93 rows
- RESIZED bounty/inbox/offmarket.csv: 446,137 bytes, 346 rows -> 517,672 bytes, 389 rows
- RESIZED bounty/inbox/pipeline.csv: 13,726 bytes, 40 rows -> 14,089 bytes, 41 rows
- RESIZED bounty/inbox/precedents.csv: 21,326 bytes, 46 rows -> 104,583 bytes, 222 rows
- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 38,181 bytes -> 39,980 bytes
- RESIZED bounty/inbox/rules.csv: 478,057 bytes, 228 rows -> 1,599,990 bytes, 1,089 rows
- RESIZED bounty/inbox/screen.csv: 48,653 bytes, 52 rows -> 48,047 bytes, 51 rows
- RESIZED bounty/inbox/work_queue.csv: 25,925 bytes, 25 rows -> 129,719 bytes, 227 rows
- RESIZED bounty/inbox/zoning.csv: 641,440 bytes, 122 rows -> 673,433 bytes, 130 rows
- RESIZED bounty/rules/input_reasons.json: 12,088 bytes, 2 keys -> 14,044 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 672 -> 776 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/precedents.csv: 46 -> 222 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/rules.csv: 228 -> 1,089 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/work_queue.csv: 25 -> 227 rows; named reason (Claude, recording Nikko's Dec 31 audit fixes, 2026-12-31): work queue 2026-12-30/31: Muse's recheck, broker-sweep, audit and supervisor waves (commits 2d5e1923, bc04c4bd, caaa54a2, fc784c48, b381e5ce) took the queue from 25 to 159 rows, then the Dec 31 audit filed 68 re-check items from the integrity report (stale listings, unverified Bronx comps, the 4638 White Plains Rd alias BBL); open work added on purpose, not a runaway fetch. Matches only 227 rows; once a run succeeds the guard pins this as the new baseline
PASS: 201 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
