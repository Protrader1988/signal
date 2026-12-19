# Guarded run: envelope_batch (2026-12-19T15:33:40Z)

## Input changes since last run (envelope_batch)

Last run: 2026-12-19T13:39:03Z at code acc6eb151. Inputs watched: 28 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 546,011 bytes, 107 rows -> 564,127 bytes, 110 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 21 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
