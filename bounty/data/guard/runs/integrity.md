# Guarded run: integrity (2026-12-24T23:13:33Z)

## Input changes since last run (integrity)

Last run: 2026-12-24T22:48:08Z at code 9a447513. Inputs watched: 650 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/maps/new-castle/README.md (9,915 bytes)
- ADDED bounty/inbox/maps/pelham/README.md (8,120 bytes)
- ADDED bounty/inbox/maps/pleasantville/README.md (8,942 bytes)
- ADDED bounty/inbox/maps/rye/README.md (10,699 bytes)
- ADDED bounty/inbox/maps/sleepy-hollow/README.md (8,122 bytes)
- RESIZED bounty/inbox/maps/harrison/README.md: 11,167 bytes -> 14,167 bytes
- RESIZED bounty/inbox/maps/mamaroneck-town/README.md: 14,997 bytes -> 19,616 bytes

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 67 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
