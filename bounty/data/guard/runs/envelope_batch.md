# Guarded run: envelope_batch (2027-01-02T15:30:17Z)

## Input changes since last run (envelope_batch)

Last run: 2027-01-02T13:03:14Z at code 3065e0131c. Inputs watched: 29 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 672,205 bytes, 130 rows -> 686,165 bytes, 133 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
