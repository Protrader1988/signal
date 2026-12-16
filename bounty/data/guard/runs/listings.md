# Guarded run: listings (2026-12-16T06:33:25Z)

## Input changes since last run (listings)

Last run: no previous run at code n/a. Inputs watched: 4 files under bounty/data/nyc_deals.json, bounty/data/nys_deals.json, bounty/data/ct_deals.json, bounty/data/nj_deals.json.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 4 input files recorded.
- ADDED bounty/data/ct_deals.json (352 bytes, 3 keys)
- ADDED bounty/data/nj_deals.json (326 bytes, 3 keys)
- ADDED bounty/data/nyc_deals.json (241 bytes, 4 keys)
- ADDED bounty/data/nys_deals.json (313 bytes, 3 keys)

## Input-size guard (listings)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 4 inputs within the rule (baseline run)

## Result (listings)

OK: exit 0; outputs verified (2 declared)
