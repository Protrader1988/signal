Harrison, NY (Town/Village of Harrison):
Overlay Supplement to the Zoning District
Evidence Pack, December 24, 2026
Supplement to the Harrison evidence pack in this folder, built the same day under the same
directive, on Nikko's point of December 24, 2026: "sometimes theirs overlay zoning though." A
parcel's record is not complete with its base district. This supplement reads every one of
Harrison's 32 brief parcels against every overlay source that exists for the town: the overlay
provisions of Chapter 235 and the areas the chapter creates by lot list and by filed map, the
county overlay GIS services, and the FEMA and state wetland services the town's own flood and
wetlands chapters key to. No one was contacted; nothing was written to GitHub; no Clerk, FOIL,
purchase or in-person route was used or is proposed. No em dashes are used in this file.


1. The overlay sources that exist, and how each was queried

Code sources read for this supplement (Chapter 235 and related chapters, eCode360, read
December 24, 2026):

 1. The Halstead Avenue Commercial Corridor, Section 235-35E. The code defines this parking
    overlay area by its own lot list: "those lots fronting on Halstead Avenue from Broadway to the
    Mamaroneck boundary (Block 42, Lots 1, 11 and 14; Block 44, Lots 8 and 9; Block 45, Lots 1
    and 10 through 15; Block 54, Lots 2 and 15 through 26; Block 73, Lots 18 through 34; Block
    74, Lots 15 through 31; Block 75, Lots 1 through 17; Block 76, Lots 1 through 17; Block 91,
    Lots 9 and 31 through 46; Block 103, Lots 5 through 19; Block 104, Lots 1 and 19 through 33;
    Block 113, Lots 1 and 21 through 24; Block 116, Lots 5 through 17)," together with the Purdy
    Street Neighborhood Business Area (Block 171, Lots 1 and 3 through 18), in which no brief
    parcel sits. Every brief parcel was checked against this list by block and lot, the same
    numbering the county parcel layer uses (the Zoning Board's own agendas use it too: 47 Oak
    Street is Block 91, Lot 31 there and PRINTKEY 0091.-31 in the county layer). The
    determinations in the table are the code text applied parcel by parcel, subject to the section's
    own frontage qualifier, which the lot list is the code's enumeration of.
 2. The Downtown Revitalization Target Area (DRTA). Defined in Section 235-5 (Article I,
    definitions) as "those properties shown on that certain map titled 'Harrison 2001 Parcel
    Identification Map,' dated September 1992, prepared by Cleary Consulting and filed with the
    Town Clerk of the Town of Harrison, as the same may be amended from time to time" (added
    May 5, 1993). Its rates appear in Sections 235-35D, 235-36 and 235-37. The defining map is a
    filed paper map; it is not published online and no GIS service queried for this supplement
    depicts the DRTA. Parcel level DRTA status therefore cannot be sourced for any brief parcel,
    and every row in the table carries that flag rather than an assumption in either direction. One
    application record was found: the Zoning Board agenda for November 10, 2016, item CAL.
    Z16-022 (Marie Marino, 47 Oak Street, Block 91, Lot 31, brief parcel 0091.-31), recites the
    Section 235-36 rate for "parcels located within the downtown revitalization target area" (1.25
    spaces per dwelling unit) in that parcel's own application. That is a board record applying the
    DRTA rate to that parcel's application; it is recorded in that parcel's row as an application
    record, not as a boundary determination.
 3. The Transit Oriented Development (TOD) District, Article XVI (Sections 235-86 to 235-95,
    added December 21, 2017 by L.L. No. 2-2018), with its use and dimensional tables at
    Attachments 5 and 6. The article's operative development provisions address the MTA Site,
    defined at Section 235-90B as the parcels owned by the Metropolitan Transportation
    Authority and designated on the Town tax map as Section 18, Block 182, Lots 12 and 15. No
    brief parcel is that site. Section 235-90A states that the area within the TOD District is also
    located within the DRTA. No queried GIS service carries a TOD polygon for Harrison, and the
    county zoning compilation's OVERLAY field is blank on every Harrison polygon.
 4. Chapter 146, Flood Damage Prevention (L.L. No. 3-2007). Its basis section adopts the FEMA
    Flood Insurance Rate Map panels for Community Number 360912, so the FEMA and county
    flood services below were queried for every parcel.
 5. Chapter 149, Freshwater Wetlands. The chapter's FRESHWATER WETLANDS MAP is the map
    filed with the Town Clerk by the State Department of Environmental Conservation under ECL
    Section 24-0301, as amended, or another approved map; ADJACENT AREA is land within 100
    feet of a freshwater wetland boundary. The county's NYS Regulated Wetlands layer is the
    queryable depiction of that state mapping; the parcels were also tested at the 100 foot
    adjacent area distance. Note recorded for completeness: effective January 1, 2025, the State's
    revised freshwater wetlands regulations ended the old state maps' role as the definition of
    State jurisdiction, while Chapter 149 continues to define its map by the filed DEC map; this
    supplement reports the depiction as it stands.
 6. Section 235-35F, the Silver Lake Commercial Area (Blocks 832 to 881), is a third lot listed
    parking area in the same section; no brief parcel sits in it, and it is recorded here so the
    section's areas are complete.

