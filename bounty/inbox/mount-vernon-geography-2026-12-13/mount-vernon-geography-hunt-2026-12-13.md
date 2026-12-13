# MOUNT VERNON ZONING GEOGRAPHY — FETCH HUNT, Dec 13, 2026

**Verdict: GEOGRAPHY OBTAINED AND BUILT.** The City's GIS server is still down (web adaptor
misconfigured — a City-side fault, confirmed from multiple networks), but the geography did
not have to wait for it. The winning route combines three digital sources, each labeled by
basis on every parcel:

1. **Parcel geometry** — Westchester County tax parcels (`taxparcels2021`, county AGOL org),
   11,166 Mount Vernon parcels with PRINTKEY/SBL.
2. **Base district polygons** — Westchester County `wczone_2018`, `MUN='MTV'` (112 polygons;
   county depiction, Mount Vernon updated April 2021 — the same lineage the City's own 2025
   layer descends from).
3. **The three districts the county depiction lacks (TOD-1, DTOAD, MX-1) come from the City's
   own adopted law**, which defines all three by parcel list or by a single bounded block —
   so those assignments are not depictions at all, they are the law's own geography:
   - **DTOAD** — parcel table in §267-27.3's zoning text (§1.B): 41 parcels, §165.70,
     blocks 3112/3123.
   - **TOD-1** — Ord. TMP-1204 (adopted 2/11/2025), §267-27.2A: the block bounded by East
     Prospect Ave / Rich Ave / Elm Ave / Portugal Place = tax block 165.63-1141 (16 parcels).
   - **MX-1** — boundary SBL table at §267-19.A(2) (eCode360 MO0742): 65 parcels on the
     E Third St corridor.
   - **PAP** — §267-27/27.1 single site, 1 Bradford Rd (1 parcel; the City's own layer draws
     no PAP polygon either — pack gap G5).

## Deliverables (folder `mount-vernon-geography-hunt-2026-12-13/`)

- `mv_parcel_zoning.csv` / `mv_parcel_zoning.geojson` — all 11,166 parcels with
  `district_final`, `district_basis` (per-parcel: ADOPTED LAW citation or COUNTY DEPICTION),
  the county label before override, county overlay/subzone strings, and the parcel's
  overlap share with its assigned district polygon.
- `mv_parcels_county2021.geojson`, `mv_zoning_county_wczone2018_mtv.geojson` — source pulls.
- `build_mv.py` — the reproducible build (requires shapely).

## Validation

- **11,160 of 11,166 parcels assigned a district.** 6 parcels touch no county zoning polygon
  (named below).
- **DTOAD: 40 of 41 law-listed parcels matched and assigned.** Missing: **165.70-3123-11**
  (28 S 1st Ave) — no distinct parcel with that lot exists in the 2021 county parcel data
  (merged/renumbered since); every other parcel in blocks 3112 and 3123 is DTOAD, so the
  district's footprint is complete except that one lot's current parcel identity.
  Corroboration that the 41-parcel list is the adopted set: the DEC Final GEIS notice
  (Jan 29, 2025) describes the adopted action as "rezoning of 41 parcels" in the same two
  blocks (E 1st–E 2nd Sts, S 1st–S 3rd Aves), and the Sep 15, 2026 ZBA agenda places
  50 E 1st St (165.70-3123, Lots 1, 2, 5 & 26) in DTOAD — all four lots are in the list.
- **TOD-1: all 16 parcels of block 165.63-1141 assigned**, including the four parcels the
  ordinance names individually (165.63-1141-3, 5, 6, 8, the Elm Ave frontage). Confirmation
  the override matters: the county depiction labels the entire block RMF-15.
- **MX-1: 65 of 65 law-listed parcels matched and assigned.** (The county depiction has no
  MX-1 at all — a third county gap beyond TOD-1/DTOAD, closed here from the code text.)
- **PAP:** 165.66-2204-1 (1 Bradford Rd) assigned PAP; county label was RMF-10.
- **Spot checks against the adopted map:** the built layer's pattern matches the adopted
  March 2018 sheet (in the fetch pack; read firsthand Dec 13): MVW subdistricts concentrated
  on the west-side rail corridor with the sheet's inset geography, DB/CB downtown core,
  RMF-15/RMF-10 corridors, R1 districts north and east. The sheet predates PAP/MX-1 (2021)
  and TOD-1/DTOAD (2025), so it validates the base districts only — which is exactly the part
  the county depiction supplies.
