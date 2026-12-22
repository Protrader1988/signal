# Guarded run: diligence (2026-12-22T12:54:30Z)

## Input changes since last run (diligence)

Last run: 2026-12-22T12:27:15Z at code 573ab733a. Inputs watched: 165 files under bounty/inbox/live_deals.csv, bounty/data/briefs.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/data/briefs/2023450018.md (40,200 bytes)
- RESIZED bounty/data/briefs/2030960003_2030960005_2030960006_2030960008_2030960009.md: 49,126 bytes -> 52,163 bytes
- RESIZED bounty/data/briefs/2030960005_2030960006_2030960008_2030960009.md: 44,161 bytes -> 46,830 bytes
- RESIZED bounty/data/briefs/acceptance.json: 3,495 bytes, 4 keys -> 3,456 bytes, 4 keys

## Input-size guard (diligence)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 5 inputs within the rule

## Result (diligence)

OK: exit 0; outputs verified (1 declared)