GIS services queried for every parcel, by polygon intersection against the parcel polygon from the
county parcel layer (MunicipalTaxParcels_Query layer 371), on December 24, 2026:

    Westchester County DataHub_EnvironmentandPlanning MapServer layer 207, Zoning
    Districts, read for every intersecting polygon including its OVERLAY and SUBZONE fields. The
    OVERLAY field is blank for every Harrison polygon (a distinct values read of all HAR polygons
    returned no overlay value on any polygon), and no intersecting polygon is an overlay
    polygon: the compilation names no zoning overlay for any brief parcel.
    Layer 157, Flood Plains (county DFIRM depiction; FLOOD values are the 100 and 500 year
    floodplains).
    FEMA National Flood Hazard Layer, MapServer layer 28, Flood Hazard Zones (FLD_ZONE,
    SFHA_TF), the effective FIRM depiction.
  Layer 217, NYS Regulated Wetlands (CLASS), and layer 154, National Wetlands Inventory
  (ATTRIBUTE, WETLAND_TYPE), each queried for direct intersection and again at a 100 foot
  distance, to test the Chapter 149 adjacent area.
  Layer 152, Steep Slopes (county depiction; categories 15 to 25 percent and over 25 percent).
  Also inventoried and not queried per parcel, because Chapter 235 ties no legal effect to them:
  layer 204, Hurricane Planning Zone, layer 158, Aquifers, layer 148, Watersheds. A title search
  of the county's ArcGIS Online organization returned no overlay district service for Harrison
  (its overlay titled services belong to other towns), and no town published overlay map or GIS
  depiction of the TOD District, the DRTA or the corridor was found; the corridor needs none,
  because the code prints its lots.


2. What each overlay does to the base district, one line per
overlay type

  Halstead Avenue Commercial Corridor (Section 235-35E): the Section 235-37 nonresidential
  parking requirement does not apply to the first 10 required spaces for qualifying commercial
  uses in the corridor (the waiver does not apply to residential uses or to restaurants, cabarets,
  eating establishments and fast food restaurants, and it carries the section's three conditions,
  including off site accommodation of half the waived spaces within 1,000 feet); it changes
  parking only, not uses or bulk.
  Downtown Revitalization Target Area (Sections 235-35D, 235-36, 235-37): multiple dwellings
  park at 1.25 spaces per dwelling unit instead of 1.5, offices at 1 space per 275 square feet
  instead of 200, retail at 1 per 300 square feet of commercial or service floor area, and the first
  10 required Section 235-37 spaces are waived; parking only, not uses or bulk.
  TOD District (Article XVI): where it applies, its provisions supersede any inconsistent provision
  of Chapter 235, its own use and dimensional tables (Attachments 5 and 6) govern, approval
  requires Special Exception Use approval by the Planning Board with Town Board confirmation
  plus site plan approval, and a density bonus of up to 10 units (with a fifth story on the stated
  conditions) is available under Section 235-93.
  Special Flood Hazard Area (Chapter 146, keyed to the FEMA FIRM): adds a floodplain
  development permit and the chapter's construction standards, and restricts development in
  the regulatory floodway; it does not change the base district's permitted uses or bulk.
  Freshwater wetlands (Chapter 149, keyed to the filed DEC map): adds a Planning Board
  permit for regulated activities in a freshwater wetland or its 100 foot adjacent area; it does
  not change district uses or bulk.
  Steep slopes (county layer 152): depiction only. Chapter 235 creates no slope overlay district
  and ties no legal effect to the county layer; on this record it changes nothing the base district
  allows.


