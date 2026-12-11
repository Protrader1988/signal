# OSSINING, NY — PER-PARCEL ZONING-DISTRICT SOURCE (BOUNTY fetch pack, 2026-12-10)

Village of Ossining + Town of Ossining (unincorporated area), Westchester County, NY.
Question solved: a working digital route to a zoning district for **every parcel**, per
municipality. "Person check" is not used as an endpoint anywhere below; every residual is a
named **OPEN FETCH** item with a count and a named digital next route.

**Headline verdict — SOLVED for both municipalities, by one route:** the Town of Ossining
Assessor's parcel data, hosted by Westchester County GIS on ArcGIS Online as
**`OssTaxParcelsEPVS`**, carries a **`ZONING` field on the parcel layer itself** — no spatial
join is needed for the primary assignment. The county's zoning-polygon compilation is the
independent cross-check (spatial-join route). Details, counts and caveats per municipality
below; every route tried, including the failures, is logged in §5.

---

## 1. THE SOLVED ROUTE (both municipalities)

**Service:** `OssTaxParcelsEPVS` — Westchester County GIS org (`wcgis`,
org id XKEHpOulfycN9cGC), owner `cqwm_wcgis`
**Layer:** https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/OssTaxParcelsEPVS/FeatureServer/0
**ArcGIS Online item:** f0e098bcbd1a4678b74c2a386e1d869b (metadata saved:
`county-epvs-ossining-item-info.json`; layer schema saved: `OssTaxParcelsEPVS-layer0-metadata.json`)
**Provenance (item description, verbatim):** "Data obtained from Town of Ossining Assessor
and last updated **June 2026**"; snippet: "Tax Parcels in the town of Ossining provided by
the town assessor. These were joined with the town's tax parcel polygon layer."
Item created 2024-04-24; item modified 2026-06-09; layer `editingInfo.lastEditDate`
2026-09-23. (EPVS = the county's Equitable Property Value project for the Town of Ossining
reassessment; the Town Assessor is the assessing unit for the whole town — the Village of
Ossining is a non-assessing village, so this one assessor universe covers both municipalities.)

**What a build does:** read the layer directly. Each parcel row already carries:
`ZONING` (the district), `SwisCode` + `SWIS_Decode` (the jurisdiction split), `PrintKey`,
`SBL` / `SwisSBL` / `CountySBL`, `Address_Combined`, `OWN1`/`OWN2` (owner), `LUC` +
`LUC_Description` and `CLASS` (property class), `Calc_Acre` / `TotalAcres`, school code,
and assessed values. **No join is required for district assignment**; jurisdiction is the
`SwisCode` filter:

| Jurisdiction | SwisCode | Parcels (returnCountOnly, 2026-12-10) |
|---|---|---|
| **Village of Ossining** | 554203 | **5,460** |
| **Town of Ossining — Town Outside Villages (unincorporated)** | 554289 | **2,194** |
| Village of Briarcliff Manor (the part inside the Town of Ossining) | 554201 | 2,534 — **out of scope** for this pack; it is in the same layer because the Town Assessor assesses it |
| No SwisCode (and no ZONING) | — | 42 |
| **Layer total** | | **10,230** |

A slim companion layer with the same 10,230 rows and just the join keys exists for a
lightweight build: `OssTaxParcelsEPVS_Zoning_School`
(https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/OssTaxParcelsEPVS_Zoning_School/FeatureServer/0;
fields PARID, SchoolCode, **ZONING**, CLASS, PropNote1–4; schema saved as
`OssTaxParcelsEPVS_Zoning_School-layer0-metadata.json`).

**Coverage / unassigned (the only residuals — see §4):** ZONING is populated on
10,188 of 10,230 rows. Blank-string ZONING: Village 150, Town-outside 21, Briarcliff 19.
NULL ZONING: 42, which are exactly the 42 rows with no SwisCode.

---

## 2. VILLAGE OF OSSINING — verdict

