# Guarded run: listing_hunter (2027-01-01T18:06:27Z)

## Input changes since last run (listing_hunter)

Last run: 2027-01-01T18:03:34Z at code 721f5e40. Inputs watched: 4 files under bounty/data/hunter_config.json, bounty/data/feasibility_sites.json, bounty/data/hunter_seen.json, bounty/rules/standing_corrections.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/feasibility_sites.json: 93,648 bytes, 2 keys -> 94,848 bytes, 2 keys
- RESIZED bounty/data/hunter_seen.json: 13,737 bytes, 88 keys -> 13,876 bytes, 89 keys

## Input-size guard (listing_hunter)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 4 inputs within the rule

## Result (listing_hunter)

OK: exit 0; outputs verified (2 declared)
