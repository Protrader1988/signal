# Six no-polygon districts — official map / layer check

Districts (Ch. 43, § 43-11, Article III, ecode360.com/15114364):
CB (Central Business), DW (Downtown Waterfront), GC (Government Center),
A&I (Artisans & Industry Special District), AASS (Austin Avenue Special
Shopping District), CA (Culture and Arts).

## Sources checked

1. **City of Yonkers ArcGIS Online org (COY)** — portal search over the full
   org (239 items, orgid gBhxGcfCoIWU5257) and the hosted-services directory
   on services1.arcgis.com/gBhxGcfCoIWU5257 (101 services). Keyword searches
   of the org for AASS, "Austin Avenue", "Culture and Arts",
   "Artisans & Industry", "Downtown Waterfront", "Government Center" and
   "zoning" returned no district map or layer for any of the six. The only
   zoning services in the org are:
   - `Yonkers_Zoning_Map` (FeatureServer, layer 0): 322 polygons. A live
     distinct-value read of `Zone_Type` returns exactly 28 codes (A, B, BA,
     BR, C, CM, CU, D-IRT, D-MX, I, IP, L-MX, M, MG, OL, PDR, PEP, PMD,
     S-100, S-200, S-50, S-60, S-75, SB, T, UR-HD, UR-LD, UR-MD). None of
     CB, DW, GC, A&I, AASS or CA occurs.
   - `Zones_Shape` (FeatureServer, layer 0): 5 polygons, all South Broadway
     subdistricts (Core, Central ×2, North, South) — SB only.
   - `Downtown_Yonkers` is a 2-point BID address layer, not a district map.
   - `Landmark_Districts` and `National_Historic_District` are historic
     designations, not zoning districts.
   - Two PDF items, "South Broadway Zoning Map" and "South Broadway Zoning
     Analysis" (owner N.Levine_COY, tag Broadway-Document), are SB-corridor
     documents by title and tag; they do not purport to map any of the six.
   - All 41 Web Map items in the org were also opened and their operational
     layers enumerated: no web map references any zoning-district service
     other than `Zones_Shape` (SB subdistricts only, in "South Broadway
     Study Area"); none references `Yonkers_Zoning_Map` with additional
     codes, and no other district-boundary service appears.
2. **Code attachments, Ch. 43 (ecode360.com/15113784)** — every map
   attachment was downloaded and read (titles and map legends/labels):
   - Map A, Key Streets (43 Attachment 13): downtown key streets only.
   - Map B, Height District Map (43 Attachment 14): height tiers over
     D-MX / D-IRT / UR-LD / UR-MD / UR-HD only.
   - Map C, Additional Sidewalk Width Requirement Map (43 Attachment 15):
     downtown sidewalk segments only.
   - Map D, Districts (43 Attachment 16): legend is exactly D-IRT, D-MX,
     UR-HD, UR-LD, UR-MD. No other district is drawn.
   - Map E, South Broadway District (43 Attachment 17): SB North / Central /
     Core / South subdistricts only.
   - Map F, L-MX District Map (43 Attachment 18): L-MX plus neighbouring
     UR-MD, A, BA, M, T, I, CM, S-50 labels. None of the six.
   - Map G, L-MX Heights District Map (43 Attachment 19): L-MX height
     areas (35 / 55 / 90 ft) only.
   The attachment index contains no other district map: after Map G it ends
   with Map H (43 Attachment 20, L-MX sidewalk curb-to-building minimum).
3. **yonkersny.gov** — site searches for district maps for Austin Avenue and
   for Culture and Arts / Artisans / Downtown Waterfront / Government
   Center returned no official map document (only meeting minutes, hearing
   notices and an EIS chapter that lists the districts in text).
4. **The code itself** (Article III): the § 43-11 districts' boundaries are
   established on the map entitled "Zoning Map, City of Yonkers, New York,
   approved by the City Council on July 3, 1968, as amended to July 1,
   1997," and the Editor's Note states "The Zoning Map is on file in the
   City offices." No per-district map attachment is codified for any of
   the six.

## Per-district result

- **CB — NOT FOUND.** No polygon in the City zoning layer, no COY layer,
  no code attachment. Article XVIII (downtown districts) treats CB as the
  "former CB District" (its area is inside the downtown districts drawn on
  Maps A–D as D-MX / UR), so no current official City map shows a CB area.
- **DW — NOT FOUND.** No polygon, layer or attachment. DW is a pre-2011
  downtown predecessor in the same posture as CB; Maps A–D draw its former
  waterfront area as D-MX / D-IRT / UR districts.
- **GC — NOT FOUND.** No polygon, layer or attachment. Article XVIII
  likewise carries rules for "the former GC District" inside designated
  development sites; Maps A–D draw the area as D-MX / UR districts.
- **A&I — NOT FOUND.** No polygon, layer or attachment in any source
  checked. The district exists in the § 43-11 list and the use/dimensional
  tables only; no official City map or layer located shows its boundary.
- **AASS — NOT FOUND.** No polygon, layer or attachment. § 43-48 (text on
  file in fetch pack round 2) defines the district by its Austin Avenue /
  Stew Leonard Drive setting and requires a Council-approved comprehensive
  development plan; no official City map or layer located shows its
  boundary.
- **CA — NOT FOUND.** No polygon, layer or attachment in any source
  checked. The district exists in the § 43-11 list and the tables only;
  no official City map or layer located shows its boundary.

Nothing was exported for item 2 because nothing exists in the sources
checked to export: the only official City zoning geometry is the
`Yonkers_Zoning_Map` layer already on file, and it contains none of the six.
