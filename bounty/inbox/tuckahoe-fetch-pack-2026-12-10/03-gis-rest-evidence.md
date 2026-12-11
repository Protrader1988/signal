# SOURCE CAPTURE 03 — GIS / ArcGIS REST evidence, Village of Tuckahoe
Queried December 10, 2026.

## A. Parcels — Westchester County MunicipalTaxParcels_Query (county MapServer)
- Service: https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer
- Service description: "This municipal tax parcel map service contains data for all 43
  municipalities in Westchester County... Authoritative and approved tax maps for this municipality
  ONLY reside with the local assessor."
- Document info: "Data last updated: **April 2025**." Service Item Id e66ae8dfd26b46339f3b07d5584be804.
- **Layer 464 = "Tuckahoe Parcels."** Count query (where=1=1, returnCountOnly): **1,984 parcels.**
- Layer 464 fields: SWIS, SBL, PRINTKEY, PROPADDRESS, PROPAPT, PROPCITY, PROPZIP, OWNERNAME,
  OWNERADDRESS, OWNERCITY, OWNERSTATE, OWNERZIP, PROPERTYCLASS, MUNNAME, SHAPE, SHAPE.AREA,
  SHAPE.LEN, RESERVED, CITYTOWN_NAME, CITYTOWN_SWIS, LOC_ST_NBR, LOC_STREET, SCHOOL_CODE,
  SCHOOL_NAME, STATE, MUN, OBJECTID. **No ZONING field** — district assignment is a spatial join.
- Layer extent: XMin 676171.47, YMin 769596.25, XMax 681768.13, YMax 776713.71 (SR 102715 / 2260).
- Note: direct curl from the fetch shell to this host returned no data (connection failure); the
  directory, layer page and count were read through the browser fetcher, which reached the host.
- Secondary parcel route (county AGOL, org services.arcgis.com/XKEHpOulfycN9cGC): taxparcels2021
  layer 0 — 1,446 features at MUNNAME LIKE 'Tuckahoe%'. 2021 vintage; superseded by Layer 464.

## B. Zoning depiction — county AGOL service TUC_ZoneeCode
- Service: https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/TUC_ZoneeCode/FeatureServer, layer 0.
- **33 polygons, MUN='TUC'.** District value counts: AP 3 ×9, RES B ×8, RES A-5 ×3, RES A-10 ×2,
  BUS ×2, BUS RES ×2, IND ×3, GC ×1, **UNZONED ×3**.
- Service description (as published): a compilation digitized from the zoning maps of the 43
  Westchester municipalities **between 2011 and 2016**, expressly **"not an officially adopted
  map."** editingInfo lastEditDate: 2021-07-01.
- Defect: the service's envelope attributes (MIN_LOT, MAX_UNITS, GENCODE, MAX_FAR, STORIES,
  coverage fields) are county generalizations and contradict the code text (e.g., AP 3 MIN_LOT
  prints 1200 vs the code's 12,000 SF minimum lot, §4-4.3). EXCLUDED from the ledger —
  geometry/identity only.

## C. Zoning depiction — Generalized Zoning, Layer 10 of the same MapServer
- Fields: OBJECTID, STORIES, BLDG_COVER, TOT_COVERA, MUN, GENCODE, ACRES, OVERLAY, ZONE_NAME,
  GENZDESC, ZONING, YEARUPDATED.
- Envelope query over the Tuckahoe extent returned Tuckahoe (MUN='TUC') polygons including:
  OBJECTID 2194 — ZONING "AP 3", ZONE_NAME "Apartment", YEARUPDATED **2011**;
  OBJECTID 1806 — "AP 3", "Apartment", 2011; OBJECTID 1071 — "AP 3", 2011; OBJECTID 1068 — "AP 3",
  2011; OBJECTID 2190 — "AP 3", 2011; OBJECTID 1807 — "RES B", "Residence (Two Family)", 2011;
  OBJECTID 1074 — "RES B", 2011; OBJECTID 1073 — "RES B", 2011; OBJECTID 2125 — "BUS", "Business",
  2011; OBJECTID 2225 — "BUS RES", "Business/Residential", 2011; OBJECTID 2223 — "BUS RES", 2011.
  (Neighboring-municipality polygons BXV/ECH/YON also intersect the envelope and are not Tuckahoe.)
- Every Tuckahoe polygon sampled carries **YEARUPDATED 2011** — same county depiction lineage as B.

## D. Excluded service (with reason)
- County AGOL service "Village_Parcels" is NOT Tuckahoe despite the name: 1,743 features with
  foreign zoning values (e.g., "R-3") and SectionNum "010". Excluded.

## E. Village sources
- No Village-run ArcGIS org or hosted zoning service found (routes in SOURCE_INDEX.md).
- Village-published map sheet: **"Village of Tuckahoe Zoning Map (2014)"**, 11×17 sheet (source
  file "Zoning Map 2014-11x17.indd"), at https://www.tuckahoe.gov/264/Tuckahoe-Zoning-Map, linked
  from the Zoning Board of Appeals and Building Department pages of tuckahoe.gov. A depiction; the
  adopted instrument remains the July 2007 map named in §2-2.
