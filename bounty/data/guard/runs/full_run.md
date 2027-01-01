# Guarded run: full_run (2027-01-01T20:57:34Z)

## Input changes since last run (full_run)

Last run: 2027-01-01T18:10:08Z at code 721f5e4030. Inputs watched: 859 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- No input file added, removed or resized.

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 786 -> 789 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 202 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
