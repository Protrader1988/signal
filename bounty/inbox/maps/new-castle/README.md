# New Castle, Town of (Westchester County, NY): Adopted Zoning Map

## Status: NOT FOUND, HELD WITH CAUSE

The adopted Zoning Map sheet for the Town of New Castle is not posted online on any route checked on December 24, 2026. The town sells printed GIS maps and zoning verification letters under its Master Fee Schedule, which are purchase routes and are excluded by program rules. The zoning depictions that do exist online for this town are Westchester County GIS compilations, which are excluded by program rule. This folder therefore holds this README only.

## The map the code adopts

- Chapter 60, Zoning (eCode360 code NE0395), sections 60-100 to 60-730.
- Article III, Establishment of Districts, is the article that, in the Town's own words in its September 4, 2019 Diagnostic Analysis of the Zoning Law (Town DocumentCenter item 1886), "establishes the zoning districts and the zoning map." Section 60-300 lists the districts in three categories, Residence, Business and Industrial (Diagnostic Analysis, comments on Section 60-300, items B(7) and the three categories). Section 60-340 establishes the order of restrictiveness of districts based on the Section 60-300 list. Article III also carries the Millwood Center Area Design Plan Overlay District (Section 60-350), the Office Park Retail Overlay District (Section 60-360) and the Watershed Protection Overlay District (Section 60-370, read in full on eCode360, node 29565962, on December 24, 2026).
- The map title as referenced in Town documents is the "Town of New Castle Westchester County New York Zoning Map" (draft Form-Based Code Section 60-820, Draft 3.1 of February 3, 2020 and Draft 4 of July 2021, Town DocumentCenter item 3084). Those references are in a draft article that was never adopted in the records read (see below), so the title is recorded here as a Town document reference, not as a title block read off the adopted sheet.
- The exact text of the map-adoption subsection inside Article III was not retrieved in this pass: the eCode360 fetch route returned the Article III node at its Section 60-370 portion only. Named open item: read the Section 60-300 to 60-330 text in full and quote the adopting language.

## What exists online instead (found, read, and not filed as the adopted sheet)

- Westchester County GIS organization (ArcGIS Online owner aeh2_wcgis) hosts a "New Castle Zoning" feature service (services.arcgis.com/XKEHpOulfycN9cGC, FeatureServer), plus the related county overlay services "New Castle Office Park Retail Overlay District" and "New Castle Millwood Center Area Design Plan Overlay District," and the county DataHub "Zoning Districts" service covers the town. These are county GIS compilations of local zoning, the same class of document rejected for Bronxville, Pelham and Pleasantville in this program. They are depictions, not the Town's adopted sheet, and no sheet PDF is attached to them.
- The Town's Master Fee Schedule (read in the Town's eCode360 documents) prices printed maps: "Maps, Black & White: GIS Information (Tax, Election, Zoning, Highway, Street, Topography, Utilities) $35 ($20 processing + $15 printing)," color $70, each additional layer $10, and a Zoning Verification Letter at $125. A printed map sold by the Town is a purchase route, excluded by program rules, and in any event the fee schedule describes a GIS print, not the adopted sheet.

## Amending local laws identified

- No local law with the subject "Zoning Map amendment" for Chapter 60 was identified in the records read in this pass. The Chapter DL Disposition List extraction for NE0395 was not completed in this pass because the Disposition List node was not retrieved through the fetch route. Named open item.
- Form-Based District: Article VIII, Sections 60-800 to 60-930, was drafted in 2020 and 2021 to rezone the Chappaqua hamlet business districts (B-R, B-RP, B-D and I-P) and its draft Section 60-870 would have made a Regulating Plan an amendment to the Town Zoning Map. The Westchester County Planning Board referral letter of March 31, 2023 (Referral File NWC 23-002) records that the Town scaled the district back in 2021 and that "the Form Based District was abandoned." It is not an adopted map amendment in the records read, and its draft map figures are not the adopted sheet.
- NG-Zero: the North Greeley Net Zero Carbon special permit was a proposed text amendment to Section 60-430 in 2023 (Town DocumentCenter item 4129, assessment dated August 3, 2023). A text proposal in the records read, not a map amendment.

## Route log (all tried December 24, 2026)

