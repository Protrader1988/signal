# Guarded run: inbox_append (2026-12-17T17:50:12Z)

## Input changes since last run (inbox_append)

Last run: no previous run at code n/a. Inputs watched: 3 files under bounty/inbox/_append.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 3 input files recorded.
- ADDED bounty/inbox/_append/rules-2026-12-16/manifest.json (301 bytes, 6 keys)
- ADDED bounty/inbox/_append/rules-2026-12-16/part-01.csv (121,915 bytes, 34 rows)
- ADDED bounty/inbox/_append/rules-2026-12-16/part-02.csv (39,441 bytes, 12 rows)

## Input-size guard (inbox_append)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 4 inputs within the rule (baseline run)

## Result (inbox_append)

OK: exit 0; outputs verified (9 declared)