- **District-set reconciliation vs the City's saved 137-polygon attribute dump:** the final
  built set covers every district in the City layer except (a) "DB TOD Special Per" — a
  single City polygon label, evidently the pre-DTOAD downtown special-permit area, superseded
  by DTOAD in 2025 — and (b) LI-15, which has no polygon in the City's own layer either
  (pack gap G5; no land is mapped LI-15 in any source). Parcel counts by district:
  RMF-6.75 3,091 · R2-4.5 1,958 · R1-4.5 1,345 · RMF-10 1,168 · R1-7 1,126 · NB 582 · I 357 ·
  CB 329 · R1-3.6 300 · RMF-15 253 · DB 198 · MVW (all five labels) 237 · MX-1 65 · DTOAD 40 ·
  H 34 · R1-TH 30 · OB 19 · TOD-1 16 · LI-7.5 11 · PAP 1 · unassigned 6.

## Fidelity labels and named residuals (read before building briefs on this)

- **Base districts are a COUNTY DEPICTION (April 2021 vintage for Mount Vernon), not the
  City's adopted geography.** District identity only — all standards continue to come from
  Ch. 267 and its attachments, per the pack rule. When the City server returns, swap the base
  polygons for `Planning_ZoningDistricts2025` and re-run `build_mv.py`; the law overrides
  stay as they are.
- **Overlays are the weak leg.** The City layer carries mapped overlay polygons the county
  depiction does not reproduce as geometry: RMF-SC-25 on 9 City polygons, UR-PUD-S4 on 4,
  UR-PUD-S4-TP on 1, R1-TH on 1. The county layer annotates overlays as text strings
  ("RMF-SC; See MTV Overlay") on base polygons, and those strings are carried in the output —
  but the mapped RMF-SC senior-housing sites in particular are NOT parcel-accurate here.
  RMF-SC is a floating overlay that attaches by Council action; treat its parcel footprint as
  UNRESOLVED until the City layer is back. (R1-TH runs the other way: the county draws it as
  a base district — 30 parcels — where the City carries it as an overlay flag on 1 polygon.
  Representation difference, flagged, not resolved.)
- **165.70-3123-11** (DTOAD list) has no matching county parcel — see Validation.
- **6 unassigned parcels** (no county zoning polygon touches them; depiction gaps at the
  city edge): 168.28-3011-1 and 168.28-3011-3 (156 S Fourteenth Ave), 164.83-5001-1,
  169.63-3095-9 and 169.63-3096-3 (Irving Ave), 164.83-1059-27 (S MacQuesten Pkwy).
- **Parcel vintage:** county parcels are the 2021 tax-map set (11,166) vs the City layer's
  11,179 — a 13-parcel difference (splits/mergers since). The City's own parcel service
  remains the fresher source when it returns.
- One correction to the pack memo's framing: the saved City attribute dump is the *district*
  layer's attributes (137 polygons, ZONING/ZONE_NAME/OVERLAY only — no IDs, no geometry), so
  a key-based join was never available from it; it served here as the validation inventory.

## Route log (every route attempted, with result)

**Route 1 — Join from the saved dump.** Dump located in the repo
(`bounty/inbox/mount-vernon-fetch-pack-2026-12-10/city-gis-zoningdistricts2025-attributes.json`;
read as plain text from a local clone — nothing in the clone was executed). It is the
district layer's attribute table only: 137 features, no geometry, no parcel identifier.
Join on a key: NOT AVAILABLE from this file. The parcel-side join was instead built from
county parcels + county district polygons + law SBL lists (above). The City's parcel layer
(`Assessor_TaxParcels`, 11,179 parcels, SBL/PrintKey) exists only on the down server.

