# Elmsford, NY: Adopted Zoning Map

Status: NOT FOUND online. December 23, 2026 (BOUNTY adopted-map verification program, batch 1)

No file saved. The village does not publish its adopted zoning map sheet on any online route tried. The code itself says the map is available for inspection at the village offices, which is an in-person route and is excluded by program rules.

## Code map-adoption section

- Section 335-5A (Chapter 335, Zoning, Article II), heading "Revised Zoning Map": "For the purpose of promoting the health, safety, morals and the general welfare of the community, the Board of Trustees of the Village of Elmsford has divided the Village into various zones or districts, all of which, and the boundaries thereof, are hereby established and are shown on the current Zoning Map, and said map shall accompany and is hereby declared to be a part of this chapter." History: "[Amended 12-19-1966; 11-6-2000 by L.L. No. 7-2000]"
- Editor's Note printed with the section: "Copies of this map are available for inspection in the Village offices."
- Section 335-5B refers to the same sheet as the "Building Zone Map" for boundary interpretation.

## Map-amending local laws

- L.L. No. 7-2000 (11-6-2000) amended Section 335-5 itself; the current map is the "Revised Zoning Map" carried by that section. No per-parcel map amendment was separately identified in this pass.

## Route log (all online routes; no Clerk, FOIL, purchase or in-person routes used)

1. eCode360 Chapter 335 (code EL0274), chapter page read in full: no map attachment. The chapter carries no "Attachment" for the map, consistent with the Editor's Note that copies are kept at the village offices.
2. eCode360 attachment filename search ("EL0274-335a", "335 Attachment 1"): no results.
3. Village website elmsfordny.org: site search returned no results; the village's published web documents found are Building Department forms (permit applications, file search request), not a map.
4. Village website elmsford.gov (CivicPlus) DocumentCenter: the index does not expose folder listings to a text fetch; village documents surfaced by search are forms and notices, no zoning map item.
5. Wayback Machine CDX domain queries for elmsfordny.org and elmsford.gov with a zoning filter: no zoning map URLs captured.
6. Westchester County zoning layer (ArcGIS service "wczoneupdate22") considered and excluded by program rule: it is the county depiction, and its own service description states it is "not an officially adopted map of local zoning" and is "intended to be used for general reference purposes only."

## Named next route

- The map exists as a physical sheet at the Village offices (15 South Stone Avenue) per the code's Editor's Note. Under program rules that is a fetch problem to keep working online (for example, a future village website posting or a preparer or county scan of the actual village sheet), not a route to close by purchase or in-person request.

## Second wave addendum, December 24, 2026: MAP FOUND

Context: Nikko's ruling of December 24, 2026 (no FOIL route, and HELD WITH CAUSE is not an end state; everything is publicly available digitally) sent this village back into the fetch lane. Online routes only; no one was contacted; nothing was written to GitHub. One of the new routes found the adopted sheet. It is saved in this folder.

### Route B (run first because it resolved the town): Village document library, DocumentCenter item 229

The first wave logged that the elmsford.gov DocumentCenter index does not expose folder listings to text fetch, and that the documents surfaced were forms and notices. In this wave, a search engine query against elmsford.gov for the zoning map surfaced the item the index crawl could not: DocumentCenter item 229, titled "Existing Zoning with signature.ai," served from the Village's own page "Village Zoning Map PDF" (elmsford.gov/269/Village-Zoning-Map-PDF; document at elmsford.gov/DocumentCenter/View/229/Zoning-Map-PDF).

Downloaded December 24, 2026 and saved in this folder as elmsford-zoning-map-documentcenter-229.pdf (8,254,744 bytes, 1 page, page size 2220 x 2916 pts). PDF metadata: Title "Existing Zoning with signature.ai"; Author PMaher; Creator PScript5.dll Version 5.2.2; Producer Acrobat Distiller 10.1.1 (Windows); created April 1, 2014; modified April 3, 2014.

The sheet was read visually on December 24, 2026 (a full sheet render is kept in this folder as elmsford-render-60-1.png; the PDF carries no extractable text layer, which is why text fetch returned a single letter for it). On its face:

- Title: "VILLAGE OF ELMSFORD ZONING MAP." Preparer: VHB Engineering, Surveying and Landscape Architecture, P.C.
- Legend, headed "ZONING DISTRICT": R-0 One-Family, 1/2 Acre Residence; R-1 One-Family Residence; R-2 Two-Family Residence; R-3 Three- or More Family Residence; RCD Residential Cluster Development; B Business; CB Central Business; LI Light Industrial; LO Limited Office Use; NB Neighborhood Bussiness (spelled as printed).
- Scale bar 0 to 400 feet; district boundaries drawn in red over the parcel and street base.
- Adoption block: "Adopted by the Village of Elmsford," signed on the Mayor line, dated 1/21/14 (January 21, 2014).
- Revision table: one row; Date cell blank; Location "NB"; Description "Rezone B-Business to NB Neighborhood Business."

