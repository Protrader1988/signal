# Guarded run: envelope_batch (2026-12-20T15:37:28Z)

## Input changes since last run (envelope_batch)

Last run: 2026-12-20T14:11:51Z at code ad11121a9. Inputs watched: 28 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 564,935 bytes, 110 rows -> 592,118 bytes, 115 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 21 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
