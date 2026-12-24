# Claude paste: the 54 unexplained HELD rows resolved, 53 released, Dec 24, 2026

The 54 HELD rows in corner_strip.csv that were never on the held list are identified, classified and measured. Memo travels with this paste: corner-strip-held54-2026-12-24.md, one line per lot.

## What they were
corner_strip.csv carries 56 HELD rows; 2 are the named lots in corner_strip_held.md. The other 54 were never on the held list, so no manual pass ever picked them up: every pass worked from the held list. Their verify_notes carry only the raw automated failures (class counts across the 54 rows: V1 edge not parallel to the cross-street centerline, 30; V1 edge nearer the front-street centerline, 29; V2 lot and street on the same side of the picked edge, 12; V3 second-method share differs, 2; rows can carry several). All 54 are single-picked-edge failures; none records a missing polygon or centerline.

## Measurement result: 53 of 54 resolved
All 54 were run through the settled segment method (live DTM polygons via Socrata i38t-6if2, live DCM Street Center Line service, corridor test, width-stretch assignment), every resolved share corroborated by grid sampling within 0.0055 against the 0.03 tolerance. Two diagnostics are in the memo: at 2023920035 the chain is attributed to the nearer Brook Avenue feature (one wide-roadway boundary carried under both names at the junction), share 0.1373; at 2055760001 no Cross Bronx chain formed on the lot's boundary, so the strip is measured on its East Tremont and Dewey Avenue frontages, share 0.9817.

One lot stays held: 2059240518 (6 Ploughmans Bush). No boundary segment lies on the Independence Avenue street line: its nearest edges run 61 to 80 degrees to the live centerline (side lines of a lot meeting the avenue at a skew), and the only pieces within 35 degrees sit 127 to 159 ft from the centerline, beyond the 100 ft width plus 25 ft. No street line can be built from its own boundary, and the centerline-offset alternative is the discarded basis. Add it to corner_strip_held.md with that reason: the held list then carries 3 lots.

## Figure impact, for your check
A HELD row prices the corner strip on the legacy rule (corner coverage = min(PLUTO frontage, 100) / PLUTO frontage). Compared lot by lot: 34 of the 53 change nothing (measured share 1.0000, legacy 1.0000). 19 move, deltas from -0.4251 (2042550001, Rhinelander Ave) to +0.6151 (2059150070, Independence Ave), each listed in the memo with its CSV unapplied share beside it; on those, the envelope figure moves wherever the district has a ZR section 23-22 wide-street row and the union with the front and rear strips does not already saturate the lot. Report the BSF and unit deltas from the rebuild as usual.

After this release, 3 of the 4,259 corner-strip rows remain on the legacy rule: 2059240518 and the two named lots, each with its reason on record.
