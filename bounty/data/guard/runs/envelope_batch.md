# Guarded run: envelope_batch (2026-12-26T13:21:46Z)

## Input changes since last run (envelope_batch)

Last run: 2026-12-26T04:46:07Z at code 728bb1c421. Inputs watched: 29 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 625,776 bytes, 121 rows -> 633,040 bytes, 121 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
