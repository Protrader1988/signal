# Guarded run: snapshot_build (2026-12-16T19:24:59Z)

## Input changes since last run (snapshot_build)

Last run: 2026-12-16T04:16:00Z at code 070e54aa. Inputs watched: 620 files under bounty/inbox, bounty/data/*.csv, bounty/data/nyc_deals.json, bounty/data/onmarket_watch.json, bounty/data/letters.json, bounty/data/feasibility.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 9,534 bytes, 39 rows -> 33,875 bytes, 102 rows
- RESIZED bounty/inbox/listings.csv: 37,930 bytes, 76 rows -> 39,280 bytes, 79 rows
- RESIZED bounty/inbox/offmarket.csv: 240,825 bytes, 249 rows -> 251,059 bytes, 257 rows
- RESIZED bounty/inbox/precedents.csv: 12,346 bytes, 29 rows -> 17,462 bytes, 39 rows
- RESIZED bounty/inbox/zoning.csv: 525,354 bytes, 105 rows -> 545,194 bytes, 108 rows

## Input-size guard (snapshot_build)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 39 -> 102 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 150 inputs within the rule

## Result (snapshot_build)

OK: exit 0; outputs verified (2 declared)