Provenance verdict: this is the Village's own adopted sheet, published by the Village on its own site, with the adoption on its face. It is the adopted map by the municipality's own shelf, not a county compilation and not a depiction. This town converts to FETCHED on this sheet.

Currency check run with the find: the Village Code's Disposition List (Chapter DL, eCode360, read in full December 24, 2026, local laws of 2000 through 2025) contains no entry labeled "Zoning Map amendment." Every zoning entry is a "Zoning amendment" carried into Chapter 335 (text). One entry matches the sheet: L.L. No. 2-2014, adopted 1-21-2014, "Zoning amendment," Chapter 335, the same date as the adoption signature on the sheet; it is the candidate adopting law for this sheet, and its filed text was not read in this wave. Two named caveats ride with the sheet into the check phase, neither of which blocks the FETCHED status: (1) read the text of L.L. No. 2-2014 to confirm it is the map adoption; (2) Disposition List subject lines are generic, so a boundary change folded into a later Chapter 335 text law would not be separately labeled, and the sheet's own revision row is undated; any post January 2014 boundary change is therefore a named open item for the check phase, to be closed from the law texts, not a hold on the town.

### Route A: Westchester County Department of Planning collection and county GIS zoning layers

Read live on December 24, 2026. The county publishes district polygons covering Elmsford in DataHub_EnvironmentandPlanning MapServer layer 207, "Zoning Districts" (Service Item Id 9315f5edd8474a958a4aff1ce9d56f52; Copyright Text: Westchester County Department of Planning), and in the same compilation's other copies (MappingWestchesterCounty layer 83; the hosted wczoneupdate22 FeatureServer layer 0, Last Edit Date November 17, 2022; the WCZONE metadata record). Provenance, from the layer's own description: a "compilation of local zoning districts" digitized from the 43 municipalities between 2011 and 2024; "not an officially adopted map of local zoning, but rather a depiction, or 'snapshot'"; "for general reference purposes only." Elmsford appears in none of the layer's update lists (2015 and 2016 selected updates; Mount Vernon April 2021; the 2022 and 2023 outreach update; Briarcliff Manor and Buchanan 2024), so its county polygons rest on the 2011 to 2016 compilation window. The MunicipalTaxParcels_Query service's Elmsford Parcels layer (80) was read in full: its fields are parcel and assessment attributes only (SBL, PRINTKEY, SWIS, PROPADDRESS, PROPCITY, PROPZIP, owner fields, PROPERTYCLASS, MUNNAME, SHAPE and area fields, school and location fields); there is no zoning or district field. The service's Generalized Zoning layer (10) is the same compilation. County Planning's own pages publish no Elmsford sheet (its February 2025 comprehensive plan status table lists Elmsford's 1995 plan as "Contact Planning Department or Municipality").

Provenance verdict for Route A: county COMPILATION and depiction class, by the source's own attribution. Not used, because Route B produced the Village's own adopted sheet, which outranks it.

### Route C: NYS GIS Clearinghouse and Westchester County open data

The NYS GIS Clearinghouse FAQ (gis.ny.gov), read December 24, 2026, states that zoning boundaries do not exist as a statewide dataset and directs users to local municipalities or the New York Zoning Atlas. The NYS Tax Parcels Public layer carries assessment attributes, not districts. County open data surfaces expose the same Route A services and no separate Elmsford dataset. The New York Zoning Atlas (Cornell Legal Constructs Lab, with Regional Plan Association) publishes analyst extracted, standardized zoning for Westchester's 43 jurisdictions; it is a third party extraction, not the Village's sheet, and is not used. A second third party source was noted and not used: pillar.codes claims answers for 6 districts covering 97 percent of Elmsford's 1,375 parcels, self described "Likely, not verified," data dated December 20, 2026.

### Result after the second wave

FETCHED. The adopted map is the Village of Elmsford Zoning Map prepared by VHB, adopted by the Village on January 21, 2014 (mayoral signature on the sheet), saved in this folder as elmsford-zoning-map-documentcenter-229.pdf. The first wave's HELD WITH CAUSE status is closed. The two named caveats above (the L.L. No. 2-2014 text read, and the undated NB revision row with the generic Disposition List labels) pass to the check phase as open items; they do not hold the town.

## Addendum, Dec 24, 2026 (adopting-law candidate read; it is not the adopting law)
The filed text of L.L. No. 2-2014 was retrieved from the New York Department of State Local Laws Database (filed February 5, 2014; passed by the Board of Trustees January 21, 2014). It is not a map law: it amends Chapter 335 to add a new district, the Neighborhood Business (NB) District, with its use, mixed-use and height regulations, and contains no parcel, no map amendment and no "Zoning Map" language. The candidate-adopting-law theory is therefore closed as a negative. What it does explain is the sheet's revision row: the row records an NB rezoning, and L.L. No. 2-2014 created the NB district on the sheet's own adoption date, January 21, 2014. The sheet's status rests where this README originally put it: section 335-5A adopts the "current Zoning Map," and the sheet on file carries its adoption block signed by the Mayor dated January 21, 2014. The Elmsford check proceeds on the sheet on that basis, with the undated revision row caveat standing.
