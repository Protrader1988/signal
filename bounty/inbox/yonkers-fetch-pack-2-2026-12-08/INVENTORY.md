# Yonkers Fetch Pack — Round 2 — INVENTORY

Fetched 2026-12-08/09 for Claude's Yonkers town-pack needs list, round 2.
Official sources only: eCode360 (City of Yonkers Code, Ch. 43), yonkersny.gov,
yonkersny.legistar1.com, City of Yonkers ArcGIS Online org (COY).
Method: eCode360 HTML/print pages are Cloudflare-blocked to curl and were read
via browser fetch; attachment PDFs downloaded directly.

## Per-item status

### 1. § 43-48 — Austin Avenue Special Shopping District (AASS), full text
**COMPLETE** — `section-43-48-aass.txt`
Source: Article VI page https://ecode360.com/15116828, confirmed word-for-word
against the chapter print rendering https://ecode360.com/print/YO0144?guid=15113784.
[Added 6-14-2016 by G.O. No. 10-2016.] Min lot 20,000 SF; FAR 1.0; height max
4 stories / 65 ft (solar collectors +18 in); coverage 50%; min building
separation 5 ft; setbacks 10 ft from any public street or AASS boundary;
parking 4 spaces per 1,000 SF GFA (§ 43-48E(3), taken from § 43-48, not
§ 43-127); loading 1 space per building up to 10,000 SF GFA + 1 per additional
50,000 SF; CDP approval by City Council under Article XIII.
Flagged in the file: a publisher rendering quirk in C(1) — both renderings drop
the (c), (d), (f), (h), (j) item letters and merge five use names into one line.
Text reproduced exactly as rendered; no letters guessed.

### 2. Table 43-10 — Downtown Parking and Loading Ratios
**COMPLETE** — `table-43-10.pdf` (85,532 bytes, PDF 1.7, 3 pages)
Source: publisher attachment, 43 Attachment 12:
https://ecode360.com/attachment/339639/YO0144-043l%20Table%2043-10.pdf
[Added 12-28-2011 by G.O. No. 5-2011; amended 6-28-2016 by G.O. No. 13-2016;
9-24-2024 by Ord. No. 10-2024.] Apartments within 0.25 mi of a train station
1 per dwelling unit, beyond 1 per unit + 0.33 per bedroom; live/work same split;
senior citizen apartment house 0.5/unit; townhouse 1/unit + 0.33/bedroom;
two/three-family 2/unit; office 1 per 500 SF GFA; retail 1 per 300 SF GFA;
hotel 0.75 per room plus other uses.

