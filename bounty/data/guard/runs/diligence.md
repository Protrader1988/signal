# Guarded run: diligence (2026-12-20T17:49:26Z)

## Input changes since last run (diligence)

Last run: 2026-12-20T15:43:07Z at code 9027d6109. Inputs watched: 161 files under bounty/inbox/live_deals.csv, bounty/data/briefs.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/data/briefs/2030550053_2030550056_2030550057.md (43,876 bytes)
- ADDED bounty/data/briefs/2031860078_2031860079_2031860080.md (41,147 bytes)
- ADDED bounty/data/briefs/2046570077.md (35,409 bytes)
- RESIZED bounty/data/briefs/briefs.csv: 164,566 bytes, 154 rows -> 167,177 bytes, 157 rows
- RESIZED bounty/data/briefs/index.json: 386,577 bytes, 154 keys -> 393,602 bytes, 157 keys

## Input-size guard (diligence)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 5 inputs within the rule

## Result (diligence)

OK: exit 0; outputs verified (1 declared)
