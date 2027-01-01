# Guarded run: integrity (2027-01-01T11:41:29Z)

## Input changes since last run (integrity)

Last run: 2027-01-01T01:31:39Z at code 75378d14. Inputs watched: 729 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- No input file added, removed or resized.

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 776 -> 778 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 76 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
