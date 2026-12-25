Town of Mamaroneck and Village of
Mamaroneck, NY: Overlay Supplement to the
Zoning District Evidence Pack, December 24,
2026
Supplement to the Town of Mamaroneck evidence pack in this folder, built the same day under
the same directive, on Nikko's point of December 24, 2026: "sometimes theirs overlay zoning
though." A parcel's record is not complete with its base district. This supplement reads every brief
parcel against every overlay source that exists for the two municipalities the brief set touches: the
25 Town parcels (county code MMT) under the Town of Mamaroneck code, and the 3 Village
parcels (county code MMV) under the Village of Mamaroneck code, Chapter 342. No one was
contacted; nothing was written to GitHub; no Clerk, FOIL, purchase or in-person route was used
or is proposed. No em dashes are used in this file.


1. The overlay sources that exist, and how each was queried

Code sources read for this supplement:

 1. Town of Mamaroneck Chapter 240 (Zoning). Section 240-5's district list, read verbatim for the
    evidence pack, establishes 17 base districts and no overlay district. The Town's overlay-type,
    map-tied regimes sit in other chapters: Chapter 110 (Flood Damage Prevention), Chapter 114
    (Wetlands and Watercourses), and Chapter 8 (Coastal Zone Management).
 2. Town Chapter 110, as replaced by L.L. No. 11-2022. Section 110-6 adopts the FEMA Flood
    Insurance Rate Map panels for Community Number 360917 (panels 36119C0332F, 0334F,
    0342F, 0351F, 0353F, 0361F, effective September 28, 2007) and a Letter of Map Revision, Case
    No. 22-02-0217P, effective December 1, 2022. Legal effect is tied to the FEMA mapping, so the
    FEMA and county flood services below were queried for every parcel.
 3. Town Chapter 114 (Wetlands and Watercourses Protection Law, L.L. No. 6-2003). "Wetlands"
    means areas meeting any of three tests: Tidal Wetlands Act lands; areas of 2,500 square feet
    or more meeting the chapter's hydric soil and inundation criteria; and areas designated on
    the Wetlands and Watercourses Map, which the chapter defines as the Town of Mamaroneck
    Freshwater Wetlands Map dated December 1986 or the NYSDEC Tidal Wetlands Map, as
    amended. The chapter regulates a buffer extending 100 feet from a wetland or watercourse
    boundary. The Town's 1986 map is not published online; the state and federal wetland
    services below are the queryable depictions of the related state and federal mapping, and a
    miss in those services does not clear a parcel under the chapter's field criteria test.
 4. Town Chapter 8 (Coastal Zone Management) and the Town of Mamaroneck and Village of
    Larchmont Local Waterfront Revitalization Program (LWRP), approved by the Secretary of
    State in 1986. Section I of the LWRP records that the State's original coastal boundary, which
    followed Boston Post Road across the Town, was expanded on approval of the LWRP to
    include the entire Village of Larchmont and the entire unincorporated area of the Town of
    Mamaroneck, and its boundary description confirms that the coastal boundary includes all of
    the unincorporated Town and no part of the Village of Mamaroneck, which has its own LWRP.
    The NYS Department of State's Landward Coastal Boundary polygon service depicts the State
    coastal boundary, not this locally expanded boundary, so the LWRP text itself is the source
    applied to the Town parcels. The Village of Mamaroneck's own LWRP boundary is not
    depicted in any service queried for this supplement, so Village coastal status is not sourced
    here; see the Village rows.
 5. Village of Mamaroneck Chapter 342 overlay provisions. Two overlay districts exist. The
    Transit-Oriented Development (TOD) Overlay District, Section 342-30.1 (added November
    2014), whose mapping subsection states that the area comprising the district is indicated on
    the Zoning Map of the Village of Mamaroneck, and whose operative text at Section 342-30.1D
    runs to the underlying C-1 districts. The Harbor Island Scenic Overlay District, Article XVIII
    (added March 24, 2014 by L.L. No. 8-2014), whose adopting text places it along Boston Post
    Road across from Harbor Island Park and states that its area is indicated on the Village
    Zoning Map. A third overlay, the MAKER Zone Overlay District, exists only as Proposed Local
    Law Q of 2026, not adopted; it is recorded here as proposed only and is not applied to any
    parcel. The Village's current Zoning Map (adopted January 27, 2025, per Section 342-6 as
    amended by L.L. No. 3-2025) is kept in the Village Building Department; no queryable GIS
    depiction of either adopted Village overlay was found in any service below.
 6. Village Chapter 186 (Flood Damage Prevention). Section 186-3B adopts the FEMA panels for
    Community No. 360916 (effective September 28, 2007) and a long list of Letters of Map
    Revision, most amending panels 36119C0353F and 36119C0354F. Village Chapter 192 carries
    the Village's wetland permit requirement (per the Village's own floodplain management
    materials).

