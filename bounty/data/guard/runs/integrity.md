# Guarded run: integrity (2026-12-25T01:06:04Z)

## Input changes since last run (integrity)

Last run: 2026-12-25T00:27:23Z at code 9d32a7e1. Inputs watched: 670 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/claude-paste-send-this-one-2026-12-24.md (8,982 bytes)
- ADDED bounty/inbox/maps/bridgeport/README.md (3,095 bytes)
- ADDED bounty/inbox/maps/bridgeport/bridgeport-official-zoning-map-effective-2022-01-01.pdf (8,142,188 bytes)
- ADDED bounty/inbox/maps/hoboken/README.md (2,708 bytes)
- ADDED bounty/inbox/maps/hoboken/hoboken-zoning-map-adopted-2020-02-05-block.pdf (1,799,213 bytes)
- ADDED bounty/inbox/maps/hoboken/hoboken-zoning-map-adopted-2020-02-05-parcels.pdf (1,716,178 bytes)
- ADDED bounty/inbox/maps/new-canaan/README.md (2,891 bytes)
- ADDED bounty/inbox/maps/new-canaan/new-canaan-zoning-map-eff-2021-08-30-upd-2023-03-01.pdf (3,105,336 bytes)
- ADDED bounty/inbox/maps/newark/README.md (3,270 bytes)
- ADDED bounty/inbox/maps/newark/newark-appendix-41a2-zoning-maps-adopted-2023-11-01.pdf (4,473,811 bytes)
- ADDED bounty/inbox/maps/norwalk/README.md (3,351 bytes)
- ADDED bounty/inbox/maps/norwalk/norwalk-zoning-map-effective-2026-10-16-documentcenter-32441.pdf (4,159,491 bytes)
- ADDED bounty/inbox/maps/sleepy-hollow/correction-ll8-2026-paste-2026-12-24.md (804 bytes)
- ADDED bounty/inbox/maps/westport/README.md (3,746 bytes)
- ADDED bounty/inbox/maps/westport/westport-zoning-layer58-snapshot.geojson (726,436 bytes)

## Input-size guard (integrity)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 637 -> 638 rows; append-only log (growth expected; a shrink still stops the job)
PASS: 67 inputs within the rule

## Result (integrity)

OK: exit 0; outputs verified (3 declared)