- **Route:** `OssTaxParcelsEPVS` layer 0, filter `SwisCode = 554203` → **5,460 parcels**,
  of which **5,310 carry a ZONING value** and **150 are blank** (OPEN FETCH V-1, §4).
- **District tally (parcels per ZONING value, full table saved in
  `county-epvs-ossining-zoning-tallies.json`):** T 1,236; S-75 1,156; S-50 884; PRD 842;
  S-100 312; VC 226; S-125 162; NC-2 90; P-O 60; PW-B 50; NC-1 46; GB 45; SP-N 32; PW-C 29;
  CDD 26; RDD 21; MF-1 18; MF-2 18; PW-A 7; PC 4; SP-S 1; WD-1 1; plus small
  cross-border/anomaly values: R-7.5 17, R20-A 5, R-10 3, '0' 1, B-3 1 (OPEN FETCH V-2, §4).
  The main values are the Village's own Ch. 270 district codes (S-50/75/100/125, T, MF-1,
  MF-2, PRD, CDD, RDD, VC, NC-1, NC-2, PW-A/B/C, SP-N, SP-S, GB, P-O, O-R, IR, PC).
- **Cross-check polygons (county compilation):** MUN = `OSV` → **69 district polygons**
  (23 district values; tally in §3 and in `county-zoning-hosted-ossining-tallies.json`).
- **Village's own published map:** "Village of Ossining Zoning Map (2021)" —
  https://www.villageofossiningny.gov/DocumentCenter/View/1005/Zoning-Map-Update-July-2021
  (linked from the Village GIS page and the Planning Department's Studies & Resources page).
  The sheet itself reads **"Updated July 7, 2021"** and "Prepared by the Village of Ossining
  Department of Planning"; its legend includes the Downtown / Croton Ave / Form Based
  District overlays. This is the newest Village-published map sheet found; the EPVS
  assessor field (June 2026 data) is newer.
- **Village GIS viewer:** the Village has **no ArcGIS Online org of its own** (see §5) and
  runs no zoning FeatureServer. Its "Village of Ossining Interactive Tax Parcel Tool,"
  linked from https://www.villageofossiningny.gov/346/GIS-Village-Mapping, is the shared
  **AxisGIS** viewer (CAI Technologies) at next.axisgis.com/OssiningNY — the Village page
  describes it as covering "tax parcels located in both the Town and Village of Ossining"
  with Section/Block/Lot, dimensions, property class, owner, easements/rights-of-way and
  sewer information. **Zoning is not in the Village page's list of fields for that tool**,
  and the viewer itself is a JS app that returned no readable text to the fetch tool —
  whether its parcel popup exposes a zoning field is OPEN FETCH V-3 (§4), a live-browser
  check, not a person check.
- **CitySquared** (Village Building/Planning pages, site map): online permitting &
  property look-up (live since Sept 2023). No zoning-district field is documented for its
  public property look-up; it is a permits system, not a district source. Checked, not used.

## 3. TOWN OF OSSINING (unincorporated) — verdict

- **Route:** same `OssTaxParcelsEPVS` layer 0, filter `SwisCode = 554289`
  ("Town Outside Villages") → **2,194 parcels**, of which **2,173 carry a ZONING value**
  and **21 are blank** (OPEN FETCH T-1, §4).
- **District tally (full table saved in the tallies JSON):** MF 573; R-20 439; R-15 413;
  R-30 234; R-5 84; 'R5 CLUST' 80; R-7.5 61; R-40 59; R20-A 56; 'GB TOWN' 55; GB 35;
  R-10 23; BE 11; NC 10; GB1 7; O-RM 6; plus spelling variants (R30 5, R7.5 4, R5 4, R40 3,
  R20 2, R-20A 1, PW-b 1, MF1 1) and **split-district strings on single parcels**:
  'GB/R10' 3, 'R-20/R-30' 1, 'GB/R30' 1, 'BE/R30' 1 (OPEN FETCH T-2, §4 — these 6 parcels
  carry two districts in one field and need the polygon cross-check, §3 below, to split).
  Main values are the Town's Ch. 200 district codes (R-5/7.5/10/15/20/20A/30/40, MF, GB,
  GB-1, NC, BE, O-RM).
  Note on MF = 573: it is the single largest Town-outside value and includes parcels whose
  LUC is single-family (e.g. PrintKey 90.19-2-52, 5 Deer Trl, LUC 210, ZONING 'MF') —
  recorded as the assessor field reads; the polygon cross-check is the control on it.