GIS services queried for every parcel, by polygon intersection against the parcel polygon from the
county parcel layers (MunicipalTaxParcels_Query layers 377 and 378), on December 24, 2026:

    Westchester County DataHub_EnvironmentandPlanning MapServer layer 207, Zoning
    Districts: read for every intersecting polygon, including its OVERLAY, SUBZONE1, SUBZONE2
    and SUBZONE3 fields. Result for the whole brief set: the OVERLAY field is blank for every
    polygon in both municipalities (a distinct values read of all MMT and MMV polygons returned
    no overlay value on any polygon), and no intersecting polygon is an overlay polygon. The
    county compilation therefore names no zoning overlay for any brief parcel, including neither
    Village overlay.
    Layer 157, Flood Plains (the county's DFIRM depiction; FLOOD values are the 100 and 500
    year floodplains).
    FEMA National Flood Hazard Layer, MapServer layer 28, Flood Hazard Zones (FLD_ZONE and
    SFHA_TF), the effective FIRM depiction, which incorporates Letters of Map Revision.
    Layer 217, NYS Regulated Wetlands (CLASS), and layer 154, National Wetlands Inventory
    (ATTRIBUTE, WETLAND_TYPE), each queried twice: once for direct intersection and once at a
   100 foot distance from the parcel, to test the buffer and adjacent area rules in item 3 above
   and Village Chapter 192.
   Layer 152, Steep Slopes (county depiction; categories 15 to 25 percent and over 25 percent).
   Also inventoried and not queried per parcel, because neither code ties any legal effect to
   them: layer 204, Hurricane Planning Zone (an evacuation planning depiction), layer 158,
   Aquifers, and layer 148, Watersheds (drainage divides). A title search of the county's ArcGIS
   Online organization returned no overlay district service for either municipality (its overlay
   titled services belong to other towns).


2. What each overlay does to the base district, one line per
overlay type

Town of Mamaroneck:

   Special Flood Hazard Area (Chapter 110, keyed to the FEMA FIRM): adds a floodplain
   development permit and the chapter's elevation and floodproofing construction standards,
   and restricts development in the regulatory floodway; it does not change the base district's
   permitted uses or bulk.
   Waterfront Revitalization Area, the coastal area as expanded by the approved LWRP (Chapter
   8): adds LWRP consistency review for actions in the area; it does not change uses or bulk.
   Wetlands and watercourses (Chapter 114): adds a Planning Board wetlands permit for
   regulated activities in a wetland, a watercourse, or the 100 foot buffer, which can take buffer
   area out of the practically buildable envelope; it does not change district uses or bulk.
   Steep slopes (county layer 152): depiction only. No Town or Village provision ties legal effect
   to the county slope layer and neither code creates a slope overlay district; on this record it
   changes nothing the base district allows.

Village of Mamaroneck:

   TOD Overlay District (Section 342-30.1): where it applies, over C-1 parcels in the mapped
   Washingtonville area, residence uses no longer need the Section 342-50 special permit, and
   the overlay substitutes its own bulk: FAR 0.6 for buildings of four or fewer units and 0.8 for
   five or more, bonusable to a maximum of 1.5 (with a further 0.3 Planning Board increase for a
   qualifying grocery), maximum coverage 50 percent, its own yard schedule, and 150 square
   feet of usable open space per unit.
   Harbor Island Scenic Overlay District (Article XVIII): caps any building in the overlay at three
   stories and 38 feet notwithstanding the underlying district, and bars the Building Inspector
   from approving an alteration, removal or demolition permit until the applications for the
   replacement improvement have been granted.
   Special Flood Hazard Area (Chapter 186, keyed to the FEMA FIRM): adds the Village floodplain
   development permit, reviewed by the Village Engineer, and construction standards that in the
   Village run to two feet above base flood elevation; it does not change permitted uses or bulk.
3. Parcel table: the 25 Town parcels

