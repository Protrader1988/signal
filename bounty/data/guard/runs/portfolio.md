# Guarded run: portfolio (2026-12-23T05:13:00Z)

## Input changes since last run (portfolio)

Last run: 2026-12-22T14:14:02Z at code 4313773d. Inputs watched: 502 files under bounty/data/briefs/briefs.csv, bounty/data/offmarket/index.csv, bounty/data/offmarket/top.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/briefs/briefs.csv: 173,703 bytes, 161 rows -> 176,260 bytes, 161 rows
- RESIZED bounty/data/offmarket/index.csv: 6,528,564 bytes, 12,852 rows -> 6,720,834 bytes, 12,852 rows

## Input-size guard (portfolio)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 3 inputs within the rule

## Result (portfolio)

OK: exit 0; outputs verified (2 declared)
