# Bedford, NY: Zoning Map (consolidated sheet fetched; adopted sectional set not posted)

Fetched: December 23, 2026 (BOUNTY adopted-map verification program, batch 1)

## File saved

- `bedford-consolidated-zoning-map-2023.pdf` (41,602,767 bytes, 1 page, about 30 x 42 in, single raster image at 600 ppi, 21,156 x 25,457 px)

## Source

- URL: https://www.bedfordny.gov/DocumentCenter/View/1400/Official-Bedford-Zoning-Map-2023
- Town of Bedford DocumentCenter item 1400, titled there "Official Bedford Zoning Map 2023." Live download from bedfordny.gov succeeded December 23, 2026.

## Document title, exactly as printed on the sheet

- "CONSOLIDATED ZONING MAP (2023)"
- "TOWN OF BEDFORD"
- "WESTCHESTER COUNTY, NEW YORK"
- Scale as printed: "Scale 1 inch = 1500 feet," with a bar scale to 1 mile.

## Dates and notes, exactly as printed on the sheet

- "REVISED TO SHOW ALL AMENDMENTS THROUGH November 27, 2023"
- Town Clerk signature line, handwritten date "11/27/23"
- "DATE: NOVEMBER 28, 2023"
- Note (lower right): "FOR ACCURATE DETAILS AND DIMENSIONS, REFER TO THE OFFICIAL ZONING MAPS IN THE OFFICE OF THE TOWN CLERK."
- Note (lower left): "THE NAMES AND LOCATIONS OF ROADS ON THIS MAP ARE BASED ON TOWN RECORDS AND LOCAL USAGE. WHILE THESE DOCUMENTS WERE PREPARED WITH ALL DUE DILIGENCE, THE TOWN MAKES NO WARRANTY, EXPRESSED OR IMPLIED, AS TO THEIR ACCURACY. REPRODUCTION OF ANY PART OF THIS DOCUMENT WITHOUT PERMISSION IS PROHIBITED."
- PDF metadata: produced with PDFlib 8.0.0p4, created December 27, 2023.

## Code map-adoption section, and what it means for this file

- Section 125-5, "Zoning Map" (Chapter 125, Article II):
  - 125-5A: "The boundaries of all districts are hereby established as shown on the set of 45 sectional maps of the Town entitled 'Official Zoning Map,' dated November 17, 1970, as amended, and certified by the Town Clerk, which is hereby made a part of this chapter and is filed for reference in the office of the Town Clerk."
  - 125-5B: "There accompanies this chapter a consolidated map entitled 'Zoning Map,' which is intended for general information purposes only." Editor's Note: "The consolidated Zoning Map is on file in the office of the Town Clerk."
- Conclusion, stated plainly: the legally adopted map is the 45-sheet sectional set certified by the Town Clerk. The document fetched here is the town's consolidated map, which the code itself classifies as general information only, and the sheet itself directs readers to the Official Zoning Maps at the Town Clerk for accurate details and dimensions. The 45 sectional sheets are not posted online as a set on any route tried. This consolidated sheet is the best official town-published map available online and is Town Clerk signed and dated, but a Bedford district determination that turns on a boundary or a dimension must be flagged as resting on the consolidated sheet, not on the adopted sectionals. Named open item for the check step.

## Legibility at lot scale (verified by rendering)

- 600 ppi source. A 300 dpi crop of the Katonah hamlet area (Muscoot Reservoir, Whitlockville Rd, Quicks La, Reyburn Rd) shows individual parcel lines, street names and district labels (R-2A shown as 2A, R-1/4A, R-1/2A, R-1A) crisp and legible. The full-town sheet is at 1 inch = 1,500 feet, so it resolves district boundaries against parcels in the hamlets; it does not carry lot dimensions.

## Map-amending local laws

- The sheet is revised to show all amendments through November 27, 2023. One map amendment inside that window was identified in this pass: the November 2023 Town Board zoning map amendment for 12 McLain Street (R2A to MF), found in a November 2023 agenda packet.
- Chapter 125 text amendments continue after the sheet date (for example L.L. No. 5-2025, 9-16-2025, amending Section 125-4). Whether any post-November 27, 2023 local law amended the map was not established in this pass. Named open item: extract map amendments from the Chapter 125 Disposition List and post-2023 legislation.

## Route log

