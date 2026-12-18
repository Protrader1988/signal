# Guarded run: offmarket (2026-12-18T22:41:06Z)

## Input changes since last run (offmarket)

Last run: 2026-12-18T22:02:39Z at code 9694299e. Inputs watched: 179 files under bounty/data/finder_candidates.csv, bounty/data/universe_exceptions.csv, bounty/data/briefs, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/data/finder_candidates.csv: 3,653,541 bytes, 13,012 rows -> 3,847,172 bytes, 13,012 rows

## Input-size guard (offmarket)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 24 inputs within the rule

## Result (offmarket)

FAILED (exit -9): every declared output restored byte-identical to its state before the run
