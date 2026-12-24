# Tarrytown, Village of (Westchester County, NY): Adopted Zoning Map

## Status: NOT FOUND, HELD WITH CAUSE

The adopted Official Zoning Map sheet for the Village of Tarrytown is not posted online on any route checked on December 24, 2026. The map was certified by Local Law No. 7 of 2001, and the Village's own records since then amend it parcel by parcel by local law, but no copy of the sheet itself was found on the Village website, in the code publisher's attachments, in the Wayback Machine, or in any ArcGIS organization. The zoning depictions that exist online are a Village GIS feature service and Westchester County GIS compilations, neither of which is the adopted sheet. This folder therefore holds this README only.

## The map the code adopts

- Chapter 305, Zoning (eCode360 code TA1273).
- Section 305-2 (Article I, General Provisions, node 10676404, read in full on December 24, 2026): "The comprehensive zoning plan of land use, type, location and development intensity for the Village of Tarrytown is set forth in the text, map and schedule, in Section 305-11A, that constitute this chapter."
- The sheet is the "Official Zoning Map of the Village of Tarrytown, certified by Local Law # 7 of 2001," in the words of the Village's own later amending law quoted in the Board of Trustees minutes of November 17, 2014 (see Map-amending local laws below). Section 305-11A carries the schedule controlling land and buildings that the map accompanies.
- Chapter 305's published attachments are the zoning schedules, not the map: the publisher's file for the chapter is headed "305 Attachment 2, Zoning Schedule Column 2, Permitted Principal Uses" (Supp 58, May 2021). No map attachment exists for the chapter in the routes tried.

## What exists online instead (found, read, and not filed as the adopted sheet)

- Village ArcGIS organization: an ArcGIS Online account working for the Village (owner sam.weargis_tarrytown, services7.arcgis.com organization s3RveYKbIMP60J2F) hosts 18 items, among them a "Tarrytown Zoning Districts" feature service, tax parcels, planimetrics and a "Tarrytown Asset and Infrastructure Viewer." The zoning item is a GIS feature service with no description and no copyright text; it carries no title block, no certification and no sheet. It is a depiction, not the adopted map.
- Westchester County GIS organization (owner aeh2_wcgis) hosts "Village of Tarrytown Zoning Districts" web maps and applications. County compilations, excluded by program rule.
- Village of Tarrytown Comprehensive Plan 2007 (Village DocumentCenter item 277), Figure 2.2, "Zoning Map," is a reduced plan figure sourced on its face to "Village of Tarrytown, 2001." A figure inside a comprehensive plan is a reproduction for plan purposes, not the certified sheet, and it predates the 2014 map amendment below.
- The Village website's Departments page links out to the Westchester County tax maps for parcel lookup. No Village zoning map document is linked from the Village site in the pages read.

## Map-amending local laws identified

- L.L. No. 7-2001: certified the Official Zoning Map itself. This is the certification every later amendment cites.
- Zoning Map amendment quoted in the Board of Trustees minutes of November 17, 2014 (public hearing opened December 16, 2013): Section 2 rezones two parcels, "Parcel 1. Designated as Sheet 1.221, Block 129, Lot 1 is hereby rezoned from R-40 to Historic Commons (HC)" and "Parcel 2. Designated as Sheet 1.260, Block 134, Lot 5 is hereby rezoned from R-40 to Historic Commons (HC)," and Section 3 provides: "The Official Zoning Map of the Village of Tarrytown, certified by Local Law # 7 of 2001, is hereby amended to reflect the rezoning of two parcels noted in Section 2 hereinabove." Those two parcels are HC by force of that law's text, regardless of what any depiction shows.
- L.L. No. 9-2014 (adopted November 17, 2014): amended Section 305-38, Historic Commons HC Zone, clarifying the code applicable to the district "as adopted by the Board of Trustees on February 7, 2001." A text clarification of the 2001 district, recorded here because it fixes the HC district's governing date.
- Section 305-68, Battery Energy Storage Systems Overlay/Floating Zone (adopted July 2025, per the Village code as attached to a February 23, 2026 Rye Brook memorandum): the Village Board "may entertain the creation of battery energy storage system floating zones by the legislative amendment of the Village's Zoning Map," for eligible portions of parcels in the OB and MU districts near Interstate 287. The district floats until a later law applies it to a parcel; no parcel application was identified in the records read, so no sheet change follows from Section 305-68 alone yet.
- The Chapter DL Disposition List extraction for TA1273 was not completed in this pass because the Disposition List node was not retrieved through the fetch route. A full DL sweep for further "Zoning Map amendment" (NCM) entries is a named open item; the amendments above are the ones identified from Village records read directly.