- **Cross-check polygons (county compilation):** MUN = `OST` → **40 district polygons**
  (15 district values; §3 table below).
- **Town's own published map:** "Town Zoning Map (Updated 2014)" — Town site,
  Forms & Documents; the sheet is at
  https://www.townofossiningny.gov/cms/publications/all-documents/zoning-board/1463-ossining-town-zoning-map-current-8-26-14
  and reads **"ZONING MAP … Revised Through August 26, 2014"** (Frederick P. Clark
  Associates). No newer Town-published zoning map sheet was found on townofossiningny.gov;
  later Town map exhibits on the site are 2017 rezoning-proposal exhibits, not a current
  adopted-sheet reprint. The Town's 2020 Comprehensive Plan existing-conditions deck maps
  zoning from the "Westchester County GIS Generalized Zoning dataset" — i.e. the Town
  itself presents the county compilation (§3) as its zoning depiction.
- **Town GIS viewer:** the Town's Map & Directions page
  (https://www.townofossiningny.gov/cms/resources/local-interest/map-directions, updated
  2024-04-16) has exactly one GIS link — "GIS Mapping Service for the Town of Ossining" →
  the **same shared AxisGIS viewer** (next.axisgis.com) as the Village. No Town ArcGIS
  Online org and no Town-hosted zoning/parcel service exists (§5). The Town site has no
  separate Maps/GIS page beyond that link.

### County zoning-polygon compilation (the cross-check for both municipalities)

Three published copies of the county compilation were read; two are queryable from here:

| Service | Ossining polygons | Vintage |
|---|---|---|
| `Zoning_ecode` (hosted, wcgis org) https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/Zoning_ecode/FeatureServer/0 | OSV **69**, OST **40** | layer last edit 2022-05-03; schema = county compilation |
| `wczone_2018` (hosted, wcgis org) https://services.arcgis.com/XKEHpOulfycN9cGC/arcgis/rest/services/wczone_2018/FeatureServer/0 | OSV **69**, OST **40** (identical tallies to Zoning_ecode) | layer last edit 2018-09-14 |
| DataHub layer 207 / MunicipalTaxParcels_Query layer 10 "Generalized Zoning" (giswww, §5) | counts **not obtained** — OPEN FETCH C-1 (§4) | compilation 2011–**2024**; **Village of Ossining updated in the 2022/2023 county outreach round** |

District tallies, hosted copies (both identical): **OSV (69):** S-75 ×8, MF-1 ×7, S-125 ×6,
S-50 ×5, PRD ×5, S-100 ×5, T ×4, MF-2 ×4, NC-1 ×4, O-R ×4, NC-2 ×3, CDD ×2, GB ×2, IR ×1,
PC ×1, P-O ×1, PW-a ×1, PW-b ×1, PW-c ×1, RDD ×1, SP-n ×1, SP-s ×1, VC ×1.
**OST (40):** R-20 ×10, R-15 ×6, R-7.5 ×4, R-30 ×3, R-10 ×3, MF ×3, O-RM ×2, R-5 ×2,
R-40 ×1, R-80 ×1, R-20A ×1, N-C ×1, BE ×1, GB ×1, GB-1 ×1.
Fields: ZONING, ZONE_NAME, OVERLAY, SUBZONE1–3, GENCODE, MUN, TOWN (= OST for both),
MIN_LOT, MAX_FAR, MAX_HGHT, MAX_UNITS, STORIES, BLDG_COVER, TOT_COVERA (+ YEARUPDATED on
the giswww copies). Metadata saved: `county-zoning-ecode-metadata.json`,
`county-zoning-wczone2018-metadata.json`, tallies in
`county-zoning-hosted-ossining-tallies.json`.

