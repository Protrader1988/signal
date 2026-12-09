# Yonkers — Six No-Polygon Districts: Online Map-Geometry Hunt

Hunted 2026-12-09 (follow-up to fetch pack round 3, `six-districts-map-check.md`).
Rule applied: online routes only — no City Clerk, no FOIL, no purchase.
Six codes confirmed from Ch. 43 § 43-11 and round 3: **CB, DW, GC, A&I, AASS, CA**.
None of the six has a polygon in the City's `Yonkers_Zoning_Map` ArcGIS layer
(322 polygons, 28 codes, live-read in round 3).

## Headline result

Four of the six are recoverable online. CB, DW and GC exist as polygons in
Westchester County's Generalized Zoning layer under variant codes (CBD, DWD,
GCD). A&I is defined in the code text itself by four tax blocks, and the
county parcel layer carries the geometry of every parcel in those blocks.
AASS and CA have no geometry in any online source found; the routes tried
for each are logged below.

## Per-district results

### CB (Central Business) — FOUND (county polygon)
- Westchester County GIS, `MunicipalTaxParcels_Query` MapServer **Layer 10
  "Generalized Zoning"** (giswww.westchestergov.com): one polygon for
  MUN = 'YON', ZONING = **'CBD'**, ZONE_NAME "Central Business District",
  **39.53 acres**, YEARUPDATED **2019**. Live query 2026-12-09.
- Caveat carried from the layer's own description: the county layer is a
  compilation digitized from municipal data (Yonkers vintage 2019) and is
  expressly "not an officially adopted map" — it is online geometry of the
  district as the City reported it, not the adopted-map polygon.
- Code posture (round 3, Article XVIII text on file): CB is the "former CB
  District"; its downtown area is drawn as D-MX / UR districts on code
  Maps A–D. The county CBD polygon is the pre-2011 district footprint.

### DW (Downtown Waterfront) — FOUND (county polygon)
- Same layer, same query: one polygon, ZONING = **'DWD'**, ZONE_NAME
  "Downtown Waterfront District", **28.85 acres**, YEARUPDATED 2019.
- Same caveat as CB. Code posture: pre-2011 predecessor; its waterfront
  area is drawn as D-MX / D-IRT / UR on Maps A–D.

### GC (Government Center) — FOUND (county polygon)
- Same layer, same query: one polygon, ZONING = **'GCD'**, ZONE_NAME
  "Government Center District", **21.10 acres**, YEARUPDATED 2019.
- Same caveat as CB. Code posture: "former GC District" in Article XVIII
  (designated development site rules; max height 220 ft passage on file).

### A&I (Artisans & Industry Special District) — FOUND (code text defines the boundary; county parcels carry the geometry)
- **§ 43-231 "Location" (Article XIX, eCode360) defines the district in
  text**: "this district shall constitute the zoning on **Block 2071,
  Block 2073, Block 2179 and Block 2183**" (the former Alexander Smith
  Carpet Mills, Nepperhan Valley; "Figure X" map referenced in the text
  is on file in City offices, but the block list is the operative
  definition and is published in the code online).
- Corroboration online: Yonkers ZBA Case #5838 (yonkersny.gov
  DocumentCenter) places 222 Lake Avenue, **Block 2179, Lot 1**, in
  "Zone: A&I", on the south side of Lake Avenue at the northern boundary
  of the former carpet mills.
- Geometry online: Westchester County `MunicipalTaxParcels_Query`
  **Layer 483 "Yonkers Parcels"** carries polygons for every Yonkers
  parcel keyed by PRINTKEY (Section-Block-Lot). A live query on
  2026-12-09 for PRINTKEY blocks 2071 / 2073 / 2179 / 2183 returned
  **46 parcels** — the district polygon is the union of those parcels,
  fully constructible from the published county service.
- The county Generalized Zoning layer does NOT carry A&I for Yonkers
  (its 2019 Yonkers code set, live-read in full, has no A&I/AASS/CA).

### AASS (Austin Avenue Special Shopping District) — NOT FOUND ONLINE (geometry)
- § 43-48 (added 6-14-2016 by G.O. No. 10-2016; full text on file in
  fetch pack round 2) contains **no block/lot list and no boundary
  description** — it defines the district by its setting (Austin Avenue /
  Stew Leonard Drive, adjacent to I-87) and requires development under a
  City-Council-approved comprehensive development plan (CDP, § 43-48B).
