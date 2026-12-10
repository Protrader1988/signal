# Peekskill lot 32.8-4-21 (L.L. 5-2018, R-6 → WF-2) — location memo

Date of hunt: December 10, 2026. Question from Claude (via the Peekskill pack build): Local Law 5-2018 rezoned lot **32.8-4-21** from R-6 to WF-2, but that SBL does not exist in the current county parcel layer. Find its current SBL and/or street location so the amendment can be applied.

## ANSWER

**Old lot 32.8-4-21 was absorbed into present lot 32.8-4-2.1 — 645 Main Street (the 82-unit Wilder Balter affordable housing site, the former Charcoal Tablet Mill property). Confidence: MODERATE-HIGH** (strong convergent circumstantial evidence; no single document in hand recites old lot 21's own address or its merger — see "What remains unverified").

For the derived layer: apply the L.L. 5-2018 R-6 → WF-2 amendment to parcel **32.8-4-2.1 (645 Main St)**. Note the whole Main/Central wedge already reads WF-2 in the City's current zoning depiction, so the practical effect is confirming 2.1's WF-2 status with the 2018 amendment cited, not changing a live R-6 parcel.

## 1. What L.L. 5-2018 actually says (verbatim)

The entire substantive content of the law is one row added to the Table of Zoning Map Amendments (Ch. 575, Attachment 1). Read from the DOS-filed PDF image (not just the OCR text layer — the page was rendered and read visually to rule out a "2.1" vs "21" misread):

- Adoption Date: **10-9-18**
- Change: **R-6 to WF-2**
- Premises: **"32 8-4-2 1"** — i.e. Section 32.8, Block 4, Lot 21. The string is typeset with spaces in place of periods, and the final element is "2 1" with no period between the digits: lot **21**, not lot 2.1.

The law gives **no street address, no owner name, no metes and bounds, and no map exhibit**. It was adopted by the Common Council October 9, 2018 and filed with the Secretary of State October 16, 2018. Source: `hidden_files/peekskill-map-hunt-wave2-2026-12-09/Peekskill_LL5-2018.pdf`.

## 2. The block today — lot 21 is one of many numbers that no longer exist

Tax block 32.8-4 (the wedge between Main St on the north, Central Ave on the southwest, in Peekskill's waterfront/TOD area) now contains exactly **five** parcels in every current source checked:

| Current SBL | Address | Owner (2025 roll) | Class | Acres |
|---|---|---|---|---|
| 32.8-4-1 | 444 Central Ave | Walter G Legge Co Inc | 710 (manufacturing) | 1.15 |
| **32.8-4-2.1** | **645 Main St** | **645 Main Hsg Dev Fund Co Inc** | 411 (apartments) | 1.9 |
| 32.8-4-5.1 | 638 Central Ave | 638 Central Ventures, LLC | 421 | 0.13 |
| 32.8-4-6.1 (was plain "6" in the 2023 vintage) | 709 Main St | Peekskill Housing Authority | 682 | 0.65 |
| 32.8-4-7 | 650 Central Ave | 650 Central Avenue LLC | 480 | 0.1 |

Lots 3, 4, 8–20 and 21 are all gone — the block was consolidated, and the three suffixed parcels (2.1, 5.1, 6.1) are the mergers. Sources, all in agreement: (a) Westchester County parcels as republished by NYS ITS (services6.arcgis.com `Westchester_County_Parcels`, roll year 2025, spatial year 2025); (b) the City of Peekskill's own `PKS_Tax_Parcels` ArcGIS service; (c) a 2023-vintage Westchester County parcel service (services1.arcgis.com `Westchester_NY_Tax_Parcels`) — same five parcels, with lot 6 not yet suffixed.

**Route note on the county's own host:** the MunicipalTaxParcels_Query service itself (Layer 429, Peekskill Parcels) could not be read from this machine — both county hosts (giswww.westchestergov.com and q-giswww.westchestercountyny.gov) returned an empty reply (curl exit 52) on repeated attempts, including with a browser user-agent; the same county-host behavior the White Plains inputs fetch hit on Dec 10, 2026. The county parcel data above is the same Westchester County parcel dataset served through the NYS ITS republication and the City's own service, cross-checked three ways.

## 3. Why old lot 21 sits inside 32.8-4-2.1 (645 Main St)

1. **2.1 is the block's one big consolidation, and it was created in exactly the rezoning's window.** By January 2, 2019 the assembled site had been surveyed as a single parcel (Badey & Watson, "Survey of BCP Site — WB 645 Main LLC," survey area 1.807 acres), and the executed NYSDEC Brownfield Cleanup Agreement for the site (Index No. C360186-06-19, July 9, 2019) already identifies the land as **"Tax Map/Parcel No.: 32.8-4-2.1 (portion of), Street Number: 645 Main Street"** (BCP site 1.514 acres within the parcel; owner of record at signing: Indian Brook IG LLC). So the multi-lot merger that produced 2.1 closed between the October 2018 tax map (which still carried lot 21) and the start of 2019.
2. **The development timeline brackets the rezoning.** Wilder Balter's 645 Main Street proposal was before the Common Council in the same fall-2018 work sessions that handled the season's zoning items (Council work-session agenda, Granicus: item 1 "Proposed Development – 645 Main Street – By: Wilder Balter," alongside the Planning zoning items). The single-lot R-6 → WF-2 rezoning was adopted **October 9, 2018**; the project's WF-2 special permit followed on **April 22, 2019** (Common Council resolution #J2) and site plan approval **May 14, 2019** (both recited in the Sept 9, 2019 council minutes authorizing the county HIF agreement for the project). A one-lot zoning fix six months ahead of the special permit, for the one lot in the assemblage not already WF-2, is the standard sequence.
3. **The zoning geography fits and the alternatives don't.** The City's current Zoning_Districts layer draws the entire Main/Central wedge as WF-2 ("Waterfront Inland"): lots 1, 5.1 and 7 fall 100% inside its WF-2 polygon and 2.1 falls 90% inside (centroid and boundary test run Dec 10, 2026) — i.e., the wedge was WF-2 apart from the lot the 2018 law moved. The City's April 2009 zoning sheet likewise shows an R-6 patch adjoining the WF-2 area at Central Ave (read at sheet scale, supporting only). Of the other mergers: 5.1 is a 0.13-acre sliver (638 Central Ave) — a lot-line adjustment, not an assemblage; lot 6 was still plain "6" in 2023 and only later became 6.1, so its change postdates the rezoning by years; lots 1 and 7 never changed number. Every disappeared lot number in the block (3, 4, 8–21) was absorbed overwhelmingly into the 1.9-acre 2.1.
4. **What the site is:** 645 Main Street — 82 mixed-income apartments by Wilder Balter Partners / WB 645 Main LLC with the Housing Action Council, built 2020–2023 on the remediated Charcoal Tablet Mill brownfield (NYSDEC BCP site C360186), fronting both Main St and Central Ave, immediately west of the Kiley Youth Center (the Housing Authority's 709 Main St parcel, lot 6.1).

## 4. What remains unverified

- No document in hand names old lot 32.8-4-21 by street address or owner, and none recites the consolidation deed that folded it into 2.1. The identification rests on the timing, the block's consolidation pattern, and the project's approval sequence — convergent, but circumstantial at the individual-lot level.
- The document that would close it: the **October 9, 2018 Common Council minutes / public-hearing notice** for L.L. 5-2018 (City AgendaCenter; minutes files for surrounding meetings — e.g. Sept 9, 2019 and Oct 15, 2019 — were read live in this hunt, but the AgendaCenter search URL failed with a network error in this session and the Oct 2018 file was not located), or the assemblage's consolidation deed (county clerk records — named here as the closing record only; not pursued).
- The DECinfo Locator document set for BCP site C360186 was sampled (executed BCA + Exhibit A survey, COC package), not exhausted; the RAWP/FER survey figures may annotate the old lot lines and would be the next online read if a firmer pin is needed.
- The City's April 2009 sheet was used only as a supporting read (R-6 patch at Central Ave); its raster resolution does not support a parcel-level district call for this wedge.

## 5. BONUS KEY — L.L. 4-2018, lot 23.14-1-3: SOLVED the same way

L.L. 4-2018 (adopted 8-20-18, DOS-filed Sept 21, 2018) rezoned **six** lots C-3 → C-4: **23.14-1-2, 23.14-1-3, 23.14-1-4, 23.14-1-5, 23.14-1-6 and 23.14-1-7** (verbatim from the filed law; no addresses in the law itself). The Council work-session agenda names the item by address: **"Zoning Map Change from C-3 to C-4 – 1002-1018 North Division Street."**

Today block 23.14-1 holds lots 1 (1000 Division St N), 2 (1002), **4.1 (1004)**, 5 (1014), 6 (1008), 7 (1018) — lot 3 is missing and lot 4 carries the merger suffix. Centroid sequence running north on Division St: 1 → 2 → **4.1** → 5/6 → 7; lot 4.1 sits exactly in the slot lots 3+4 occupied, directly north of the unchanged lot 2. Ownership is a single assemblage cluster (Saben Realty Corp holds lots 2, 4.1 and 5; 1018 North Division Street LLC holds 7; Krista Inc holds 6).

**Conclusion: old lot 23.14-1-3 was merged into present lot 23.14-1-4.1, 1004 Division St N.** Apply the L.L. 4-2018 C-3 → C-4 amendment to 23.14-1-4.1. Confidence: **MODERATE-HIGH** (sequence position + the ".1" change suffix on lot 4 while lot 2 kept its plain number + the single-applicant assemblage). Same caveat as the main key: geometry cannot exclude a split of lot 3 between lots 2 and 4.1, but the suffix pattern points to 4.1 as the absorbing parcel.

## Sources read in this hunt

- Peekskill_LL5-2018.pdf/.txt and Peekskill_LL4-2018.pdf/.txt (wave-2 folder, DOS filings) — LL5 p.2 rendered and read visually.
- NYS ITS / Westchester County parcels (services6.arcgis.com, roll 2025): full section 32.8 pull (129 parcels), block 23.14-1 pull, geometry/bbox/centroid analysis.
- City of Peekskill `PKS_Tax_Parcels` and `Zoning_Districts` ArcGIS services (city org JkJtWZlydMmt6KMo): block pulls; WF-2 polygon overlay test.
- 2023-vintage Westchester_NY_Tax_Parcels (services1.arcgis.com): block 32.8-4 pull (lot 6 still unsuffixed).
- NYSDEC BCP site C360186: executed Brownfield Cleanup Agreement (Jul 9, 2019) incl. Exhibit A survey (Badey & Watson, Jan 2, 2019); Certificate of Completion package (Dec 7, 2021).
- City of Peekskill Common Council minutes, Sept 9, 2019 (645 Main IMDA; recites special permit res. #J2 of Apr 22, 2019 and site plan of May 14, 2019) and Oct 15, 2019 (AgendaCenter).
- Council work-session agenda (Granicus, fall 2018): 645 Main proposal + C-3→C-4 item at 1002-1018 North Division St.
- City of Peekskill April 2009 zoning map sheet (wave-3 folder) — supporting read only.
- County MunicipalTaxParcels_Query (Layer 429): NOT readable from this machine (empty reply, both hosts) — equivalent county data used via the republications above.
