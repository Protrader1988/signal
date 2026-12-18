# Guarded run: integrity (2026-12-18T11:39:14Z)

## Input changes since last run (integrity)

Last run: 2026-12-17T18:32:15Z at code eb8e3889. Inputs watched: 551 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 64,707 bytes, 135 rows -> 71,302 bytes, 144 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 135 -> 144 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 63 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