**Route 2 — Direct server routes around the web adaptor.**
- `gis.cmvny.com/server/rest/services/Planning_ZoningDistricts2025/FeatureServer?f=json` → 500
  ("ArcGIS Web Adaptor: This web adaptor is not configured with an ArcGIS Enterprise
  component"). Same 500 for the whole `/server/` tree and for `/portal/` (both adaptors are
  unregistered — the failure is the City's IIS/adaptor configuration, not the service).
- Port 6443 (native ArcGIS Server): connection fails (000). Port 7443 (Portal): fails (000).
- `/arcgis/` path on 443: 404 (no second adaptor). `http://` variant: 403.
- AGOL global search for a mirror of `Planning_ZoningDistricts2025`: none. Items titled
  "City of Mount Vernon Zoning" (owner MountVernonAdmin) are Mount Vernon, **Ohio** —
  excluded, as the pack memo found. No City of Mount Vernon (NY) AGOL org presence found.

**Route 3 — Westchester County GIS.**
- `giswww.westchestergov.com` (county ArcGIS Server, incl. DataHub layer 207 "Zoning
  Districts" and `DataHub_TaxParcels`): UNREACHABLE from the fetch shell (connection closed,
  HTTP 000, incl. with a browser user-agent). Layer 207's metadata WAS read via a browser
  fetch: same county compilation, Mount Vernon updated April 2021 — no TOD value added.
- `wczoneupdate22` (AGOL): reachable but is a 35-polygon northern-county fragment only —
  NOT the county compilation; rejected.
- `wczone_2018` (AGOL, county org XKEHpOulfycN9cGC): reachable; `MUN='MTV'` = exactly the
  112 Mount Vernon polygons the pack memo recorded. USED as the base depiction.
- `taxparcels2021` (AGOL, same county org): reachable; full county parcels with PRINTKEY —
  USED for parcel geometry. (`Tax_Parcels` in the same org covers only a northern-county
  extent — rejected. `Tax_Parcel_Boundaries_by_Zip_Code` covers northern ZIPs only — rejected.)
- County GeoHub (gis.westchestercountyny.gov, the county's new hub): API reachable; its
  "Tax Parcels" catalog entry resolves to the same giswww DataHub service — no new geometry.

**Route 4 — Wayback Machine.** CDX queries for `gis.cmvny.com/server*` and for any archived
FeatureServer query response: NO captures. Availability API for the layer query URL: no
snapshot. The DTOAD approval-resolutions PDF on projects.vhbapps.com: 404 live, no Wayback
capture. (The DTOAD zoning text itself was obtained live from the VHB DGEIS site — see
Winning route sources.)

**Route 5 — Adopted map digitization (fallback, not needed as the primary route).**
The adopted March 2018 sheet is already in hand in the fetch pack
(`adopted-zoning-map-march-2018-sheet.pdf`, extracted from the City's 2020 Economic
Development Strategy, DocumentCenter View/3524). Read firsthand Dec 13: legible, full
legend, Mount Vernon West inset, prepared by Westchester County GIS — fully usable for
georeferencing by the DO-8 method if a City-basis base layer is ever required. It predates
PAP (2021), MX-1 (2021), TOD-1 and DTOAD (2025), so it cannot supply the current geography
alone; used here as the validation reference for the base districts.

**Additional routes worked:** City Legistar (mountvernonny.legistar.com) — the adopted TOD-1
ordinance TMP-1204 read in full (boundary + the four named Elm Ave parcels). Legistar Web
API (webapi.legistar.com) — access denied by its CDN; the web UI route sufficed. NYS DEC
Environmental Notice Bulletin — DTOAD FGEIS notices (41 parcels, geography) used as
corroboration. City ZBA agenda (Sep 15, 2026) — DTOAD lot corroboration. NYS ITS
gisservices.its.ny.gov — connection failed from the shell and via browser fetch; not retried
further (the county AGOL parcel service made it unnecessary).

**Bottom line for the build:** Mount Vernon briefs/finder rows can be built NOW on
`mv_parcel_zoning.csv` with the basis labels printed — law-basis districts (RMF-10, RMF-15,
TOD-1, DTOAD, MVW, MX-1 mixed-use per the pack) are unaffected by the depiction caveat except
that MVW/RMF assignments ride on the county depiction. Two standing flags for every MV
brief until the City server returns: (1) base-district basis = county depiction, Apr 2021;
(2) RMF-SC mapped footprint unresolved.