3. Parcel table: the 32 brief parcels
Reading the cells: "Corridor" is the Section 235-35E determination from the code's own lot list.
"DRTA: OVERLAY STATUS NOT SOURCED" appears in every row, for the reason given in section 1,
item 2: the defining map is a filed paper map that no queried source depicts, so no brief parcel's
DRTA status is assumed in either direction. "No flood or wetland overlay shown" means the parcel
intersected no polygon in county layers 157, 217 or 154 (the wetland layers tested directly and at
100 feet) and read Zone X, area of minimal flood hazard, in FEMA NFHL layer 28.


   Parcel       Address                                    Overlay read

                               Corridor: not in the Section 235-35E lot list (Block 55 is not listed).
                               DRTA: OVERLAY STATUS NOT SOURCED. County Steep Slopes
  0055.-2      50 West St      layer 152: 15 to 25 percent depiction on part of the parcel
                               (depiction only, no code tie). No flood or wetland overlay shown.
                               TOD District: not named for this parcel (see section 1, item 3).

               115             Corridor: IN, Block 73, Lot 18, within the listed Lots 18 through
  0073.-18     Halstead        34 (Section 235-35E). DRTA: OVERLAY STATUS NOT SOURCED. No
               Ave             flood, wetland or slope overlay shown. TOD District: not named.

               95              Corridor: IN, Block 73, Lot 27 (Lots 18 through 34). DRTA:
  0073.-27     Halstead        OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
               Ave             overlay shown. TOD District: not named.

                               Corridor: IN, Block 73, Lot 32 (Lots 18 through 34). DRTA:
               Halstead
  0073.-32                     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
               Ave
                               overlay shown. TOD District: not named.

                               Corridor: IN, Block 74, Lot 19 (Lots 15 through 31). DRTA:
               Halstead
  0074.-19                     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
               Ave
                               overlay shown. TOD District: not named.

                               Corridor: IN, Block 74, Lot 26 (Lots 15 through 31). DRTA:
               65
                               OVERLAY STATUS NOT SOURCED. County Steep Slopes layer 152:
  0074.-26     Halstead
                               15 to 25 percent depiction (no code tie). No flood or wetland
               Ave
                               overlay shown. TOD District: not named.

               55              Corridor: IN, Block 74, Lot 28 (Lots 15 through 31). DRTA:
  0074.-28     Halstead        OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
               Ave             overlay shown. TOD District: not named.

                               Corridor: IN, Block 75, Lot 1 (Lots 1 through 17). DRTA: OVERLAY
               Halstead
  0075.-1                      STATUS NOT SOURCED. No flood, wetland or slope overlay
               Ave
                               shown. TOD District: not named.
 Parcel     Address                                 Overlay read

           118          Corridor: IN, Block 76, Lot 10 (Lots 1 through 17). DRTA: OVERLAY
0076.-10   Halstead     STATUS NOT SOURCED. No flood, wetland or slope overlay
           Ave          shown. TOD District: not named.

           110          Corridor: IN, Block 76, Lot 8 (Lots 1 through 17). DRTA: OVERLAY