1. Code publisher attachments: eCode360 Chapter 60 (code NE0395). The Article III node (29565962) was read through the text fetch route. Attachment filename probes in the publisher's pattern (NE0395-60a01.pdf, NE0395-60a02.pdf, NE0395-60a03.pdf under ecode360.com/attachment/) each returned 404. No map attachment for Chapter 60 surfaced in the search index of the code; the chapter's published attachments in the records read are tables and schedules, not a map sheet. Direct curl to ecode360.com returns 403 (Cloudflare challenge), and the publisher's api/search endpoint returned the same challenge page; code text was read through the text fetch route instead.
2. Town website and DocumentCenter: the Town site (mynewcastleny.gov, formerly mynewcastle.org) is a CivicPlus site. Direct curl to the Town home page returned no data in this environment (status 000), and the text fetch route returned 403 for the Town search results page; that route is recorded as blocked to plain fetch, and no live browser read is claimed. The search engine index of the Town DocumentCenter shows agendas, the 2019 Diagnostic Analysis, the Form-Based Code drafts and the NG-Zero assessment, and no zoning map item.
3. Wayback Machine: CDX domain queries for mynewcastle.org and mynewcastleny.gov with a zoning filter returned no zoning map URLs; one CDX query in the series returned the Internet Archive "Temporarily Offline" page, so the Wayback route is recorded as partly unavailable at check time, not as proof that no capture exists.
4. Publisher API endpoints: covered in item 1 above. No map document endpoint exists for this chapter in the endpoints tried.
5. Municipal ArcGIS organization: ArcGIS Online owner searches for New Castle municipal owners returned nothing. There is no Town of New Castle ArcGIS organization posting a zoning sheet in the results; the only New Castle zoning services are the Westchester County GIS services documented above, excluded by program rule.

## Caveat carried forward

New Castle district checks cannot be verified against an adopted sheet until the Town's Zoning Map is obtained by a route inside this fetch program. The county GIS zoning layer may be used only as a labeled depiction, never as the adopted map, and any lot whose district matters should be treated as unverified until the adopted sheet is read.

## Second wave addendum, December 24, 2026 (municipal-site and DocumentCenter wave)

Context: this wave applies the route that found Elmsford's adopted sheet the same day: search engine queries against the municipal domain aimed at the DocumentCenter, and a direct read of the Town's document listings. Online routes only; no one was contacted; nothing was written to GitHub.

### Route 1: Search engine queries against mynewcastleny.gov

Two queries were run December 24, 2026: "zoning map" against the Town domain, and "zoning" against the DocumentCenter View path. The DocumentCenter items the index returns are the Chappaqua Hamlet Form-Based Code drafts (item 3084, Draft 4 of July 2021), the Form-Based Code draft findings statement (item 3167), the 2022 Natural Resources Inventory (item 3669), the September 4, 2019 Diagnostic Analysis (item 1886), and project review memoranda (for example item 5292, 50 North Greeley Avenue). No zoning map item exists in the Town's DocumentCenter index. The Form-Based Code documents are drafts of an article the County Planning Board's March 31, 2023 referral letter records as abandoned, as the first wave found; their references to the "Town of New Castle Westchester County New York Zoning Map" are references inside a draft, not the sheet.

### Route 2: The 2022 Natural Resources Inventory zoning figure

The Natural Resources Inventory (DocumentCenter item 3669) carries a Landcover and Zoning section (page 67) with zoning figures for the Town. An inventory study figure is a depiction prepared for a resource inventory; it is not the adopted sheet and carries no adoption or certification on the records read. Documented here so the class is closed: the Town's own site hosts zoning depictions in study documents, and none of them is the adopted map.

### Route 3: Direct read of the Town site and DocumentCenter

The Town site was blocked to plain fetch in the first wave (the home page returned no data and the search page returned 403 through the routes tried), and no live browser read is claimed in this wave either. The DocumentCenter was therefore enumerated through the search engine index of its View items (Route 1), which is the listing this route can produce; it contains no sheet. The Westchester County "New Castle Zoning" feature service documented in the first wave remains a county compilation and is not revisited as a candidate.

### Result after this wave

No adopted sheet found on the municipal-site routes. The Town publishes zoning only as draft code figures, study depictions and a county GIS compilation, and sells printed GIS maps under its fee schedule, a purchase route excluded by program rules. Status: still HELD WITH CAUSE, now on a two wave exhaustion log for these routes. The first wave's two code-text open items (the section 60-300 to 60-330 adopting text, and the Chapter 60 Disposition List extraction) are outside this wave's map routes and stand as recorded there. The 4 briefs stay held.

## Addendum, December 24, 2026: the two code-text open items worked

Full memo: hidden_files/new-castle-code-text-2026-12-24.md. Both first-wave open items were worked the same day. Online routes only; no one was contacted; nothing was written to GitHub.

### The Chapter 60 Disposition List extraction: COMPLETE, and it corrects the first wave

The Chapter DL Disposition List (eCode360 node 11757668) was read in full. Its published window runs from L.L. No. 4-1997 (2-25-1997) through L.L. No. 4-2026 (5-12-2026). Seventy laws carry a Chapter 60 disposition in that window (the year-by-year list with adoption dates is in the memo). The first wave's statement that no local law with the subject "Zoning Map amendment" was identified is corrected: six such laws exist, each with disposition NCM, which is why none of them appears in the Chapter 60 text or its history lines:

- L.L. No. 21-1997 (12-29-1997); L.L. No. 10-2004 (9-28-2004); L.L. No. 12-2009 (12-8-2009); L.L. No. 4-2011 (4-12-2011); L.L. No. 3-2015 (5-12-2015); L.L. No. 4-2015 (5-12-2015), each subject "Zoning Map amendment," disposition NCM.

