# Guarded run: watcher (2026-12-17T15:39:56Z)

## Input changes since last run (watcher)

Last run: 2026-12-17T14:36:23Z at code dd30e3f3. Inputs watched: 28 files under bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/inbox/status.csv, bounty/data/watch_state.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/watch_state.json: 989,209 bytes, 3 keys -> 958,170 bytes, 3 keys

## Input-size guard (watcher)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 21 inputs within the rule

## Result (watcher)

OK: exit 0; outputs verified (3 declared)
