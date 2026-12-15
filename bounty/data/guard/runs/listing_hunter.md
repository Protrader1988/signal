# Guarded run: listing_hunter (2026-12-15T14:33:45Z)

## Input changes since last run (listing_hunter)

Last run: no previous run at code n/a. Inputs watched: 4 files under bounty/data/hunter_config.json, bounty/data/feasibility_sites.json, bounty/data/hunter_seen.json, bounty/rules/standing_corrections.json.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 4 input files recorded.
- ADDED bounty/data/feasibility_sites.json (63,048 bytes, 2 keys)
- ADDED bounty/data/hunter_config.json (176 bytes, 4 keys)
- ADDED bounty/data/hunter_seen.json (10,194 bytes, 65 keys)
- ADDED bounty/rules/standing_corrections.json (796 bytes, 2 keys)

## Input-size guard (listing_hunter)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 4 inputs within the rule (baseline run)

## Result (listing_hunter)

OK: exit 0; outputs verified (2 declared)
