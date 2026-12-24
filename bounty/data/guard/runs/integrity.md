# Guarded run: integrity (2026-12-24T19:27:29Z)

## Input changes since last run (integrity)

Last run: 2026-12-24T18:16:29Z at code bb189e18. Inputs watched: 613 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/maps/greenburgh/greenburgh-zoning-map-2024-05-08-wayback.pdf (7,120,355 bytes)
- ADDED bounty/inbox/maps/larchmont/larchmont-map-of-village-of-larchmont-1955-rev-jan-24-2000.pdf (15,452,145 bytes)
- ADDED bounty/inbox/maps/mount-kisco/mount-kisco-zoning-map-rev-2019-08-05.pdf (980,243 bytes)
- ADDED bounty/inbox/maps/north-castle/north-castle-zoning-map-june-2023-certified.pdf (8,414,336 bytes)
- ADDED bounty/inbox/maps/ossining/ossining-town-zoning-map-rev-2014-08-26.pdf (681,235 bytes)
- ADDED bounty/inbox/maps/scarsdale/scarsdale-official-zoning-map-effective-2019-05-01.pdf (1,675,469 bytes)
- ADDED bounty/inbox/maps/somers/somers-town-of-somers-zoning-map-1959-rev-jul-9-2015.pdf (1,375,781 bytes)
- ADDED bounty/inbox/maps/tarrytown/tarrytown-official-zoning-map-ll7-2001-sheet-2019.pdf (1,204,681 bytes)
- ADDED bounty/inbox/maps/tuckahoe/tuckahoe-zoning-map-of-the-incorporated-village-of-tuckahoe-2014-adopted-jul-14-2014.pdf (3,713,196 bytes)
- ADDED bounty/inbox/maps/yorktown-current/yorktown-ch300-attachment-5-appendix-e-yorktown-heights-pdd-boundary-supp84-dec2021.pdf (955,793 bytes)
- ADDED bounty/inbox/maps/yorktown-current/yorktown-ch300-attachment-6-appendix-f-lake-osceola-overlay-supp84-dec2021.pdf (597,530 bytes)
- ADDED bounty/inbox/maps/yorktown/yorktown-official-zoning-map-rev-nov-2018-approved-mar-26-2019.pdf (7,958,404 bytes)
- RESIZED bounty/snapshot/bx/corner_strip.csv: 620,669 bytes, 4,259 rows -> 644,475 bytes, 4,259 rows

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 636 -> 637 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 67 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