## Route log (all tried December 24, 2026)

1. Code publisher attachments: eCode360 Chapter 305 (code TA1273). Article I (node 10676404) and Article II (node 10677587) were read through the text fetch route; the chapter's attachments in the publisher's files are the Zoning Schedules (Attachment 2 read, Supp 58, May 2021). Attachment filename probes in the publisher's pattern (TA1273-305a01.pdf through TA1273-305a05.pdf under ecode360.com/attachment/) each returned 404. Direct curl to ecode360.com returns 403 (Cloudflare challenge); code text was read through the text fetch route instead.
2. Village website and DocumentCenter: tarrytownny.gov is a CivicPlus site and its ordinary pages download by plain fetch (Departments page read, 200). Its DocumentCenter items surfaced by search are the Comprehensive Plan 2007 (item 277), local law drafts, and Building, Planning and Zoning Board forms and procedures (items 2084, 2400, 2407, 2654, 3117, 3134). No zoning map item was found. The text fetch route returned 403 for the Village search results page; that route is recorded as blocked to that fetch, and no live browser read is claimed.
3. Wayback Machine: CDX domain query for tarrytownny.gov with a zoning filter returned no zoning map URLs.
4. Publisher API endpoints: covered in item 1 above. No map document endpoint exists for this chapter in the endpoints tried.
5. Municipal ArcGIS organization: the Village working account and the county organization are documented above. Neither posts a sheet PDF; both post GIS depictions only, excluded as the adopted map by program rule.

## Caveat carried forward

Tarrytown district checks cannot be verified against an adopted sheet until the Official Zoning Map certified by L.L. No. 7-2001, as amended, is obtained by a route inside this fetch program. The two Historic Commons parcels named in the 2014 amendment, Sheet 1.221, Block 129, Lot 1 and Sheet 1.260, Block 134, Lot 5, read HC by force of that law regardless of any depiction. The Village and county GIS zoning layers may be used only as labeled depictions, never as the adopted map.

## ADDENDUM, Dec 24, 2026: FETCHED via live browser read

Status changed from NOT FOUND to FETCHED. The plain-fetch pass above could not render the Village DocumentCenter index; a live browser read of tarrytownny.gov on Dec 24, 2026 found the sheet through the site's own search: DocumentCenter item 296, "Zoning Map - 2019," filed under Zoning Board of Appeals (https://www.tarrytownny.gov/DocumentCenter/View/296/Zoning-Map---2019).

File: tarrytown-official-zoning-map-ll7-2001-sheet-2019.pdf (1,204,681 bytes, 1 page, PDF created April 3, 2019). Title as printed: "Village of Tarrytown / WESTCHESTER COUNTY, NEW YORK," "Zoning Map - § 305-5," scale 1 inch = 500 ft. Certification block, signed by the Village Clerk: "CERTIFIED BY THE VILLAGE CLERK AS THE OFFICIAL ZONING MAP OF THE VILLAGE, LOCAL LAW NO. 7 OF 2001." The sheet's Zoning Map Amendments table runs from 1955 through 2001 (Historic Commons District). Cross-check: eCode360 Chapter 305 (TA1273) lists only Attachments 1 to 10 (schedules and a flowchart), no map attachment, so the Village DocumentCenter copy is the source of the adopted sheet. Caveat: the amendments table on the sheet ends at 2001; the post-2001 map amendments identified in the route log above (the 2014 Historic Commons rezoning of Sheet 1.221 Block 129 Lot 1 and Sheet 1.260 Block 134 Lot 5) are fixed by their law text and are named holds against this sheet until drawn on a later one.
