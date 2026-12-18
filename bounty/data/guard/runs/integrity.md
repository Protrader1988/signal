# Guarded run: integrity (2026-12-18T16:23:40Z)

## Input changes since last run (integrity)

Last run: 2026-12-18T16:15:07Z at code 1fb15f94. Inputs watched: 574 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/screen-2026-12-18.csv (38,369 bytes, 39 rows)
- ADDED bounty/inbox/screen.csv (35,989 bytes, 39 rows)
- REMOVED bounty/inbox/screen_new.csv (was 35,989 bytes, 39 rows)

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 67 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
