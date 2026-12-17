# Guarded run: hidden_potential (2026-12-17T17:57:41Z)

## Input changes since last run (hidden_potential)

Last run: 2026-12-17T17:10:38Z at code 6a57f4f6. Inputs watched: 112 files under bounty/data/onmarket_watch.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/rules/expansion/towns/fort-lee_snapshot.json (1,079 bytes, 5 keys)
- ADDED bounty/rules/expansion/towns/weehawken_rules.json (5,158 bytes, 18 keys)
- ADDED bounty/rules/expansion/towns/weehawken_snapshot.json (1,357 bytes, 4 keys)
- RESIZED bounty/rules/expansion/town_scope_draft.json: 37,814 bytes, 8 keys -> 39,878 bytes, 8 keys
- RESIZED bounty/rules/expansion/towns/clifton_snapshot.json: 1,102 bytes, 3 keys -> 1,133 bytes, 4 keys
- RESIZED bounty/rules/expansion/towns/edgewater_snapshot.json: 1,074 bytes, 4 keys -> 1,105 bytes, 5 keys

## Input-size guard (hidden_potential)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 112 inputs within the rule

## Result (hidden_potential)

OK: exit 0; outputs verified (1 declared)
