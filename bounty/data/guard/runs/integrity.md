# Guarded run: integrity (2026-12-17T14:49:47Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T14:34:23Z at code dd30e3f3. Inputs watched: 538 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/offmarket.csv: 251,059 bytes, 257 rows -> 263,372 bytes, 266 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 60 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