**Provenance / disclaimer (verbatim, DataHub 207 and Generalized Zoning layer 10):** the
layer "represents a compilation of local zoning districts and is based on zoning information
compiled and digitized from each of Westchester's 43 municipalities **between 2011 and
2024**. It is important to note that **it is not an officially adopted map of local zoning,
but rather a depiction — or 'snapshot' — of local zoning at the time of compilation** …
intended to be used for general reference purposes only," with inquiries directed to the
local planning / municipal clerk's office. Per-municipality update vintage for Ossining:
**the Village of Ossining was updated in the 2022/2023 county outreach round** (the
description names it); **the Town of Ossining is not named in any update round** (2015/16,
April 2021, 2022/2023, or 2024), so the OST polygons' vintage inside the current
compilation is unstated and predates the named rounds in the record read. The hosted
2018/Zoning_ecode copies predate even the Village update — **use them for geometry and
district identity only, and use the EPVS assessor field (June 2026) as the primary
assignment**; where the two disagree, the disagreement is a build-time flag, not a fetch gap.
`wczoneupdate22` on the same org is **not** a county-wide update: it holds only 35 features
(all MUN = NSM, North Salem) and zero Ossining polygons — checked and excluded.

### County parcel layers (geometry alternative for a spatial-join build)

Service: `MunicipalTaxParcels_Query` (MapServer), Westchester County GIS —
https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer
(service item e66ae8dfd26b46339f3b07d5584be804; Document Info: **"Data last updated:
April 2025"**; directory excerpt saved as `county-services-directory-excerpts.json`).

- **Layer 426 — "Ossining Town Parcels"** and **Layer 427 — "Ossining Village Parcels"**
  (separate layers, as the task anticipated). Identical fields on both: SBL, PRINTKEY,
  SWIS, PROPADDRESS/PROPAPT/PROPCITY/PROPZIP, OWNERNAME + owner mailing fields,
  PROPERTYCLASS, MUNNAME, MUN, SWISSBL, LOC_ST_NBR, LOC_STREET, SCHOOL_CODE/NAME,
  CITYTOWN_NAME/SWIS, SHAPE.AREA/LEN. **Neither parcel layer carries a zoning field** —
  on this route the district comes from a spatial join to Generalized Zoning (layer 10,
  same service) or DataHub 207. Parcel **counts** for layers 426/427 are OPEN FETCH C-2
  (§4): the giswww host closes direct shell/python connections from this environment
  (see §5), so its `?f=json` query endpoints could not be run from here; the EPVS counts
  (5,460 / 2,194) are the assessor-universe counts and are the ones to build on.
- County disclaimer (service description): parcel data are provided by each municipality,
  for general information and planning purposes only; boundaries are approximate, not a
  survey or a definitive tax map; authoritative tax maps reside with the local assessor.

---

## 4. OPEN FETCH items (named, with counts and next routes — no person checks)

- **V-1 — Village blank-ZONING parcels: 150.** In EPVS with SwisCode 554203 and
  ZONING = ''. **Next route:** spatial join of those 150 parcel polygons (geometry is in
  the same EPVS layer) against the county compilation polygons (hosted `Zoning_ecode`
  layer 0 now; DataHub 207 when C-1 closes) — a build step, fully digital.
- **T-1 — Town-outside blank-ZONING parcels: 21.** Same treatment as V-1.
- **U-1 — Unidentified rows: 42.** EPVS rows with SwisCode NULL and ZONING NULL (no
  jurisdiction, no district). **Next route:** identify by geometry — spatial join of the
  42 polygons against the county Municipal Boundaries layer (MunicipalTaxParcels_Query
  layer 0) to assign jurisdiction, then against the zoning compilation for district.
- **V-2 — Village anomaly values: 27 parcels** (R-7.5 ×17, R20-A ×5, R-10 ×3, '0' ×1,
  B-3 ×1) carrying Town-style or invalid codes inside the Village SWIS. **Next route:**
  polygon cross-check per parcel (EPVS geometry × county compilation); likely
  boundary-bleed or assessor coding remnants — resolve at build, do not silently recode.
- **T-2 — Town split-district strings: 6 parcels** ('GB/R10' ×3, 'R-20/R-30' ×1,
  'GB/R30' ×1, 'BE/R30' ×1), plus spelling-variant normalization (R30/R7.5/R5/R40/R20/
  R-20A/PW-b/MF1/GB TOWN/R5 CLUST ≈ 100 parcels) which is a mechanical normalization at
  build, not a gap. **Next route for the 6:** split by the compilation polygons.
- **V-3 — AxisGIS viewer zoning field: unverified.** The shared Town/Village AxisGIS
  viewer (next.axisgis.com/OssiningNY) is a JS application; the fetch tool returned no
  readable text from it, and the Village page's field list for the tool does not include
  zoning. **Next route:** a live-browser session opening a Village and a Town parcel
  popup and recording its full field list. (This does not block the build — EPVS already
  supplies the district per parcel — it only decides whether AxisGIS is a second
  municipal-side source.)
- **C-1 — Current county compilation counts for Ossining: not obtained.** DataHub
  FeatureServer 207 and MunicipalTaxParcels_Query layer 10 (Generalized Zoning) are the
  2011–2024 compilation in which the **Village of Ossining was updated in 2022/2023**;
  their OSV/OST polygon counts and per-polygon YEARUPDATED values could not be queried
  from this environment because giswww.westchestergov.com closes direct connections from
  the fetch shell (curl exit 52; python RemoteDisconnected — the same failure the Mount
  Vernon pack recorded for this host). Their layer metadata/descriptions **were** read in
  full via the fetch browser and are saved in `county-services-directory-excerpts.json`.
  **Next route:** run the count/statistics queries on
  https://giswww.westchestergov.com/ArcGIS/rest/services/DataHub_EnvironmentandPlanning/FeatureServer/207/query
  (where MUN='OSV' / MUN='OST', groupBy ZONING,YEARUPDATED) from a live-browser session
  or any network the host accepts. Expected effect: replaces the 2018-vintage hosted
  tallies in §3 as the cross-check; does not change the primary EPVS route.
- **C-2 — County parcel-layer counts (426/427): not obtained**, same host failure as C-1.
  **Next route:** returnCountOnly queries on …/MunicipalTaxParcels_Query/MapServer/426
  and /427 from a live-browser session. Not build-blocking (EPVS is the parcel universe).

Out-of-scope note: the same EPVS layer holds 2,534 Briarcliff Manor (in-Ossining-town)
parcels, 19 of them blank-ZONING — Briarcliff's own pack inherits V-1's route for those.

## 5. Route log — everything tried, including failures

**Village sources**
1. villageofossiningny.gov/346/GIS-Village-Mapping — READ. Links: AxisGIS Interactive
   Tax Parcel Tool (Town+Village parcels; field list has **no zoning**), Mapping
   Westchester County (county), Village Zoning Map (2021) PDF. No Village GIS viewer of
   its own, no Village ArcGIS Server.
2. Village site map (villageofossiningny.gov/sitemap) — READ in full. GIS-relevant
   entries only: "GIS / Village Mapping," "GIS Tax Map" (Building Dept.), "CitySquared -
   Online Permitting & Property Look-up," "Village of Ossining Zoning Map (2021)."
   No other map/GIS product exists on the site.
3. Village Zoning Map PDF — DocumentCenter View/1005 — READ: sheet "Updated July 7,
   2021," prepared by Village Dept. of Planning (see §2).
4. ArcGIS Online org checks — `villageofossining.maps.arcgis.com`,
   `townofossining.maps.arcgis.com`, `ossining.maps.arcgis.com`, `OssiningNY.maps.arcgis.com`:
   portal/self returns no org (no such orgs). AGOL search `owner:ossining` = 0 items.
   AGOL global search "Ossining" / "Village of Ossining": the only zoning item returned is
   the **county's** DataHub "Zoning Districts"; Village-owner items (ddreyerNPV) are
   parking/storymap products, no zoning service. **No Village org, no Village-hosted
   zoning or parcel service exists.**
5. Vendor-host web searches — "Ossining" + arcgis/rest/services; "Ossining" zoning
   arcgis rest/services −westchester: **no LiRo/SDG/Fountains-style municipal ArcGIS
   Server for Ossining** (contrast New Rochelle's liro.com host). The only municipal
   vendor platform is **AxisGIS (CAI Technologies)** — a viewer, not a REST service.
6. AxisGIS viewer (next.axisgis.com/OssiningNY) — fetch returned no readable text
   (JS app; service status 200). NOT retried per instruction; carried as OPEN FETCH V-3
   for a live-browser check.

**Town sources**
7. townofossiningny.gov Map & Directions page — READ: sole GIS link = the shared
   AxisGIS viewer (above). Town home/Forms & Documents — Town Zoning Map (Updated 2014)
   listed; sheet READ via its publications URL: "Revised Through August 26, 2014."
   No Town GIS/maps page, viewer, or REST service beyond AxisGIS.
8. Town code Ch. 200 Attachment 1 (Table of Zoning Map Amendments) — noted by the
   district-ledger work in this pack; the Town publishes no map geometry service.

**County sources**
9. AGOL wcgis org (XKEHpOulfycN9cGC) — ENUMERATED by search: `OssTaxParcelsEPVS`
   (+ Zoning_School, Improvements, Assessed Value, mean/median derivatives),
   `wczone_2018`, `wczoneupdate22`, `Zoning_ecode`, and the "Ossining GIS Data Viewer"
   web map (owner wcgis, item b05f680eb2674f129f07c42dda49c725 — an old county viewer
   whose operational layers are basemap/environmental services on giswww; saved as
   `village-gis-viewer-webmap-*.json`). EPVS and the hosted zoning services were queried
   in full (counts + tallies above).
10. giswww.westchestergov.com ArcGIS Server — directory and layer pages for
    MunicipalTaxParcels_Query (layers 10, 426, 427) and DataHub layer 207 READ via the
    fetch browser (fields + descriptions recorded, §3); **direct `?f=json` access from
    the shell/python FAILED** (curl exit 52 empty reply; python RemoteDisconnected;
    q-giswww.westchestercountyny.gov mirror likewise) — counts on that host are
    OPEN FETCH C-1/C-2.
11. `wczoneupdate22` hosted service — READ and EXCLUDED: 35 features, all North Salem.

## 6. Files saved in this folder (this task)

- `gis-parcel-source.md` — this memo.
- `OssTaxParcelsEPVS-layer0-metadata.json` — primary layer schema (the ZONING-field layer).
- `OssTaxParcelsEPVS_Zoning_School-layer0-metadata.json` — slim companion layer schema.
- `county-epvs-ossining-item-info.json` / `county-epvs-zoning-school-item-info.json` —
  AGOL item records (provenance: Town Assessor data, last updated June 2026).
- `county-epvs-ossining-zoning-tallies.json` — per-SWIS parcel counts + full ZONING tallies.
- `county-zoning-ecode-metadata.json` (+ `-service-metadata.json`),
  `county-zoning-wczone2018-metadata.json` (+ service), 
  `county-zoning-wczoneupdate22-metadata.json` (+ service) — hosted county zoning layers.
- `county-zoning-hosted-ossining-tallies.json` — OSV 69 / OST 40 polygon tallies.
- `county-services-directory-excerpts.json` — giswww MunicipalTaxParcels_Query +
  DataHub 207 directory/layer excerpts (transcribed from the live REST pages; see its
  source note for why these are not raw `?f=json` dumps).
- `village-gis-viewer-webmap-item.json` / `village-gis-viewer-webmap-data.json` —
  the county's "Ossining GIS Data Viewer" web map record.

No emails sent, no commits, no repo changes.
