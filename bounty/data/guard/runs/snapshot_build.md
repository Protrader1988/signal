# Guarded run: snapshot_build (2026-12-16T03:00:07Z)

## Input changes since last run (snapshot_build)

Last run: 2026-12-15T12:54:03Z at code 10e1b8e6. Inputs watched: 620 files under bounty/inbox, bounty/data/*.csv, bounty/data/nyc_deals.json, bounty/data/onmarket_watch.json, bounty/data/letters.json, bounty/data/feasibility.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/evaluated.csv (9,534 bytes, 39 rows)
- RESIZED bounty/inbox/_schema.json: 2,668 bytes, 11 keys -> 2,909 bytes, 12 keys
- RESIZED bounty/inbox/offmarket.csv: 230,864 bytes, 241 rows -> 240,825 bytes, 249 rows

## Input-size guard (snapshot_build)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 150 inputs within the rule

## Result (snapshot_build)

OK: exit 0; outputs verified (2 declared)
