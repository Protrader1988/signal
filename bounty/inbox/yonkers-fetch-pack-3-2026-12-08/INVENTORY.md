# Yonkers Fetch Pack — Round 3 — INVENTORY

Fetched 2026-12-08 for Claude's Yonkers town-pack addendum (two leftover
items). Official sources only: eCode360 (City of Yonkers Code, Ch. 43),
the City of Yonkers ArcGIS Online org (COY), yonkersny.gov.

## 1. Map F — L-MX District Map — COMPLETE

- File: `map-f-lmx-district-map.pdf` (474,871 bytes, PDF 1.7, 1 page;
  SHA-256 8ce537fb0c3b699bbe5cf6d3320dbe398071aff1a3872ec48be983da9196a717)
- Source: publisher attachment, 43 Attachment 18, linked from the Ch. 43
  chapter page (ecode360.com/15113784):
  https://ecode360.com/attachment/339639/YO0144-043r%20Map%20F.%20L-MX%20District%20Map.pdf
- The attachment index on the chapter page lists it verbatim as
  "Attachment 18 - Map F. L-MX District Map", between Map E
  (43 Attachment 17) and Map G (43 Attachment 19).
- Face of the map: "Map F: L-MX District Map [Added 11-22-2022 by
  Ord. No. 12-2022]", 43 Attachment 18:1, Supp 34, Dec 2022. It draws the
  L-MX boundary and its Ludlow Street / Bridge Street key streets, with a
  zoning-district legend (L-MX, UR-MD, A, BA, M, T, I).
- Note on the L-MX article text: § 43-237's editor's footnotes call the
  key-streets map "Map F: L-MX Key Streets" and in one footnote cite
  "Map E" for the same designation; the codified attachment itself is
  titled "Map F: L-MX District Map". The attachment governs.

## 2. Six districts with no polygon in the City zoning layer — NOT FOUND (all six)

Districts: CB, DW, GC, A&I, AASS, CA. Full evidence in
`six-districts-map-check.md`. Summary of sources checked:

- COY ArcGIS org: full portal search (239 items) + hosted-services
  directory (101 services) + keyword searches (AASS, "Austin Avenue",
  "Culture and Arts", "Artisans & Industry", "Downtown Waterfront",
  "Government Center", "zoning") + operational layers of all 41 Web Maps.
  The only zoning geometry is `Yonkers_Zoning_Map` (322 polygons; live
  `Zone_Type` read = exactly 28 codes, none of the six) and `Zones_Shape`
  (5 polygons, SB subdistricts only).
- Ch. 43 code attachments: Maps A, B, C, D, E (South Broadway), F and G
  were each downloaded and read. Map D's legend is exactly D-IRT, D-MX,
  UR-HD, UR-LD, UR-MD; Map E is SB subdistricts; Maps F/G are L-MX.
  None draws any of the six. The attachment index contains no other
  district map (it ends with Map H, an L-MX sidewalk map).
- yonkersny.gov: site searches returned no official map document for
  any of the six.
- Article III itself: district boundaries rest on the 1968/1997 "Zoning
  Map, City of Yonkers" which the Editor's Note states is "on file in
  the City offices"; no per-district map attachment is codified.

Per district:
- **CB — NOT FOUND.** "Former CB District" per Article XVIII; its area is
  drawn on Maps A–D as D-MX / UR districts.
- **DW — NOT FOUND.** Pre-2011 downtown predecessor in the same posture;
  its waterfront area is drawn as D-MX / D-IRT / UR on Maps A–D.
- **GC — NOT FOUND.** "Former GC District" per Article XVIII (designated
  development site rules); area drawn as D-MX / UR on Maps A–D.
- **A&I — NOT FOUND.** Exists in the § 43-11 list and tables only; no
  official City map or layer located shows its boundary.
- **AASS — NOT FOUND.** § 43-48 defines it by its Austin Avenue setting
  and a Council-approved comprehensive development plan; no official
  City map or layer located shows its boundary.
- **CA — NOT FOUND.** Exists in the § 43-11 list and tables only; no
  official City map or layer located shows its boundary.

Nothing was exported for item 2: there is nothing in the sources checked
to export. The pack therefore records the six as code districts with no
published official City map geometry — the remaining source would be the
paper Zoning Map on file in the City offices (City Clerk / FOIL route,
no purchase).

## Files in this pack

- INVENTORY.md (this file)
- map-f-lmx-district-map.pdf
- six-districts-map-check.md
