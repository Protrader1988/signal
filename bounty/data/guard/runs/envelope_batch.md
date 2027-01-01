# Guarded run: envelope_batch (2027-01-01T01:31:51Z)

## Input changes since last run (envelope_batch)

Last run: 2026-12-27T17:21:54Z at code dcde8c38f6. Inputs watched: 29 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 641,440 bytes, 122 rows -> 672,276 bytes, 130 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
