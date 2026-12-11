# Rye GIS source captures — read Dec 10–11, 2026 (browser reads of the live REST endpoints)

## 1. County zoning layer — the per-parcel district source (zoning side)

Service: Westchester County GIS, `MappingWestchesterCounty` MapServer, **Layer 83 "Zoning Districts"**
URL: https://giswww.westchestergov.com/ArcGIS/rest/services/MappingWestchesterCounty/MapServer/83
Service Item Id: cd8e755bcc334414a9ff0431f0e95174. Copyright: Westchester County Department of Planning.

Layer description (verbatim substance): "a compilation of local zoning districts … based on zoning information compiled and digitized from each of Westchester's 43 municipalities between 2011 and 2023. It is important to note that it is **not an officially adopted map of local zoning**, but rather a depiction — or 'snapshot' — of local zoning at the time of compilation … Selected updates were completed … in 2015 and 2016 for the municipalities of **Rye City**, Town of North Castle, Village of Mamaroneck and Port Chester. Updates for the City of Mount Vernon were completed in April 2021. In 2022/2023 … updated: Ardsley, Dobbs Ferry, Greenburgh, Lewisboro, Mount Pleasant, North Salem, New Castle, Village of Ossining, and Peekskill. Updates for Briarcliff Manor and Buchanan were made in 2024."

Fields: OBJECTID, STORIES, BLDG_COVER, TOT_COVERA, MUN (3-char municipality code), GENCODE, SHAPE, ACRES, OVERLAY, ZONE_NAME, GENZDESC, ZONING, YEARUPDATED. MaxRecordCount 1000. Supports advanced queries / statistics / distinct.

Municipality codes confirmed by distinct-value query (`MUN LIKE 'RY%'`): **RYC = City of Rye**, RYB = Village of Rye Brook. (Town of Rye parcels are a separate layer, 457 — do not use for the City.)

### Rye City (MUN='RYC') polygon inventory — statistics query, group by ZONING, run Dec 11, 2026
All 95 polygons carry YEARUPDATED = **2016**. OVERLAY field blank throughout (the §197-2C parking districts A/B/C are NOT carried in this layer).

| ZONING | Polygons | Acres |
|---|---|---|
| B-1 | 12 | 58.34 |
| B-2 | 1 | 26.97 |
| B-3 | 1 | 7.18 |
| B-4 | 4 | 162.57 |
| B-5 | 1 | 33.78 |
| B-6 | 2 | 22.73 |
| B-7 | 1 | 2.32 |
| C | 3 | 354.49 |
| MC | 2 | 100.71 |
| R-1 | 8 | 814.88 |
| R-2 | 7 | 845.90 |
| R-3 | 13 | 432.41 |
| R-4 | 8 | 261.24 |
| R-5 | 8 | 415.79 |
| R-6 | 1 | 22.65 |
| RA-1 | 3 | 8.19 |
| RA-2 | 4 | 16.59 |
| RA-3 | 4 | 46.68 |
| RA-4 | 2 | 26.36 |
| RA-5 | 2 | 4.37 |
| RFWP | 1 | 14.83 |
| RS | 2 | 44.94 |
| RT | 3 | 35.95 |
| WR | 2 | 286.06 |
| **Total** | **95** | **≈4,046** |

**Districts in the code with NO polygon in the county layer: RA-6, LPD, LPD-A** (24 of 26 code districts present). RA-6 was created 12-2-2015 by L.L. No. 1-2016 — at/after the county's 2016 Rye capture; LPD/LPD-A (Jay Heritage Center site) presumably sit inside another class polygon. Both are named build-time checks in the memo (§5, G4).

A second county compilation exists on ArcGIS Online (org XKEHpOulfycN9cGC): `wczoneupdate22` FeatureServer (same description family, compiled 2011–2020, Rye City updated 2015/2016, data last edited 11/17/2022) and `TUC_ZoneeCode`. Layer 83 is the current county service of record; the AGOL copies are older duplicates, not a second source.

## 2. County parcel layer — the per-parcel source (parcel side)

Service: Westchester County GIS, `MunicipalTaxParcels_Query` MapServer, **Layer 456 "Rye City Parcels"**
URL: https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer/456
Service Item Id: e66ae8dfd26b46339f3b07d5584be804. Service description: municipal tax parcel service for all 43 Westchester municipalities; "Data last updated: **April 2025**"; parcel data provided by each municipality; county disclaimer that authoritative tax maps reside with the local assessor.
**Parcel count for the City of Rye: 4,972** (returnCountOnly query, Dec 11, 2026).

Fields: MUNNAME, SWIS, SBL, PRINTKEY, PROPADDRESS, PROPAPT, PROPCITY, PROPZIP, OWNERNAME, OWNERADDRESS, OWNERCITY, OWNERSTATE, OWNERZIP, PROPERTYCLASS, SHAPE, SHAPE.AREA, SHAPE.LEN, RESERVED, CITYTOWN_NAME, CITYTOWN_SWIS, LOC_ST_NBR, LOC_STREET, SCHOOL_CODE, SCHOOL_NAME, STATE, MUN, OBJECTID_1, OBJECTID, SWISSBL. MaxRecordCount 2000. Labels: PROPADDRESS + PRINTKEY.

Rye tax-map designations are Section-Block-Lot (e.g. 146.10-1-66; 139.19-3-12), matching the SBL/PRINTKEY fields. Join method: spatial join of Layer 456 parcels to Layer 83 zoning polygons (same county service family, same spatial reference 102715 / NAD83 NY Long Island ft), exactly as the White Plains / Port Chester / New Rochelle builds used their county parcel layers (465 / 450 / 400 in this same service).

## 3. City-side GIS hunt (routes logged)

- ryeny.gov Building Department "Remote City Services" page lists "**Online property mapping and zoning information**" as an external online service — the link target is not exposed in the page's fetched text (CivicPlus page, crawled copy dated 2026-08-02). The destination (county viewer vs. vendor) is a named live-browser follow-up (memo §5, G5).
- No City of Rye ArcGIS Online organization, hosted zoning service, or vendor-hosted (LiRo/Schneider/GeoCove-type) service for Rye was surfaced by web searches run Dec 10–11, 2026 (queries: Rye NY zoning GIS ArcGIS; ryeny.gov planning/zoning map; Westchester parcels/zoning services). The New Rochelle lesson was applied: searches were run against ArcGIS service directories and the county org (XKEHpOulfycN9cGC), not just city pages. Result stands as searched-and-not-found, with the Building Department link target as the one untested route.
- No City-published zoning map PDF was located on ryeny.gov (DocumentCenter / showpublisheddocument results returned agendas, notices and the 1985 Development Plan only).