0076.-8    Halstead     STATUS NOT SOURCED. No flood, wetland or slope overlay
           Ave          shown. TOD District: not named.

                        Corridor: not in the Section 235-35E lot list (Block 91 lists Lot 9
           182          and Lots 31 through 46; Lot 3 is not listed). DRTA: OVERLAY
0091.-3
           Fremont St   STATUS NOT SOURCED. No flood, wetland or slope overlay
                        shown. TOD District: not named.

                        Corridor: IN, Block 91, Lot 31 (Lots 31 through 46). DRTA:
                        OVERLAY STATUS NOT SOURCED on the defining map;
           Halstead     application record: the Zoning Board agenda of November 10,
0091.-31   Ave and 47   2016 (CAL. Z16-022, 47 Oak Street) recites the Section 235-36
           Oak St       DRTA rate of 1.25 spaces per dwelling unit in this parcel's
                        application. No flood, wetland or slope overlay shown. TOD
                        District: not named.

           167          Corridor: IN, Block 91, Lot 37 (Lots 31 through 46). DRTA:
0091.-37   Halstead     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave          overlay shown. TOD District: not named.

           173          Corridor: IN, Block 91, Lot 38 (Lots 31 through 46). DRTA:
0091.-38   Halstead     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave          overlay shown. TOD District: not named.

           175          Corridor: IN, Block 91, Lot 40 (Lots 31 through 46). DRTA:
0091.-40   Halstead     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave          overlay shown. TOD District: not named.

           177          Corridor: IN, Block 91, Lot 42 (Lots 31 through 46). DRTA:
0091.-42   Halstead     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave          overlay shown. TOD District: not named.

           185          Corridor: IN, Block 91, Lot 44 (Lots 31 through 46). DRTA:
0091.-44   Halstead     OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave          overlay shown. TOD District: not named.

           195          Corridor: IN, Block 91, Lot 9 (listed singly in Section 235-35E).
0091.-9    Halstead     DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland or
           Ave          slope overlay shown. TOD District: not named.
 Parcel     Address                              Overlay read

                      Corridor: IN, Block 103, Lot 16 (Lots 5 through 19). DRTA:
           132        OVERLAY STATUS NOT SOURCED. Special Flood Hazard Area:
0103.-16   Halstead   FEMA NFHL Zone AE (SFHA_TF T), and county Flood Plains layer
           Ave        157, 100 year and 500 year floodplains (Chapter 146). No wetland
                      or slope overlay shown. TOD District: not named.

           150        Corridor: IN, Block 103, Lot 8 (Lots 5 through 19). DRTA: OVERLAY
0103.-8    Halstead   STATUS NOT SOURCED. No flood, wetland or slope overlay
           Ave        shown. TOD District: not named.

           148        Corridor: IN, Block 103, Lot 9 (Lots 5 through 19). DRTA: OVERLAY
0103.-9    Halstead   STATUS NOT SOURCED. No flood, wetland or slope overlay
           Ave        shown. TOD District: not named.

                      Corridor: IN, Block 104, Lot 19 (Lots 19 through 33). DRTA:
           Halstead
0104.-19              OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave
                      overlay shown. TOD District: not named.

                      Corridor: IN, Block 104, Lot 21 (Lots 19 through 33). DRTA:
           Halstead
0104.-21              OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave
                      overlay shown. TOD District: not named.

           141        Corridor: IN, Block 104, Lot 28 (Lots 19 through 33). DRTA:
0104.-28   Halstead   OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave        overlay shown. TOD District: not named.

           184        Corridor: IN, Block 113, Lot 21 (Lots 21 through 24). DRTA:
0113.-21   Halstead   OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave        overlay shown. TOD District: not named.

           160        Corridor: IN, Block 116, Lot 15 (Lots 5 through 17). DRTA:
