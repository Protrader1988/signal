# Guarded run: integrity (2026-12-17T17:50:55Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T17:43:39Z at code 509095b4. Inputs watched: 541 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/rules.csv: 206,530 bytes, 125 rows -> 367,332 bytes, 171 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/rules.csv: 125 -> 171 rows; named reason (inbox_append (manifest), 2026-12-17): rules 2026-12-16: 46 rows appended through the chunked route (2 parts)
PASS: 63 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
