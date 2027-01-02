# Guarded run: nyc_scan (2027-01-02T03:48:51Z)

## Input changes since last run (nyc_scan)

Last run: 2027-01-01T18:25:02Z at code 7a79c751. Inputs watched: 2 files under bounty/data/history.json, bounty/data/zoning_radar.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/zoning_radar.json: 356,653 bytes, 6 keys -> 333,106 bytes, 6 keys

## Input-size guard (nyc_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 2 inputs within the rule

## Result (nyc_scan)

OK: exit 0; outputs verified (3 declared)
