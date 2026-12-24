# Guarded run: listing_hunter (2026-12-24T16:05:25Z)

## Input changes since last run (listing_hunter)

Last run: 2026-12-24T14:16:32Z at code 5d1916b3. Inputs watched: 4 files under bounty/data/hunter_config.json, bounty/data/feasibility_sites.json, bounty/data/hunter_seen.json, bounty/rules/standing_corrections.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/feasibility_sites.json: 80,452 bytes, 2 keys -> 81,778 bytes, 2 keys
- RESIZED bounty/data/hunter_seen.json: 12,404 bytes, 80 keys -> 12,542 bytes, 81 keys

## Input-size guard (listing_hunter)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 4 inputs within the rule

## Result (listing_hunter)

OK: exit 0; outputs verified (2 declared)