1. Town website (bedfordny.gov) search: returned agenda packets and board pages only, no map document.
2. Wayback Machine CDX index for bedfordny.gov (zoning filter): surfaced DocumentCenter item 1400, "Official Bedford Zoning Map 2023," and item 694, "Town Zoning - Chapter 125 PDF."
3. Live download of item 1400 from bedfordny.gov: succeeded (this file). Rendered and title block read at 300 dpi.
4. eCode360 Chapter 125 (code BE0790): attachments identified are schedules and tables (Attachment 3, Schedule of Use Regulations, Accessory Uses; Attachment 4, Special Permit Uses; Attachment 6, Table of Dimensional Requirements, Commercial and Industrial; Attachment 9, Aquifer Map). No map attachment.
5. Town fee schedule lists a paper "Zoning Map" at "Varies" pricing. Purchase routes are excluded by program rules and were not used.
6. Code text for Section 125-4 and Section 125-5 read on the Zoneomics mirror of Chapter 125 and cross-checked against an eCode360 cross-reference to Section 125-5 and the Official Zoning Map in Chapter 102 (dogs) of the town code.

## Second wave addendum, December 24, 2026: 36 Hillside Ave (49.19-2-31)

Context: Bedford released on the 2023 consolidated sheet with the caveat that the Official Map is the set of 45 sectional maps held by the Town Clerk (Sec. 125-5A), and the consolidated sheet is general information only (Sec. 125-5B). The one live consequence is 36 Hillside Ave, Katonah (Section-Block-Lot 49.19-2-31, 26 units in the build), held by name because its district box on the consolidated sheet is unlabeled. Nikko's ruling of December 24, 2026 (no FOIL route, and HELD WITH CAUSE is not an end state) sent this parcel back into the fetch lane. The routes below are the new routes run for this parcel. Online routes only; no one was contacted; nothing was written to GitHub.

### Route 1: County GIS parcel zoning attribute

The county's MunicipalTaxParcels_Query service (giswww.westchestergov.com; document info: "Data last updated: April 2025") carries a Bedford Parcels layer (16). Its full field list was read on December 24, 2026: MUNNAME, SWIS, SBL, PRINTKEY, PROPADDRESS, PROPAPT, PROPCITY, PROPZIP, OWNERNAME and owner address fields, PROPERTYCLASS, SHAPE, SHAPE.AREA, SHAPE.LEN, RESERVED, CITYTOWN_NAME, CITYTOWN_SWIS, LOC_ST_NBR, LOC_STREET, SCHOOL_CODE, SCHOOL_NAME, STATE, MUN, OBJECTID_1, OBJECTID, SWISSBL. There is no zoning or district field on the parcel layer, so the county parcel service carries no district attribute for 49.19-2-31. The service description states the parcel data are provided by each municipality for general information and planning purposes only, and that authoritative and approved tax maps reside with the local assessor.

The county's zoning polygons sit in a separate layer (Generalized Zoning, layer 10 of the same service; the same data as DataHub_EnvironmentandPlanning layer 207). Isolating the single polygon that contains this parcel was not completed in this wave: the layer's query endpoint, read through the page fetch tools available here, returned records in OBJECTID order exposing ZONE_NAME and ring coordinates only. The limit does not change the provenance verdict, because the layer's own description settles it: the layer "represents a compilation of local zoning districts" digitized from the 43 municipalities between 2011 and 2024, is "not an officially adopted map of local zoning, but rather a depiction, or 'snapshot'," and is "for general reference purposes only," with Bedford named in none of its update lists. Any value that polygon carries for this parcel would be a county depiction value, labeled as such, never the adopted district.

### Route 2: The Town's own GIS and assessment records

The Town's public facing GIS application is AxisGIS (axisgis.com/BedfordNY), built for the Town by CAI Technologies from the Assessor's existing source files and hardcopy maps, per the eSpatially New York project write up read December 24, 2026. AxisGIS is a live interactive application; the text fetch tools in this wave cannot drive it, so whether its layer list includes a zoning districts layer, and what that layer shows at 49.19-2-31, was not verified. This is a named route for a live browser pass, and it is the strongest remaining digital route for this parcel, because a town published zoning layer in the town's own application would be a municipal source, subject to what its own attribution says.

Town assessment records as published through the county parcel service carry PROPERTYCLASS for the parcel and no district (Route 1). No Town published assessment or GIS record naming this parcel's district was found in this wave. The Town's fee schedule paper "Zoning Map" remains a purchase route, excluded by program rules and not used.

### Route 3: A Bedford sectional sheet in the county planning collection

