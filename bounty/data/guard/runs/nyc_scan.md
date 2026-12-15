# Guarded run: nyc_scan (2026-12-15T12:56:00Z)

## Input changes since last run (nyc_scan)

Last run: no previous run at code n/a. Inputs watched: 2 files under bounty/data/history.json, bounty/data/zoning_radar.json.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 2 input files recorded.
- ADDED bounty/data/history.json (469,674 bytes, 7,534 keys)
- ADDED bounty/data/zoning_radar.json (356,773 bytes, 6 keys)

## Input-size guard (nyc_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 2 inputs within the rule (baseline run)

## Result (nyc_scan)

OK: exit 0; outputs verified (3 declared)
