# Guarded run: envelope_batch (2026-12-17T14:16:29Z)

## Input changes since last run (envelope_batch)

Last run: 2026-12-17T13:52:26Z at code 8572a8cbc. Inputs watched: 28 files under bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/zoning.csv: 545,194 bytes, 108 rows -> 525,232 bytes, 104 rows

## Input-size guard (envelope_batch)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 21 inputs within the rule

## Result (envelope_batch)

OK: exit 0; outputs verified (1 declared)