Every Town parcel carries the coastal designation in the first entry of its cell, because the
approved LWRP boundary includes the entire unincorporated Town; that is a sourced
determination from the LWRP text, not an assumption. "No other overlay shown" in a cell means
the parcel intersected no polygon in county layers 157, 217 or 154 (directly or within 100 feet) or
152, carried no overlay value in layer 207, and read Zone X, area of minimal flood hazard, in FEMA
NFHL layer 28.


  Parcel         Address                                     Overlay read

                                   Waterfront Revitalization Area (LWRP boundary as expanded
  1-26-
              Vine St              1986, entire unincorporated Town; Town Code Ch. 8). No other
  730
                                   overlay shown on the services named in section 1.

  1-27-       16 N                 Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
  106         Chatsworth Ave       shown.

              no street
  1-27-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              address on the
  150                              shown.
              parcel layer

  1-27-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              Murray Ave
  214                              shown.

              no street
  1-31-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              address on the
  112                              shown.
              parcel layer

  1-32-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              Byron Pl
  300.1                            shown.

                                   Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
                                   Slopes layer 152: 15 to 25 percent depiction on part of the
              no street
  1-33-                            parcel (depiction only, no code tie). No flood or wetland
              address on the
  599                              overlay shown. This is also the split base district parcel
              parcel layer
                                   recorded in the evidence pack; the overlay read does not
                                   settle it.

  1-33-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              2 Madison Ave
  602                              shown.

              no street
  1-34-                            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
              address on the
  148                              shown.
              parcel layer
Parcel      Address                             Overlay read

                       Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
         1370 Boston
4-10-1                 Slopes layer 152: 15 to 25 percent depiction (depiction only, no
         Post Rd
                       code tie). No flood or wetland overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-10-    1340 Boston   Hazard Area: FEMA NFHL Zone AE (SFHA_TF T) and county
268      Post Rd       Flood Plains layer 157, 100 year floodplain (Town Code Ch.
                       110). No wetland or slope overlay shown.

4-10-                  Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
         Weaver St
310                    shown.

4-10-                  Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
         Weaver St
321                    shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-10-    1330 Boston   Hazard Area: FEMA NFHL Zone AE and county layer 157, 100
463      Post Rd       year floodplain (Ch. 110). County Steep Slopes layer 152: 15 to
                       25 percent depiction (no code tie). No wetland overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-11-    1375 Boston   Hazard Area: FEMA NFHL Zone AE and county layer 157, 100
196.1    Post Rd       year floodplain (Ch. 110). County Steep Slopes layer 152: 15 to
                       25 percent depiction (no code tie). No wetland overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
4-11-    1385 Boston   Slopes layer 152: 15 to 25 percent depiction (no code tie). No
196.2    Post Rd       flood or wetland overlay shown; FEMA NFHL reads Zone X,
                       area of minimal flood hazard.

                       Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
4-11-    1395 Boston
                       Slopes layer 152: 15 to 25 percent depiction (no code tie). No
224      Post Rd
                       flood or wetland overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-11-    1415 Boston
                       Hazard Area: FEMA NFHL Zone AE and county layer 157, 100
232      Post Rd
                       year floodplain (Ch. 110). No wetland or slope overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-11-    1435 Boston
                       Hazard Area: FEMA NFHL Zone AE and county layer 157, 100
249      Post Rd
                       year floodplain (Ch. 110). No wetland or slope overlay shown.

                       Waterfront Revitalization Area (LWRP; Ch. 8). Special Flood
4-11-    1451 Boston
                       Hazard Area: FEMA NFHL Zone AE and county layer 157, 100
280      Post Rd
                       year floodplain (Ch. 110). No wetland or slope overlay shown.
  Parcel           Address                                   Overlay read

                                    Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
  4-12-      1289 Boston
                                    Slopes layer 152: 15 to 25 percent depiction (no code tie). No
  489        Post Rd
                                    flood or wetland overlay shown.

  4-7-       1262 Boston            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
  192        Post Rd                shown.

  4-8-       1240 W Boston          Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
  110        Post Rd                shown.

                                    Waterfront Revitalization Area (LWRP; Ch. 8). County Steep
  4-9-       1380 Boston
                                    Slopes layer 152: 15 to 25 percent depiction (no code tie). No
  194        Post Rd
                                    flood or wetland overlay shown.

             2155 Palmer            Waterfront Revitalization Area (LWRP; Ch. 8). No other overlay
  5-1-1
             Ave                    shown.



4. Parcel table: the 3 Village parcels