- No polygon in the City zoning layer; no AASS code in the county
  Generalized Zoning Yonkers set; no map exhibit located in the City
  DocumentCenter / EIS record searched (the 2013 Planning Board scoping
  minutes on yonkersparkingauthority.com describe the ~75-acre site —
  Costco, Home Depot, Stew Leonard's plus undeveloped land north of
  Austin Avenue — narratively only; the 2015 Planning Board agenda
  records one AASS-related zone change at Block 3244, Lots 2–7).
- Routes tried: code text; COY org (round 3); county Layer 10 distinct
  values for Yonkers (full set read); county Layer 483 (no zoning field);
  yonkersny.gov site and DocumentCenter searches (round 3 + this round);
  web searches for the establishing ordinance (G.O. No. 10-2016) and any
  FEIS/CDP map. No online geometry exists in any of them.

### CA (Culture and Arts) — NOT FOUND ONLINE (geometry)
- CA appears in the § 43-11 district list and as a column in Tables 43-1
  and 43-3 only (it shares the CU dimensional row; Table 43-1 note 2
  covers a resident-manager accessory use in historic buildings over
  50,000 SF). There is **no CA article or location section** in Ch. 43
  (the article sequence runs I–XX; A&I is Article XIX, L-MX is XX), and
  no boundary text anywhere in the code as published on eCode360.
- No polygon in the City zoning layer; no CA code in the county
  Generalized Zoning Yonkers set (the only 'CA' in that layer is
  Greenburgh's "Central Avenue Mixed-Use Impact", a different district).
- The Carpet Mills Arts District (CMAD) — the branded arts district over
  the same Nepperhan Valley mill area, described in press and City
  financial reports as Lake Ave (N) to Ashburton Ave (S), Nepperhan Ave
  (W) to Saw Mill River Rd (E) — is a designation/branding geography,
  NOT the CA zoning district's mapped boundary, and is not substituted
  for it.
- Routes tried: code text and full article list; COY org (round 3);
  county Layers 10 and 483; yonkersny.gov (incl. the MGM Empire City
  DEIS Ch. III A, DocumentCenter View/13192, which lists CA among the
  districts but maps only its own study area); web searches for a
  creating ordinance and any CA map. No online geometry exists in any
  of them.

## Exhaustion log (routes actually tried)

Carried from round 3 (2026-12-08): full COY ArcGIS org search (239 items,
101 hosted services, all 41 Web Maps' operational layers); Ch. 43 code
attachments Maps A–H downloaded and read; yonkersny.gov site searches.

This round (2026-12-09):
1. Code text — § 43-11 / § 43-12 / § 43-13 (Article III), § 43-48 (AASS),
   § 43-231 (A&I), Article XVIII downtown text (CB/GC "former district"
   passages): A&I boundary FOUND in text; AASS and CA have no boundary
   text.
2. City ArcGIS org — re-confirmed via round 3 (only `Yonkers_Zoning_Map`
   and `Zones_Shape` carry zoning geometry; neither has any of the six).
3. Westchester County GIS — `MunicipalTaxParcels_Query` MapServer read
   live through the web fetcher (the shell client is dropped by that
   host): Layer 10 Generalized Zoning distinct-value reads for the six
   codes county-wide and the full Yonkers (MUN='YON') code set; per-code
   polygon counts/acreage for CBD/DWD/GCD; Layer 483 Yonkers Parcels
   field list (no zoning field; SBL/PRINTKEY present) and the four-block
   A&I parcel count (46). FOUND for CB, DW, GC, A&I as recorded above.
   (The county's separate AGOL "Generalized_Zoning" item under the
   SAT-Arcgis org returns "Invalid URL" at its service endpoint and
   exposes no queryable layer; the live county MapServer above is the
   working copy of the same dataset.)
4. City open data / DocumentCenter — MGM Empire City DEIS Ch. III A
   (View/13192) read; ZBA Case #5838 document read; Planning Board
   agendas/minutes for Austin Avenue read. No district map PDF for any
   of the six (the DocumentCenter carries no official zoning map PDF;
   § 43-12's Editor's Note states the Zoning Map is on file in City
   offices — that offline fact is recorded, not used as a route).
5. Wayback Machine — CDX queries for yonkersny.gov zoning-map URLs and
   for the COY services host returned no captures via the shell client;
   the fetcher's CDX request was refused (403). No archived city zoning
   map or superseded GIS service was retrievable.
6. NYS DOS local-law filings — the DOS local-laws portal did not resolve
   from this environment. The establishing laws are fully identified
   from the code's own printed history lines (A&I article: G.O. No.
   2-2016 and G.O. No. 10-2016; AASS: G.O. No. 10-2016, 6-14-2016;
   downtown rewrite carrying CB/DW/GC into Article XVIII: G.O. No.
   4-2011 / 5-2011), and no map exhibit for any of the six is attached
   to the codified text of those laws as published.

## Bottom line for the pack

- CB / DW / GC: geometry EXISTS online (county Generalized Zoning,
  codes CBD / DWD / GCD, 2019 vintage, 1 polygon each: 39.53 / 28.85 /
  21.10 acres) — usable as a flagged county-compilation geometry, never
  as the adopted City map.
- A&I: boundary EXISTS online in the code itself (Blocks 2071, 2073,
  2179, 2183), with parcel geometry in county Layer 483 (46 parcels).
- AASS / CA: no online geometry in any route tried; both remain
  code-defined districts whose mapped boundaries exist only on the
  City's official Zoning Map, which the City does not publish online.

## SECOND WAVE — Dec 9, 2026 — AASS (Austin Avenue Special Shopping District, § 43-48)

**FOUND — territory identified by parcel; geometry constructible online.**
The district's territory is **Section 3, Block 3244, Lots 2–7**. No AASS
polygon exists in any published GIS layer, but the six lots are identified
in the City's own referral record, and every lot's polygon is carried by
Westchester County Layer 483, so the district polygon is the union of the
six parcel polygons.

Evidence chain (all read live 2026-12-09):
1. **Planning Board agenda, October 21, 2015** (official agenda, hosted in
   the Planning Board document repository at yonkersparkingauthority.com,
   document 28242): "REFERRAL FROM THE YONKERS CITY COUNCIL REGARDING
   AUSTIN AVENUE SPECIAL SHOPPING DISTRICT: A) A PROPOSED AMENDMENT TO
   THE ZONING ORDINANCE; B) A PROPOSED ZONE CHANGE AT BLOCK: 3244
   LOTS: 2-7" — SEQRA Type I, "EIS COMPLETE," Planning Board as lead
   agency, item taken up as a recommendation to the City Council.
