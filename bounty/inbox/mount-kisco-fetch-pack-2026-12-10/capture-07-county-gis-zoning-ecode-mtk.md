# CAPTURE 07 — County zoning depiction for Mount Kisco: Zoning_ecode
# Westchester County GIS, ArcGIS Online org XKEHpOulfycN9cGC ("wcgis")
# Service: https://services.arcgis.com/XKEHpOulfycN9cGC/ArcGIS/rest/
# services/Zoning_ecode/FeatureServer, Layer 0 "Zoning". Queried 2026-12-11.

## Service metadata (as published)
- Description: "a composite of all zoning districts representing all 43
  municipalities in Westchester County, NY. Dataset includes hyperlink to
  the Ecode. Updated 2018 with attribute data updates to include Ecode in
  2020."
- Layer description: compiled and digitized from each municipality
  **between 2011 and 2016**; "not an officially adopted map of local zoning,
  but rather a depiction — or 'snapshot' — of local zoning at the time of
  compilation… for general reference purposes only." Selected updates 2015–
  2016 for Rye City, North Castle, Mamaroneck Village, Port Chester.
- Layer last edit date: 5/3/2022. Fields include MUN, TOWN, ZONING,
  ZONE_NAME, GENCODE, MIN_LOT, MAX_UNITS, MAX_HGHT, MAX_FAR, BLDG_COVER,
  TOT_COVERA, STORIES, OVERLAY, WEBLINK (eCode link per district).

## Mount Kisco query results (MUN = 'MTK', TOWN = 'MTK')
Point query at village center (-73.727, 41.204) returns ZONING "CD-2",
ZONE_NAME "Central Business" — a district label that does not exist in the
current code (downtown is CB-1/CB-2). Grouped count query, 67 polygons:

| ZONING (county) | ZONE_NAME (county) | Polygons | eCode WEBLINK node |
|---|---|---|---|
| CB-1 | Central Business | 2 | 10863595 |
| CD | Conservation Development | 2 | 10863136 |
| CD-2 | Central Business | 1 | 10863638 |
| CL | Limited Commercial | 2 | 10863768 |
| CN | Neighborhood Commercial | 2 | 10863738 |
| GC | General Commercial | 1 | 10864056 |
| GR | General Retail | 4 | 10863681 |
| H | Hospital | 1 | 10864098 |
| ML | Light Manufacturing | 1 | 10863983 |
| OC | Cottage Office | 2 | 10863880 |
| OD | Low Intensity Office | 1 | 10863849 |
| OG | General Office | 1 + 3 (two link groups) | 10863109 / 10863816 |
| PD | Preservation Development | 6 | 10863109 |
| PRD | Planned Residential Development | 2 | 10864236 |
| R | Recreational | 1 | 10864140 |
| RD | Research and Development | 1 | 10863941 |
| RM-10 | Moderate Density Multi-Family Cluster | 6 | 10863388 |
| RM-12 | Medium Density Multi-Family Cluster | 6 | 10863442 |
| RM-29 | High Density Multi-Family Residence | 3 | 10863527 |
| RS-12 | Low Density Single Family Residence | 6 | 10863199 |
| RS-6 | Medium Density Single Family Residence | 4 | 10863298 |
| RS-9 | Moderate Density Single Family Residence | 3 | 10863241 |
| RT-6 | One and Two Family Residence | 6 | 10863342 |
| SC | Service Commercial | 1 | 10864017 |

**The county depiction is pre-2019 for Mount Kisco**: it carries RD (the
pre-2019 name of RDX), the legacy CD-2 label, and NO CL-1 polygons, NO
Downtown Overlay, NO PWSF — although CL-1 and the overlay were created by
L.L. 1-2019. It cannot be used raw for the 2019 change areas.
WEBLINK check: the per-district eCode node links resolve to the Article III
node; the fetch rendering returns only the §110-27.4B definitions fragment
for every node (tested 10863388, 10863527) — the links do not unlock the
district section texts via fetch (see memo G1).

## County-compiled envelope attributes (MAX over MTK polygons) — CAUTION
MIN_LOT / MAX_UNITS / MAX_HGHT / MAX_FAR as stored: CB-1 0/0/40/3;
CD 87,120/0.8/35/0; CD-2 0/0/40/2; CL 10,000/0/35/1; CN 7,000/0/35/2;
GC 40,000/0/40/2; GR 10,000/0/30/1; H 3,125/0/35/1; ML 10,000/0/35/1;
OC 6,250/0/35/1; OD 10,000/0/35/1; OG 20,000/0/40/1; PD 1,089,000/0/25/0;
PRD 22,500/1.94/35/0; R 10,000/0/30/1; RD 40,000/0/40/1;
RM-10, RM-12, RM-29 and RS-6 and RT-6 ALL carry identical values
(6,250 / 6.97 / 35 / 0); RS-12 12,500/3.48/35/0; RS-9 9,375/4.65/35/0;
SC 10,000/0/35/1.
The identical values across dissimilar districts show these are county
GENCODE-class generalizations, **not district-specific code values**. They
are recorded here only so nobody mistakes them for code figures. They do
NOT enter the district ledger.
