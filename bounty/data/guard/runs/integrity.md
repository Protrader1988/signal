# Guarded run: integrity (2026-12-24T12:53:28Z)

## Input changes since last run (integrity)

Last run: 2026-12-23T22:42:56Z at code a590b03f. Inputs watched: 597 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/claude-paste-full-verification-program-2026-12-23.md (4,002 bytes)
- ADDED bounty/inbox/danbury-dtod-story-analysis-2026-12-23.md (24,217 bytes)
- ADDED bounty/inbox/maps/bedford/README.md (5,096 bytes)
- ADDED bounty/inbox/maps/bedford/bedford-consolidated-zoning-map-2023-email200.pdf (4,861,480 bytes)
- ADDED bounty/inbox/maps/bronxville/README.md (4,718 bytes)
- ADDED bounty/inbox/maps/bronxville/bronxville-zoning-map-ch310-attachment1.pdf (2,886,187 bytes)
- ADDED bounty/inbox/maps/eastchester/README.md (3,981 bytes)
- ADDED bounty/inbox/maps/eastchester/eastchester-zoning-map-adopted-1955-draft-2012.pdf (346,419 bytes)
- ADDED bounty/inbox/maps/elmsford/README.md (2,953 bytes)
- ADDED bounty/inbox/maps/harrison/README.md (2,865 bytes)
- ADDED bounty/inbox/maps/hastings-on-hudson/README.md (5,384 bytes)
- ADDED bounty/inbox/maps/hastings-on-hudson/hastings-on-hudson-zoning-map-2004.pdf (1,179,883 bytes)
- RESIZED bounty/inbox/evaluated.csv: 377,160 bytes, 617 rows -> 385,897 bytes, 627 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 617 -> 627 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 66 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