Searched December 24, 2026: the county planning sites and the county GIS services above hold no Bedford sectional sheet and no Town sheet for the Katonah or Bedford Hills area. What County Planning publishes (the February 2025 comprehensive plan status table, listing Bedford's 2002 plan as "Update in Progress," and its 2025 Annual Report, which lists map and record maintenance and GML referral review among its services, with 7 referrals for Bedford) includes no zoning sheet. No sectional sheet was found on this route.

### Route 4: The Town's own published records for the Hillside Ave segment

No Town record read in this wave names 36 Hillside Ave's own district. The Town's own board records do name the district of the parcel's immediate street segment, on both sides of the street:

- 48 Hillside Ave, Section-Block-Lot 49.19-2-28.2, in the same Block 2 as 36 Hillside's lot 31, is stated as "R-1/4A" in the Town Planning Board agendas of April 14, 2025, June 9, 2025 and July 14, 2025, and in the June 6, 2025 site walk agenda (steep slopes application under Town Code Sec. 102, with a Sec. 103 stormwater plan), all on bedfordny.gov.
- 17 Hillside Ave, Katonah, Section-Block-Lot 49.19-4-16, in Block 4 across the street, is stated as the "Residential Quarter-Acre Zoning District" and the "R1/4A Zoning District" in the Zoning Board of Appeals agenda of May 2, 2024 (bedfordny.gov AgendaCenter item _05022024-176), with the R-1/4A standards quoted in the item (35 ft front setback, 15 ft side, 40 ft rear, 20 percent maximum building coverage, 40 percent maximum impervious coverage; Article III Sec. 125-11 and Article V Sec. 125-50).
- 101 Edgemont Rd (49.19-1-9), in the same section, appears in Town records as Residential Quarter Acre, and 55 Hillside Ave is parcel 49.19-2-26, in the same Block 2.

Listing and property record sources for the parcel itself (Compass, USPhonebook, PadComp, PropertyShark, Zillow, Ownerly, read December 24, 2026) confirm the address, the parcel number (printed "552000 49.19-2-31" and in long form "2000-049-019-00002-000-0031"), the 1930 colonial and the 2020 sale, and give no zoning district; USPhonebook's "Zoning type: Single Family" is a use classification, not a district. Those sources conflict on lot area (92,783 SF, 2.13 acres, against Ownerly's 5.15 acres); the conflict is named here and is not resolved by anything read in this wave.

### Conclusion for 36 Hillside Ave

The district the records support for the Hillside Ave segment at this parcel is R-1/4A, and the support is the Town's own record: the Town states R-1/4A for the lot three numbers away in the same block (48 Hillside Ave, 49.19-2-28.2) and for the lot across the street (17 Hillside Ave, 49.19-4-16), in 2024 and 2025 board records. The county sources do not contradict it, but they also do not independently confirm the parcel: the county parcel layer carries no district attribute, and the county zoning polygon is a self disclaimed compilation whose value at this parcel was not isolated in this wave. The adopted sectional sheet itself remains unread, and no record read names this parcel's own district.

Stated exactly: R-1/4A is supported for 36 Hillside Ave by the Town's own segment level record pattern, labeled as a segment level read, not a parcel level read of the adopted map. On the program standard (a parcel's district from the adopted sheet or a parcel level municipal record), the by name hold on 36 Hillside Ave is NOT lifted by this wave. Named routes that remain open: (1) a live browser pass on the Town's AxisGIS application, to read its layer list and the parcel's value in any town zoning layer it carries, with that layer's own attribution recorded; (2) the county polygon value at the parcel, recorded as a labeled county depiction if a query route that returns attributes is run; (3) the sectional sheet itself if the Town ever posts it.

## Addendum, Dec 24, 2026 (AxisGIS read; 36 Hillside Ave)
The Town's own GIS application (AxisGIS, axisgis.com/BedfordNY) was read live. Parcel 49.19-2-31 (36 Hillside Ave, owner Mastromonaco, Joseph) was located; the map labels it 2.13 acres, which supports the 92,783 sq. ft. figure over the 5.15-acre listing figure in the lot-area conflict recorded in the second-wave addendum. The application states no zoning district for the parcel: its only zoning layer is the Westchester County GIS "Zoning Districts" layer (the disclaimed compilation), which rendered no district over the parcel, its separate zoning annotation layer was not visible at parcel scale, and the parcel detail panel carries no zoning field (it reports assessment data only: property class 210, full market value $1,290,900, Book 58284 Page 3038). The AxisGIS route therefore yields nothing citable, and it is closed. The position stands as recorded in the second-wave addendum: R-1/4A is supported for 36 Hillside Ave at segment level from the Town's own board records (48 Hillside Ave and 17 Hillside Ave both stated R-1/4A), labeled as segment-level support; the adopted sectional sheet itself remains unread, and the by-name hold stands on the program standard with every digital route now named and tried.