Also flagged: L.L. No. 5-2002 (6-11-2002), "Environmental Protection Overlay Districts," disposition printed blank; and L.L. No. 5-2008 (9-9-2008), "B-RP Zoning District interim development law," NCM. The parcels of the six map amendments are not named in the Disposition List; their filed texts (DOS Local Laws Database) are the naming source, and that database's search is a form application the page fetch route cannot drive, so the six laws' parcels are a named open item carried forward, with a live browser read of the DOS form as the remaining route.

### Sections 60-300 to 60-330: PARTIAL

Retrieved verbatim from eCode360: the Adoption of Code table (node 11757582) maps the present sections to the 1971 Zoning Ordinance (adopted by the Town Board 6-21-1971): 60-300 from Section 300, 60-310 from Section 310, 60-320 from Section 320, 60-330 from Section 330. Not retrieved: the sections' own text and bracketed amendment histories. The fetch route returns the Article III node (29565962) only at its section 60-370 portion, on repeated fetches with and without anchors, and no indexed source surfaces the 60-300 to 60-330 text. The sections' substance stands as recorded in the first wave from the Town's 2019 Diagnostic Analysis (section 60-300 lists the districts in three categories; Article III establishes the districts and the map). The adopting sentence remains unquoted rather than paraphrased. Remaining route: a live browser read of the Article III node at its head; flagged for the parent agent. The map hold is unaffected: it rests on the absence of the adopted sheet, not on this text gap.

## Addendum, Dec 24, 2026 (adopting sections quoted; the six map laws read)
Sections 60-300 through 60-330 were read live on eCode360 (code NE0398, Chapter 60, Article III, code version 2026-06-23); the full verbatim text is in the companion memo (new-castle-code-text-2026-12-24.md). Section 60-310, "Adoption of Zoning Map," carries no amendment-history line and reads in its operative sentence: the districts "are bounded and defined as shown on a map entitled 'Zoning Map, Town of New Castle, New York,' adopted June 21, 1971, and certified by the Town Clerk, which map is located in the Town Clerk's office and which, with all explanatory matter thereon, is hereby made a part of this chapter." The Editor's Note adds that the map "may be found in the pocket at the end of this chapter and is on file in the Town offices." Section 60-300 lists the districts (including MFPD, MFR-M, MFR-C, the Environmental Protection Overlay District added by L.L. No. 5-2002, and the OPR Overlay District added by L.L. No. 2-2015); section 60-330 was amended May 23, 1995 by L.L. No. 6-1995. Both code-text items from the first wave are now closed.

The six "Zoning Map amendment" laws from the Disposition List were read in their DOS filed texts (URLs in the companion memo):
- L.L. No. 10-2004 (adopted Sep 28, 2004; DOS filed Oct 18, 2004): the northern residential portion of 297 King Street, Chappaqua (part of Tax Map Section 100.7, Block 3, Lot 29), from B-R Retail Business to R-1/4A.
- L.L. No. 12-2009 (adopted Dec 8, 2009; DOS filed Dec 17, 2009): Section 100.11, Block 2, Lot 1 plus adjacent North Greeley Avenue right-of-way, from I-G to B-RP; and Section 100.07, Block 3, Lot 61 plus adjacent right-of-way, from I-G to B-R (Chappaqua Hamlet).
- L.L. No. 4-2011 (adopted Apr 11, 2011; DOS filed Apr 19, 2011): maps the MFPD Multifamily Planned Development Zone (East Village) on the tract east of the Saw Mill River and Roaring Brook Road, south of Cowdin Lane and west of Bedford Road and Heathcote Drive; from R-1A (northern portion) and B-RO-20 (southern portion) to MFPD, as shown on the maps annexed to the filing (no tax map IDs in its text).
- L.L. No. 3-2015 (adopted May 12, 2015; DOS filed Jun 5, 2015): modifies the MFPD boundaries at Chappaqua Crossing (the former Reader's Digest property); 0.6 acres from B-RO-20 to MFPD, the district then totaling about 31.2 acres, per the annexed map.
- L.L. No. 4-2015 (adopted May 12, 2015; DOS filed Jun 5, 2015): maps the new OPR Office Park Retail Overlay District, about 19.1 acres on a portion of the B-RO-20 district at Chappaqua Crossing, per the annexed "OPR Overlay District" map dated December 15, 2014.
- L.L. No. 21-1997 (adopted Dec 29, 1997): NOT RETRIEVABLE from the DOS database, which holds only laws filed on or after January 1, 1998. Its parcels are not named on any digital record read. This is recorded as the boundary of the digital record for this item, not as a queued step.

Consequence for the check: the four New Castle briefs' parcels are not among the lots named in the five readable laws (297 King Street, the two Greeley Avenue lots, the East Village MFPD tract, Chappaqua Crossing), so no brief's district read changes on this record; L.L. No. 21-1997 remains an unnamed-parcel caveat of the same class as Scarsdale's was before its parcels were read. The town's hold itself rests on section 60-310: the adopted map is the 1971 certified sheet in the Clerk's office, published nowhere online.
