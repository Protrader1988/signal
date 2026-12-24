# Pleasantville, Village of (Westchester County, NY): Adopted Zoning Map

## Status: NOT FOUND, HELD WITH CAUSE

The adopted Zoning Map sheet for the Village of Pleasantville is not posted online on any route checked on December 24, 2026. The only zoning map the Village itself posts carries, printed on its face, the words "FOR GENERAL INFORMATION ONLY / NOT OFFICIAL ZONING MAP." A self-disclaimed depiction is not the adopted sheet and is not filed here as one. This folder therefore holds this README only.

## The map the code adopts

- Chapter 185, Zoning (eCode360 code PL1550), adopted March 22, 1999 by L.L. No. 2-1999.
- The Zoning Map is the map "as set forth in § 185-5 of this chapter" (§ 185-19B, read on eCode360, Article IV, node 10904496). Map amendments proceed under § 185-58 (per the Village's own draft local law form, "A Local Law to Amend the Zoning Map of the Village of Pleasantville Pursuant to Section 185-58," Village DocumentCenter item 1429).
- Chapter 185's eCode360 attachments are Schedules I through VII and Appendix I only. There is no map attachment.

## What the Village posts instead (found, read, and rejected as the adopted sheet)

- Source: Village of Pleasantville website, Building Department page (http://www.pleasantville-ny.gov/1650/Building-Department), link "Zoning Map (PDF)," resolving to DocumentCenter item 189: https://www.pleasantville-ny.gov/DocumentCenter/View/189/Zoning-Map-PDF
- Downloaded December 24, 2026: PDF, 1 page, 532,968 bytes, MD5 400b6a3844824ee944de1510cd7b911c, PDF created May 26, 2021 (PDFium). A Wayback Machine capture of the same item dated January 17, 2026 is byte-identical.
- Title as printed: "EXISTING ZONING / Village of Pleasantville, New York." Preparer: Hardesty & Hanover. Revision line as printed: "Last Revised on May 18, 2021." Disclaimer printed on the sheet: "FOR GENERAL INFORMATION ONLY / NOT OFFICIAL ZONING MAP." Source drawing path printed on the sheet: ExistZoningGIS-1000Scale_36x27_Color_Coded.dwg (a GIS export, scale 1 inch to 1,000 feet in the file name).
- The sheet was rendered and read: full village coverage, color districts with a full legend (RRR, RR, R, R-1, R-2, R-2A, R-3, R-4, R-PO, RO-2, RO-3, C-O, A-1, A-2, B, B-1, B-2, M-1, PF, PUD, plus the Special Character Overlay and the Central Business Parking Overlay), lot lines and district labels legible at lot scale. Legibility is not the problem. The problem is the sheet's own disclaimer: it is not the official map.
- Disposition: the downloaded file was removed from this folder after documentation, following the batch 1 treatment of the Bronxville county compilation (rejected depictions are documented, not filed). Its size and MD5 above let any later fetch verify identity.

## Amending local laws identified

From the Chapter DL Disposition List on eCode360 (node 10905414), read in full on December 24, 2026. Every entry with the subject "Zoning Map amendment" (disposition NCM):

- L.L. No. 3-1999, adopted 3-22-1999
- L.L. No. 13-1999, adopted 11-22-1999
- L.L. No. 8-2007, adopted 10-8-2007
- L.L. No. 1-2014, adopted 2-10-2014
- L.L. No. 5-2019, adopted 7-22-2019

No "Zoning Map amendment" entry appears after July 22, 2019 in the published list. The Hardesty & Hanover sheet's revision date (May 18, 2021) postdates the last adopted map amendment, so the depiction is temporally consistent with the adopted map through 2019. That consistency does not cure the disclaimer.

Pending, not adopted as of the records read: the Lennar (US Home, LLC) Campus Drive rezonings, to rezone 8 Carey Court (SBL 99.15-1-12) from RRR to C-O and 1 and 3 Campus Drive with 8 Carey Court to PUD, draft local laws of 2026 under § 185-58, public hearing scheduled October 26, 2026, no vote taken as of the November 30, 2026 Board work session. If adopted, these will change the map and will not be on the 2021 sheet.

## Route log (all tried December 24, 2026)

1. Code publisher attachments: eCode360 Chapter 185 lists Schedules I through VII and Appendix I only. No map attachment exists.
2. Village website and DocumentCenter: the Building Department page's only map link is DocumentCenter item 189, the disclaimed Hardesty & Hanover sheet documented above. No other map item found.
3. Wayback Machine: CDX dump for pleasantville-ny.gov (5,000 URLs) shows DocumentCenter item 189 and an older village site file path, building-and-code-enforcement/files/updated-zoning-map, which returns a 301 in the January 2026 capture; the replay attempt hit the Internet Archive's temporary offline page. No capture of an official sheet was found.
4. Publisher API endpoints: eCode360 chapter, article, New Laws and Disposition List nodes read directly (direct curl to ecode360.com returns 403; the text fetch route reads the nodes). No map document endpoint exists for this chapter.
5. Municipal ArcGIS organization: ArcGIS Online public search found no Village of Pleasantville organization or hosted zoning service. The zoning services that exist for this area are Westchester County compilations, excluded by program rule, and one services8.arcgis.com "Zoning" service whose extent is not the Village.
6. Corroboration: the independent tracker zoningpoint.com states, for Pleasantville, "We couldn't find an official zoning map published online by the municipality of Pleasantville."

## Caveat carried forward

Pleasantville's 64 held briefs cannot be checked against an adopted sheet until the official map is obtained by a route outside this fetch program. The Hardesty & Hanover depiction may be used only as a labeled depiction, never as the adopted map, and any lot whose district matters should be treated as unverified until the official sheet is read.

## Second wave addendum, December 24, 2026 (municipal-site and DocumentCenter wave)

Context: the first wave found the Village's only posted zoning map by following the Building Department page link. This wave applies the route that found Elmsford's adopted sheet the same day: search engine queries against the municipal domain aimed at the DocumentCenter, and a direct read of the DocumentCenter itself, in case a sheet sits in the Center without a page link. Online routes only; no one was contacted; nothing was written to GitHub.

### Route 1: Search engine queries against pleasantville-ny.gov

Two queries were run December 24, 2026: "zoning map" against the Village domain, and "map" against the DocumentCenter View path. The DocumentCenter items the index returns are: item 189, the Hardesty & Hanover sheet documented and rejected in the first wave; item 404, the Pleasantville Parking Map; item 459, the Village Master Plan Update of 1995 (with Marble Avenue updates); item 674, the 2025 Roadway Pavement Management Program; and item 1429, the draft local law form for zoning map amendments. No other zoning map item exists in the Village's DocumentCenter index. The Building Department page's only zoning map link remains item 189.

### Route 2: DocumentCenter read directly

The DocumentCenter index page was read directly on December 24, 2026. The Center is script driven and the text fetch route returns only the page shell (site title and footer), so its category folders cannot be enumerated through the fetch route; the enumeration in Route 1, through the search engine index of the Center's own View items, is the complete listing this route can produce, and it contains no adopted sheet.

### Route 3: The 1995 Master Plan zoning figure (found, read, and rejected as the adopted sheet)

DocumentCenter item 459, the Village Master Plan Update of 1995, prints a page headed "Village Zoning Map" credited to Saccardi & Schiff, Inc. It is a figure inside a planning document, and the plan's own text disclaims the equivalence this program would need: "The Master Plan Update-1995 is not equivalent to a revised zoning ordinance," and "It must be emphasized, however, that the land use map does not represent recommended changes to the village zoning map." A 1995 plan figure is not the adopted sheet, and it predates the five adopted map amendments listed in the first wave (1999 through 2019). Documented here as a rejected depiction; not saved to this folder, following the first wave's treatment of rejected depictions.

### Route 4: Village GIS and planning pages

The Village publishes no GIS application and no planning page carrying a zoning sheet. The only map links on Village pages are the parking map, the State and County roads map, and item 189.

### Result after this wave

No adopted sheet found. The Village publishes exactly two zoning depictions, the Hardesty & Hanover sheet it disclaims on its face ("FOR GENERAL INFORMATION ONLY / NOT OFFICIAL ZONING MAP") and the 1995 Master Plan figure, and neither is the adopted map. Status: still HELD WITH CAUSE, now on a two wave exhaustion log for the municipal-site routes. The 64 briefs stay held on the same cause stated in the first wave.
