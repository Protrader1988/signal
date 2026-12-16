# Guarded run: nyc_scan (2026-12-16T04:50:57Z)

## Input changes since last run (nyc_scan)

Last run: 2026-12-16T03:02:06Z at code 945f033a. Inputs watched: 2 files under bounty/data/history.json, bounty/data/zoning_radar.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/zoning_radar.json: 350,831 bytes, 6 keys -> 357,896 bytes, 6 keys

## Input-size guard (nyc_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 2 inputs within the rule

## Result (nyc_scan)

OK: exit 0; outputs verified (3 declared)