2. **Codified history lines**: § 43-48 was "[Added 6-14-2016 by G.O.
   No. 10-2016]" and § 43-11 was amended the same date by the same
   ordinance. The enacted AASS package is the referred package; its only
   map component was the Block 3244, Lots 2–7 zone change.
3. **Current parcel-level corroboration**: the property record for
   65 Austin Ave — APN **3.-3244-7** (Lot 7) — lists "Zoning: AASS"
   (FindANeighborhood, built on county assessment data). NYSDEC BCP
   records (Site #C360116) independently confirm 3-3244-7 = 65 Austin
   Avenue, Morris Westchester.
4. **Negative corroboration**: Block 3285, Lot 210 (79 Austin Ave) was in
   the earlier, abandoned 2013 PMD proposal (April 10, 2013 Planning
   Board agenda, document 28298: zone change at Block 3244 Lots 2–7 AND
   Block 3285 Lot 210 "FROM AN I, IP, & CM ZONE TO A PMD") but was NOT
   in the 2015 AASS referral — and the ZBA agendas of September 16, 2026
   and December 2, 2026 (Case #5913) state its zone today as **CM**.
   AASS did not extend beyond Lots 2–7.
5. **Geometry online**: county Layer 483 carries all six parcels —
   3.-3244-2 (601 Sprain Rd), -3 (35 Stew Leonard Dr), -4 (45 Stew
   Leonard Dr), -5 (25 Stew Leonard Dr), -6 (6 Stew Leonard Dr),
   -7 (65 Austin Ave); combined SHAPE.AREA 1,921,263 SF ≈ **44.11
   acres**. District polygon = union of the six.
6. **Why the GIS layers miss it**: live queries of the City's
   `Yonkers_Zoning_Map` layer over both the north (upper-site) and south
   (shopping-center) Austin Ave envelopes on 2026-12-09 returned **PMD**
   as the only non-residential code — the City layer still carries the
   superseded PMD designation from the 2013 track and was never updated
   for the 2016 AASS change. County Layer 10's full Yonkers code set
   (read live in full) contains no AASS or variant.

Caveat: the text/exhibit of G.O. No. 10-2016 itself was not read online
this wave (the AgendaCenter search route returned HTTP 500 and was not
retried); the finding rests on the referral agenda + the codified
history lines + the current AASS zoning label on Lot 7. Confidence high;
the adopting ordinance text is the one unread document.

New routes tried this wave: G.O. No. 10-2016 web search; City
AgendaCenter (failed, see caveat); Planning Board agenda archive —
HIT (items 1 and 4 above); SEQRA record (March 13, 2013 scoping-session
minutes, document 9675 — narrate the ~75-acre Morris site and its
then-existing I/IP/CM zones, no AASS map, as expected pre-2016); IDA
record (Westchester County IDA release, May 26, 2016, and the County
IDA property report — confirm the June 2016 Austin Avenue sale/closing
to Morris Builders L.P. that the AASS adoption accompanied; no zoning
map in either); NYSDEC BCP file for Lots 4/7; property-record zoning
labels; City and county GIS re-queries at the site.

## SECOND WAVE — Dec 9, 2026 — CA (Culture and Arts)

**FOUND — single-parcel territory identified; geometry online via the
county parcel layer.** The CA district's identified territory is one
parcel: **Section 3, Block 3515, Lot 80 — 1097 North Broadway (Alder
Manor)**. Its polygon is carried by Westchester County Layer 483.

Evidence (all read live 2026-12-09):
1. **ZBA Case #5692** states the parcel's zone as CA three times in City
   records: the April 14, 2020 and May 19, 2020 ZBA agendas (Planning
   Board/ZBA repository, yonkersparkingauthority.com) — "The Plant
   Manor LLC … 1097 North Broadway, Block: 3515, Lot: 80, Zone: CA"
   (Cliff House Conference Center parking variance) — and the June 16,
   2025 approval-extension document (yonkersny.gov DocumentCenter
   View/14975): "Case #5692, 1097 N. Broadway … Zone: CA." (The 2025
   document prints "Block: 3315"; the 2020 agendas and the county
   parcel layer agree the block is 3515 — the 2025 figure is a typo.)
2. **The applicant's Full Environmental Assessment Form Part 1** for
   the Alder Manor Site Improvements (repository document 32414) states
   in its approvals table: "Yonkers City Council — **CA Zone Approved,
   March 5, 2019**," and at § C.3 gives the site zoning classification
   as "City of Yonkers — CA Zone."
3. **Establishing history**: § 43-11's history line records an amendment
   on **3-5-2019 by Ord. No. 1-2019** — the only § 43-11 amendment that
   day — and Table 43-1's history line likewise records "3-5-2019 by
   G.O. No. 1-2019"; the CA column and its Note 2 (a resident-manager
   residence in a historic building over 50,000 SF — Alder Manor is a
   National Register-listed mansion) sit in Table 43-1. CA therefore
   entered Ch. 43 on March 5, 2019, created for the Alder Manor site.
   It is not a renamed or merged older district, and it is not the
   Carpet Mills Arts District (that geography is the A&I district —
   the wave-1 CMAD hypothesis is retired).
4. **Geometry online**: county Layer 483, PRINTKEY **3.-3515-80** =
   1097 N Broadway, owner The Plant Manor LLC, SHAPE.AREA 215,687 SF
   ≈ **4.95 acres**, extent −73.88593, 40.97238 to −73.88308,
   40.97355. The City's own landmarks master list (DocumentCenter
   View/9149) independently keys "3.-3515-80, 1097 North Broadway,
   Alder Manor."
