# Guarded run: full_run (2026-12-17T18:08:19Z)

## Input changes since last run (full_run)

Last run: 2026-12-17T17:54:23Z at code 27b8bccc0. Inputs watched: 667 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- RESIZED bounty/rules/expansion/town_scope_draft.json: 37,814 bytes, 8 keys -> 39,878 bytes, 8 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/rules.csv: 125 -> 171 rows; named reason (inbox_append (manifest), 2026-12-17): rules 2026-12-16: 46 rows appended through the chunked route (2 parts)
PASS: 181 inputs within the rule

## Result (full_run)

OK: exit 0; outputs verified (4 declared)