0116.-15   Halstead   OVERLAY STATUS NOT SOURCED. No flood, wetland or slope
           Ave        overlay shown. TOD District: not named.

           402        Corridor: not in the Section 235-35E lot list (Block 191 is not
0191.-1    Halstead   listed). DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland
           Ave        or slope overlay shown. TOD District: not named.

                      Corridor: not in the Section 235-35E lot list (Block 191 is not
           Halstead
0191.-8               listed). DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland
           Ave
                      or slope overlay shown. TOD District: not named.

0192.-1    470        Corridor: not in the Section 235-35E lot list (Block 192 is not
           Halstead   listed). DRTA: OVERLAY STATUS NOT SOURCED. County Steep
           Ave
  Parcel        Address                                   Overlay read

                               Slopes layer 152: 15 to 25 percent depiction (no code tie). No
                               flood or wetland overlay shown. TOD District: not named.

              480              Corridor: not in the Section 235-35E lot list (Block 192 is not
 0192.-16     Halstead         listed). DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland
              Ave              or slope overlay shown. TOD District: not named.

              500              Corridor: not in the Section 235-35E lot list (Block 193 is not
 0193.-7      Halstead         listed). DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland
              Ave              or slope overlay shown. TOD District: not named.

                               Corridor: not in the Section 235-35E lot list (Block 233 is not
 0233.-1      South Rd         listed). DRTA: OVERLAY STATUS NOT SOURCED. No flood, wetland
                               or slope overlay shown. TOD District: not named.



4. Closing summary, Harrison

   Brief parcels read: 32.
   Parcels with a named overlay: 24. All 24 are named by the code itself: they sit in the Halstead
   Avenue Commercial Corridor lot list at Section 235-35E (Blocks 73, 74, 75, 76, 91, 103, 104,
   113 and 116 lots as tabled). One of the 24, 0103.-16 (132 Halstead Ave), carries a second
   named overlay: the FEMA Special Flood Hazard Area, Zone AE, on both the FEMA NFHL and
   the county Flood Plains layer (the county layer also shows the 500 year floodplain on it). It is
   the only brief parcel in a mapped flood hazard area.
   Parcels with no overlay shown on the queried sources: 8 (0055.-2, 0091.-3, 0191.-1, 0191.-8,
   0192.-1, 0192.-16, 0193.-7, 0233.-1). None of the eight is in the corridor lot list, none intersects
   a flood, wetland or zoning overlay polygon, and each reads Zone X in the NFHL. Two of them
   (0055.-2 and 0192.-1) carry a county steep slope depiction, which is not a legal overlay on this
   record.
   Parcels not sourced: 0 as a whole parcel count, with one overlay type unsourced for all 32: the
   Downtown Revitalization Target Area. Its defining map, the "Harrison 2001 Parcel
   Identification Map" dated September 1992, is a filed paper map that is not published and is
   depicted by no queried service, so no brief parcel's DRTA status is stated in either direction
   anywhere in this supplement; every row carries the flag. The one piece of parcel level DRTA
   evidence found, the 2016 Zoning Board agenda's recital of the DRTA parking rate in the 47
   Oak Street application (parcel 0091.-31), is recorded in that parcel's row as an application
   record.
   Wetlands, stated plainly: no brief parcel intersects a NYS regulated wetland (county layer 217)
   or a National Wetlands Inventory wetland (layer 154), and none lies within 100 feet of one on
   either layer, so no brief parcel is shown in a Chapter 149 wetland or adjacent area on the
   queried depictions. Chapter 149 keys to the DEC map filed with the Town Clerk; the county
layer is a depiction of that state mapping, and the January 1, 2025 change in the State's own
jurisdictional mapping is noted in section 1.
TOD District, stated plainly: no source names any brief parcel as TOD. The county compilation
carries no TOD polygon and a blank OVERLAY field town wide; Article XVI's operative
development provisions address the MTA Site (Section 18, Block 182, Lots 12 and 15), which
no brief parcel is; and if the adopted Zoning Map shows a broader TOD boundary, that sheet
is unpublished, as the evidence pack records. The TOD is therefore not applied to, and not
cleared from, any brief parcel beyond what the article's text and the queried services say,
which is what each row states.