5. **Why the GIS layers miss it**: point queries at the parcel centroid
   in BOTH the City `Yonkers_Zoning_Map` layer and county Layer 10
   return **CU** — both compilations still draw the parcel under its
   pre-2019 CU classification (consistent with Table 43-3 giving CA the
   CU dimensional row). CA does not hide under a variant code in the
   county layer; it hides under CU. The full county Layer 10 Yonkers
   code set was read live in full this wave: A, B, BA, BR, C, CBD, CM,
   CU, DWD, GCD, I, IP, M, MG, OL, PDR, PEP, PMD, S-100, S-200, S-50,
   S-60, S-75, T — no CA, CAD, AASS or A&I variant of any kind.
6. **No second CA parcel found**: targeted searches for any other
   "Zone: CA" case returned only Case #5692; the December 11, 2019
   Planning Board agenda shows the same parcel's site-plan review
   (hotel and catering hall at Alder Manor). If the official Zoning Map
   carries CA territory beyond this parcel, no online record of it
   surfaced in any route tried across both waves.

New routes tried this wave: full county Layer 10 Yonkers code set
(variant-code check); older posted full-text Ch. 43 PDF (filesusr)
compared against the current § 43-11 list; establishing-history read of
the § 43-11 and Table 43-1 history lines; ZBA and Planning Board case
search — HIT (Case #5692, the EAF, the 2019 site-plan agenda); City
and county point/envelope queries at the identified parcel.