For both adopted Village overlays the only boundary source is the Village Zoning Map, which no
queried service depicts; the determinations below rest on the overlay provisions' own text. The
TOD overlay's operative text runs to underlying C-1 parcels, and all three brief parcels are
residence districts (RM-3, RM-3, RM-2) on the county compilation and the briefs. The Harbor
Island Scenic Overlay by its adopting text runs along Boston Post Road across from Harbor Island
Park; no Village brief parcel fronts Boston Post Road. Village coastal status under the Village's
own LWRP is not depicted in any queried service and is recorded as not sourced in each row.


  Parcel      Address                                    Overlay read

                             Special Flood Hazard Area: FEMA NFHL Zone AE (SFHA_TF T) and
                             county Flood Plains layer 157, 100 year floodplain (Village Code Ch.
                             186). TOD Overlay District: not named for this parcel; the overlay's
             35              operative text runs to C-1 parcels and this parcel is RM-3, and no
  8-19-
             Madison         queried service depicts the overlay boundary. Harbor Island Scenic
  403.1
             St              Overlay: not named; the parcel does not front Boston Post Road
                             across from Harbor Island Park. Village LWRP coastal boundary: not
                             depicted in any queried service, status not sourced. No wetland or
                             slope overlay shown.

  8-19-      46              Special Flood Hazard Area: FEMA NFHL Zone AE and county layer 157,
  89         Madison         100 year floodplain (Village Code Ch. 186). TOD Overlay District: not
             St              named for this parcel, on the same basis as 35 Madison St (RM-3
                             parcel; boundary not depicted in any queried service). Harbor Island
 Parcel     Address                                      Overlay read

                          Scenic Overlay: not named; no Boston Post Road frontage. Village
                          LWRP coastal boundary: not depicted in any queried service, status
                          not sourced. No wetland or slope overlay shown.

                          No overlay shown on the services named in section 1: FEMA NFHL
                          reads Zone X, area of minimal flood hazard; no county floodplain,
                          wetland (direct or within 100 feet), or zoning overlay polygon
                          intersects the parcel. County Steep Slopes layer 152 shows a 15 to 25
            919
                          percent depiction on part of the parcel (depiction only, no code tie).
 9-5-24     Palmer
                          TOD Overlay District: not named for this parcel (RM-2 parcel; the
            Ave
                          overlay's operative text runs to C-1 parcels). Harbor Island Scenic
                          Overlay: not named; no Boston Post Road frontage. Village LWRP
                          coastal boundary: not depicted in any queried service, status not
                          sourced.



5. Closing summary, Mamaroneck Town and Village parcels

   Brief parcels read: 28 (25 Town, 3 Village).
   Parcels with a named overlay: 27. All 25 Town parcels carry the Waterfront Revitalization Area
   designation from the approved LWRP text; 6 of the Town parcels (4-10-268, 4-10-463, 4-11-
   196.1, 4-11-232, 4-11-249, 4-11-280, all on Boston Post Road) are also in the FEMA Special
   Flood Hazard Area, Zone AE, on both the FEMA NFHL and the county Flood Plains layer; and
   both Madison Street Village parcels (8-19-403.1, 8-19-89) are in the Special Flood Hazard Area,
   Zone AE, on both flood services.
   Parcels with no overlay shown on the queried sources: 1 (9-5-24, 919 Palmer Ave), and it
   carries two qualifications stated in its row: a county steep slope depiction on part of the
   parcel, and an unsourced Village coastal status.
   Parcels not sourced: 0. Every parcel was answered by every GIS service queried and by the
   code and LWRP texts. One overlay type could not be sourced for any Village parcel: the Village
   of Mamaroneck's own LWRP coastal boundary, which no queried service depicts; that gap is
   recorded in each Village row rather than filled in.
   Wetlands, stated plainly: no brief parcel in either municipality intersects a NYS regulated
   wetland (county layer 217) or a National Wetlands Inventory wetland (layer 154), and none
   lies within 100 feet of one on either layer. That is a statement about the queried depictions.
   Town Chapter 114 also regulates wetlands meeting its field criteria and areas on the Town's
   own 1986 Wetlands and Watercourses Map, neither of which is a queried service, so a parcel's
   Chapter 114 status is not finally cleared by this supplement; the same caution applies to
   Village Chapter 192.
   Zoning overlays in the county compilation: none. The compilation's OVERLAY field is blank on
   every polygon in both municipalities, so the depiction that carries the base districts carries no
overlay for any brief parcel; the Village's two adopted overlays exist only on the Village Zoning
Map, and the determinations in section 4 rest on the overlay provisions' own text.
