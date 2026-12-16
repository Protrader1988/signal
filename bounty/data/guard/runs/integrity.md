# Guarded run: integrity (2026-12-16T03:00:08Z)

## Input changes since last run (integrity)

Last run: 2026-12-16T00:46:30Z at code 0d62f8a9. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/_schema.json: 2,668 bytes, 11 keys -> 2,909 bytes, 12 keys

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
