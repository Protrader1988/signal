# Guarded run: diligence (2026-12-22T04:57:59Z)

## Input changes since last run (diligence)

Last run: 2026-12-21T21:46:56Z at code 6c313a4e2. Inputs watched: 164 files under bounty/inbox/live_deals.csv, bounty/data/briefs.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/data/briefs/2030960006.md (36,324 bytes)
- ADDED bounty/data/briefs/2030960009.md (36,547 bytes)
- ADDED bounty/data/briefs/2042580016_2042580018.md (36,320 bytes)
- RESIZED bounty/data/briefs/2030960003_2030960005_2030960006_2030960008_2030960009.md: 46,941 bytes -> 48,644 bytes
- RESIZED bounty/data/briefs/2030960005_2030960006_2030960008_2030960009.md: 42,279 bytes -> 43,679 bytes
- RESIZED bounty/data/briefs/briefs.csv: 167,290 bytes, 157 rows -> 169,511 bytes, 160 rows
- RESIZED bounty/data/briefs/index.json: 393,742 bytes, 157 keys -> 400,298 bytes, 160 keys

## Input-size guard (diligence)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 5 inputs within the rule

## Result (diligence)

OK: exit 0; outputs verified (1 declared)
