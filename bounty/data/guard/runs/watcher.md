# Guarded run: watcher (2027-01-01T18:25:12Z)

## Input changes since last run (watcher)

Last run: 2027-01-01T01:33:45Z at code 75378d14. Inputs watched: 29 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/inbox/status.csv, bounty/data/watch_state.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/watch_state.json: 1,097,281 bytes, 3 keys -> 1,023,314 bytes, 3 keys

## Input-size guard (watcher)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (watcher)

OK: exit 0; outputs verified (3 declared)
