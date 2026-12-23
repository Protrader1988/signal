# Guarded run: integrity (2026-12-23T18:14:33Z)

## Input changes since last run (integrity)

Last run: 2026-12-23T04:18:59Z at code 19be0c51. Inputs watched: 581 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/inbox/evaluated.csv: 332,357 bytes, 560 rows -> 377,160 bytes, 617 rows
- RESIZED bounty/inbox/offmarket.csv: 385,538 bytes, 311 rows -> 398,865 bytes, 319 rows
- RESIZED bounty/inbox/rules.csv: 367,511 bytes, 171 rows -> 476,503 bytes, 226 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 560 -> 617 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/rules.csv: 171 -> 226 rows; named reason (Claude, recording the Dec 23 consolidated paste (Muse, relayed via Nikko), 2026-12-23): rules 2026-12-23: 55 rows appended (Westport CT 28, Darien CT 27), commit 83a62b35d
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