### 3. § 43-130B and § 43-138 — train-station parking rule
**COMPLETE** — `sections-43-130-and-43-138-train-station-parking.txt`
Source: Article X page https://ecode360.com/15115892 (read in full),
cross-checked against the chapter print rendering.
§ 43-138 verbatim: 1 space per apartment/live-work unit for new construction
within 1/4 mile by pedestrian routing of an active passenger train station;
measurement from the residential lot line to the station entrance.
[Added 12-8-2009 by G.O. No. 8-2009; amended 6-25-2013 by G.O. No. 5-2013.]
§ 43-130: the current codification prints a single unlettered paragraph (the
historic-district exemption, now reading "in a historic district in the D-MX
District") — reproduced verbatim in the file. No separately lettered
Subsection B exists in the current code; the file documents that the paragraph
is the successor of former § 43-130B under G.O. No. 8-2009 (former § 43-130A's
CB/DW/GC exemption expired Oct 6, 2006 and is no longer printed), which is the
reference Table 43-4's note makes to "§§ 43-130B/43-138."

### 4. Article XV (Affordable Housing) as currently codified after L.L. No. 4-2026
**PARTIAL** — `article-xv-affordable-housing-current.txt`
The full current text IS in the file, verbatim, in codified sequence
(§§ 43-190–43-202 et seq.: title, purpose, definitions, applicability,
rental/ownership requirements, location, waiver/payment-in-lieu, incentives,
standards of review, affordability criteria, eligibility/resale, administration/
staging/severability). Source: chapter print rendering
https://ecode360.com/print/YO0144?guid=15113784, confirmed against the Article
XV article page https://ecode360.com/52098612.
What blocks a COMPLETE: the needs list also asked for the code's
currency/supplement line showing the text reflects the 2026 local law. **The
publisher prints no such line in any rendering checked** (chapter print header,
article page, Chapter 43 landing page, code TOC page — routes enumerated in the
file header). Currency is established from the text itself instead: § 43-191B
reads 40%–120% of AMI (the amended figures), the applicability subsection reads
"site plan applications submitted after March 17, 2026," and the article sits
at a newly created eCode360 node (52098612), i.e. reposted for the 2026
replacement. L.L. No. 4-2026: introduced Feb 24, 2026 (File TMP-0593), adopted
AS AMENDED Mar 24, 2026 — the introduced text on file from round 1 is not the
final text; this file is.

### 5. Map B (downtown height districts) and Map G (L-MX height districts)
**COMPLETE** — `map-b-height-district-map.pdf` (214,790 bytes, 1 page) and
`map-g-lmx-heights-district-map.pdf` (491,916 bytes, 1 page)
Sources: publisher attachments — Map B = 43 Attachment 14,
https://ecode360.com/attachment/339639/YO0144-043n%20Map%20B%20Hght%20District%20Map.pdf,
history line on its face: "[Amended 12-28-2011 by G.O. No. 5-2011; 2-28-2023 by
Ord. No. 4-2023; 1-27-2026 by Ord. No. 1-2026]" — **the current Map B already
reflects Ord. No. 1-2026**; face note: "See Table 43-8 for dimensional standards
for D-MX and D-IRT Districts." Map G = 43 Attachment 19,
https://ecode360.com/attachment/339639/YO0144-043s%20Map%20G.%20L-MX%20Heights%20District%20Map.pdf,
"[Added 11-22-2022 by Ord. No. 12-2022]", Supp 34, Dec 2022.
GIS check: the COY ArcGIS org's full service list was retrieved
(https://services1.arcgis.com/gBhxGcfCoIWU5257/arcgis/rest/services?f=json,
~110 services) and the candidates inspected at layer level. **No City GIS layer
carries either map's height districts**: Yonkers_Zoning_Map layer 0 fields are
FID/OBJECTID/Zone_Type/shape only, and its distinct Zone_Type values are the 28
base district codes (no height-district values); Downtown_Yonkers layer 0 is
points of interest, not districts; Zones_Shape layer 0 carries only the four SB
subdistricts. Nothing exported for the GIS half — nothing exists to export.

### 6. § 43-47C(1) Central item (g) — the Center height line
**COMPLETE (resolved)** — `section-43-47c1g-center-height-findings.md`
Both publisher renderings of the codified text skip item (g) in the Central
list (a publisher defect, documented in the file). Item (g) is the height slot
in every § 43-47C subarea list. The adopting ordinance (G.O. No. 4-2011; City
Council stated-meeting agenda, Oct 25, 2011) reads verbatim: **"(g) Height-
Forty Feet."** The Dec 7, 2026 verified read of **40 ft is CONFIRMED** from the
ordinance text itself.

### 7. Ord. No. 1-2026 as filed by the City Clerk
**NOT FOUND** — `ord-1-2026-filed-copy-check.md`
No standalone adopted/filed ordinance document is published anywhere reachable.
Routes checked (details in the file): Legistar — the Jan 27, 2026 annotated
agenda proves adoption (file GO.1-2026) but lists NO attachments for the item,
unlike neighboring items; Legistar's legislation-search page returns 403 to
automated fetch and was not retried. yonkersny.gov — agenda packets carry the
text as presented only; Public Hearing Notices carry only the pre-adoption
notice; no Clerk publication of the filed ordinance exists on the site.
eCode360 New Laws — no standalone document (substance already codified; Map B's
history line already cites Ord. No. 1-2026). General web search — none. The
filed copy exists only at the City Clerk's office (in person / FOIL). No
purchase is involved.

## Files in this pack
- INVENTORY.md (this file)
- section-43-48-aass.txt
- table-43-10.pdf
- sections-43-130-and-43-138-train-station-parking.txt
- article-xv-affordable-housing-current.txt
- map-b-height-district-map.pdf
- map-g-lmx-heights-district-map.pdf
- section-43-47c1g-center-height-findings.md
- ord-1-2026-filed-copy-check.md

Acceptance count: 5 COMPLETE, 1 COMPLETE-resolved (item 6), 1 PARTIAL
(item 4 — full text delivered; the publisher prints no currency/supplement line
in any rendering checked), 1 NOT FOUND (item 7 — published nowhere reachable;
Clerk's filed copy is the only source).
