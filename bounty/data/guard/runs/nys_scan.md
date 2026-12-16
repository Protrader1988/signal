# Guarded run: nys_scan (2026-12-16T03:02:06Z)

## Input changes since last run (nys_scan)

Last run: 2026-12-15T12:56:00Z at code 10e1b8e6. Inputs watched: 109 files under bounty/data/history.json, bounty/rules/expansion.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 19,654 bytes, 8 keys -> 37,814 bytes, 8 keys

## Input-size guard (nys_scan)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 109 inputs within the rule

## Result (nys_scan)

OK: exit 0; outputs verified (3 declared)
