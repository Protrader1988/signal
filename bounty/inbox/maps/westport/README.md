# Westport, CT: adopted zoning map

## End state: FETCHED, in the form the code designates

Westport publishes no static adopted map sheet. Westport Zoning Regulations Section 4-2 designates the town GIS as the official map, so the official map was fetched as the town's own published GIS dataset (snapshot below). The 182 held briefs priced on the pre-adoption layer can now be checked against the official dataset.

## Adopting instrument and section

Zoning Regulations Section 4-1 establishes the zoning districts. Section 4-2 (Zoning Map) provides that the Official Building Zone Map adopted January 1, 1929 was replaced effective January 1, 2008 by the Official Zoning Map (Amendment #575) "utilizing the Town's GIS as a basis for developing said map," and that "Said map is hereby declared to be part of these regulations." The official map is therefore the town GIS zoning dataset itself, not a paper sheet.

## Routes tried

1. Municipal website (westportct.gov): Planning and Zoning pages and the Town GIS Map System page. The town's GIS is AxisGIS, run by CAI Technologies. No static adopted sheet PDF is posted.
2. DocumentCenter: Westport does not operate a CivicPlus DocumentCenter. Town documents sit on the town site and its agenda system; no map sheet found there.
3. Code publisher: the Zoning Regulations are hosted on EnCodePlus (encodeplus.com). Section 4-2 and Appendix C (amendment record) read there.
4. Municipal GIS portal: the AxisGIS Public web map is served from the town's ArcGIS Online organization (owner CAI_WestportCT). Its "Zoning" feature service (services5.arcgis.com/lxjwLyi2Sx6yHvMJ/arcgis/rest/services/Zoning/FeatureServer) carries the zoning districts as layer 58, "Westport Zoning," plus the overlay layers the regulations create (layer 53 Village District Overlay, layer 55 Inclusionary Housing Overlay District, layer 57 APOZ, CAM line and polygon layers).
5. Planning and Zoning Commission agenda packets and legal notices: used for the map amendments below.
6. Wayback Machine: CDX queries for westportct.gov zoning PDFs returned a 504 gateway error and an archive offline page. Route tried, no result; not needed, because the governing route (the code-designated GIS) succeeded.

## What is saved in this folder

westport-zoning-layer58-snapshot.geojson: a full snapshot of layer 58, "Westport Zoning," pulled from the town's official service on Dec 24, 2026. 109 district polygons, attribute field ZONE_. District codes present: AAA, AA, A, B, BCD, BCD/H, BCRR, BPD, CPD, DDD2, DDD3, DDD4, DOSRD 1, DOSRD 2, DOSRD 3, DOSRD1, DOSRD3, GBD, GBD/S, HDD, HSD, IHZ, MHP, MHZ, OSRD, PRD, R-AHZ, R-AHZ / W, R-RHOW, RBD, RORD1, RORD2, RORD3, RPOD, SV. The GBD/S polygons and the IHZ polygons show the dataset carries the post-2008 amendments, so the snapshot is current data, not the 2021 vintage.

## Post-2008 map amendments identified

1. Amendment #575: the GIS Official Zoning Map itself, effective January 1, 2008.
2. Village District Overlay District, Amendment #728 (2017, 79 properties in the town center area). The overlay is layer 53 of the town service.
3. GBD/SM map amendment: adopted December 12, 2022, effective January 12, 2023. Parcels include 2, 16, 36 and 40 Railroad Place and 601, 606 and 609 Riverside Avenue and neighboring lots. Shows in the dataset as GBD/S.
4. Map Amendment #873: CTMD-1 and CTMD-2 transit district overlays, adopted July 27, 2026.

The full amendment record is Appendix C of the Zoning Regulations; the current EnCodePlus edition runs through Amendment #877 (September 30, 2026).

## Notes for the check

Any district read for a Westport brief should be taken from this snapshot or from a fresh pull of the same service, never from the pre-adoption 2021 layer.
