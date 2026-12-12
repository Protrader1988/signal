# STAMFORD, CT — SOURCE CAPTURES

**Pack status: awaiting Muse verification**
Key verbatim captures and source data behind STAMFORD_FETCH_MEMO.md and district-ledger.md. Quotation marks are used only where the wording was captured verbatim in this fetch; other entries are section-cited operative text.

---

## S-1. Sources used (all actually read in this fetch)

| # | Source | Form / vintage |
|---|---|---|
| 1 | City of Stamford Zoning Regulations, full book — `https://images1.loopnet.com:443/d2/lF3F32XBN_icIogY27MQNhw4YQsJarHO6kLS0wtOvx0/Stamford%20Zoning%20Regulations.pdf` | The City's own regulations PDF dated **August 15, 2025** (complete book, 36,116 extracted lines), mirrored on a LoopNet CDN posting. All §5, §1, §12 and Appendix B/C reads are from this copy unless a city document is named. |
| 2 | City of Stamford Zoning Regulations, combined document — `https://www.stamfordct.gov/home/showpublisheddocument/45009/638918049538100000` | City site (stamfordct.gov); amendments through **May 31, 2026**. Fetch-shell read truncates to front matter + TOC; used for currency confirmation. |
| 3 | Regulations landing page, as printed on the cover of source 2: `https://www.stamfordct.gov/government/boardscommissions/zoningboard/zoningregulations` | City site. |
| 4 | §1 (city doc 39623), Appendix A (doc 39613), §7 (doc 39639) — stamfordct.gov showpublisheddocument | **June 30, 2025** text. §7 read in full from doc 39639. |
| 5 | Appendix B (city doc 54552; older copy 47225) | **May 31, 2026** text. Header rule printed in App B: "In case of a conflict between APPENDIX B and the District Regulations of Section 5, the District Regulations shall prevail." |
| 6 | §12.H Construction Cost Index page (city doc 50423) | "Construction Cost Index – January 2026": Dec 2025 CCI 14,118.46, +234%, multiplier 2.34. |
| 7 | App 224-19 amendment text (city doc 36474); App 226-27 legal notice (doc 55208) and referral/narrative (doc 54280); App 226-15 approval docs (56257 / 55198); App 226-20 (doc 55202) | City site. |
| 8 | City of Stamford Zoning Map viewer — `https://www.arcgis.com/apps/webappviewer/index.html?id=1ea803054a1f4d049f3bcc7035d2c20c` | URL as printed on the Regulations cover. App config and web map (item 0c8442432d2343d78f74ac477444ebcb) read via the stamfordct.maps.arcgis.com sharing REST API. |
| 9 | City ArcGIS Server — `https://stamfordgis.org/public/rest/services/AGOL_Zoning/MapServer` | ArcGIS 10.91; serviceDescription "City of Stamford Zoning". Layers 3 (Zoning) and 7 (Parcel) queried directly (counts + value census). |
| 10 | Corporation Counsel opinion, May 18, 2017 — `http://boardofreps.org/Data/Sites/43/userfiles/legal_opinions/170518_zoning_moratorium.pdf` | Moratoria sweep. |
| 11 | City Maps page — `https://www.stamfordct.gov/government/operations/land-use-bureau-planning-zoning-housing-epb/maps` | Lists "Zoning & Comprehensive Plan Interactive Map" and "Zoning Map (PDF)". |
| 12 | county-cad.org, "City of Stamford Zoning Map" guide (secondary) | States the downloadable reference map shows amendments through **October 24, 2024** and that the legally official map is maintained by the Land Use Bureau. Secondary source only. |

---

## S-2. §1.B.1 — district frame and the adopted map instrument (source 1, book pp. 1-2/1-3)

District list (§1.B.1): ARD-D, B-D, C-B, C-C, C-D, C-G, C-I, C-L, C-N, CSC-D, C-WD, DW-D, HCD-D, HT-D, IP-D, M-D, M-G, M-L, MRD-D, MX-D, NX-D, P, P-D, R-10, R-20, R-5\*, R-6, R-7½, RA-1, RA-2, RA-3, R-D, R-H, R-HD, RM-1, R-MF, SRD-N, SRD-S, TCD-D, V-C, and the UROD overlay.

> "Districts marked with "*" are Design Districts for which the additional requirements of Subsection 1.B.6. apply."
> "The boundaries of these Zoning Districts are hereby established as shown on a map entitled **"Zoning District Map of the City of Stamford", dated November 30, 1951, as amended, which is hereby made part of these Regulations.**"

## S-3. §1.B.4 and §1.B.6 — conflict rule and design-district review (source 1, p. 1-3/1-4)

> §1.B.4: "No Building, Structure or land shall be used in any manner except in conformance with the Use Regulations established in Sections 4 and 5, and the LAND USE SCHEDULE under APPENDIX A. **In case of a conflict between the Use Regulations in Sections 4 or 5 and APPENDIX A, the regulations of Sections 4 or 5, respectively, shall govern.**" (223-07, 225-03)
> §1.B.6: "**All Development and Redevelopment in Design Districts** (marked with an asterisk ("*") on the List of Zoning Districts in Subsection 1.B.1.) **shall be subject to Site and Architectural Plan Review pursuant to Section 2.D. of these Regulations.**" (223-07)

## S-4. Single-family districts — §5.X (225-07) (source 1, pp. 5-92/5-93)

> §5.X.3: "In any Single-Family District, a Building or other Structure may be erected, altered, arranged, designed, or used, and a Lot may be used for any of the Uses listed in Table I, APPENDIX A of these Regulations."
> §5.X.4 standards table: Minimum Lot Area — RA-3 **3 acres (130,680 sf)**, RA-2 **2 acres (87,120 sf)**, RA-1 **1 acre (43,560 sf)**, R-20 **20,000 sf**, R-10 **10,000 sf**, R-7½ **7,500 sf**; Street Frontage 200'/200'/125'/100'/75'/60'; **Density "(1) Dwelling Units per Lot: 1"** (footnote 1: "excluding ADUs"); FAR 0.15/0.2/0.25/0.3/0.5/0.6; Maximum Building Coverage 10%/10%/15%/15%/20%/25%.

Appendix A, "Dwelling, Multi-Family" row for RA-1/2/3, R-20, R-10, R-7½: "–" (not permitted).

## S-5. R-6 — §5.Z.2.a (source 1, p. 5-96)

> "In any R-6 district a Building or other Structure may be erected, altered, arranged, designed or used and a Lot or Structure may be used As-of-Right for any of the following purposes and no other: a. **Single family detached Dwellings, two-family detached Dwellings; one per Lot. Multiple Dwellings are specifically prohibited.**"

## S-6. R-5 — §5.AA (source 1, pp. 5-98 to 5-100)

> §5.AA.2: "All projects located on Lots of 30,000 square feet or more, and all applications for R-5 Special Permit Uses shall be subject to approval of site and architectural plans by the Zoning Board. R-5 projects located on Lots of less than 30,000 square feet shall be subject to review and approval by the Zoning Enforcement Officer."
> §5.AA.3.a (as-of-right): "Dwelling — single family, two family and multifamily."
> §5.AA.5.a: "Minimum Lot Area: One Family Dwelling: 5000 sq. ft. Two Family Dwelling: 6000 sq. ft. **Multi-family Dwelling: 9000 sq. ft.**"
> §5.AA.5.f: "For all Lots 30,000 square feet or more there shall be at least **2,500 square feet of Lot Area per dwelling**. For all Lots less than 30,000 square feet there shall be at least **3,000 square feet of Lot Area per Dwelling Unit**."
> §5.AA.5.g: "Below Market Rate Requirements: Below Market-Rate Housing shall be provided pursuant to Section 7. of these Regulations. **A premium Density bonus not to exceed 22 Dwelling Units per acre on Lots with an area of 30,000 square feet or more may be permitted with Zoning Board approval by Special Permit, if all required BMR Units, except for fractional units, are provided on-site.** (220-13)"

## S-7. HCD-D — §5.M.4 (source 1, pp. 5-39/5-40)

> "5.M.4. **Permitted Uses (all by Special Permit)**: a. Hospital. A minimum of seventy five percent (75%) of the total Floor Area shall be a facility licensed by the State of Connecticut Department of Health as a hospital… b. Related and Supportive Uses. Medical Professional Offices; Professional Pharmacy; Nursing Home; **Residential Uses; Faculty and Staff Housing**; Child Daycare Center; Physical Culture Establishment."
> §5.M.3.c: "Minimum Acreage. **Eight (8) acres** not separated by public Streets or public rights of way."
> §5.M.5.b: "Floor Area Ratio (FAR). The maximum allowed Floor Area Ratio shall be **1.25**… Faculty and Staff Housing means Dwelling Units limited to occupancy by the Hospital employees and/or their immediate family members."
> §5.M.6.a: no building permit until the Zoning Board has approved "(1) Designation of the property to the HCD-D zone; (2) Approval of a General Development Plan; (3) Approval of a Special Permit for all requested uses; and (4) Approval of a Final Site Plan."

## S-8. HT-D — §5.N.3.d and §5.N.4 (source 1, pp. 5-46/5-47)

> §5.N.3.d: "**Multifamily Residential: Subject to Special Permit approval by the Zoning Board**, new buildings may be constructed, and existing building(s) may be adaptively reused and/or redeveloped, in whole or in part, for multifamily residential use."
> §5.N.4: "a. Minimum Lot Size 0.5 acres; b. Maximum Building Coverage 60%; c. Maximum Lot Coverage 75%; d. Maximum Building Height Lesser of 4 Stories / 60 feet; e. Maximum FAR 1.0 inclusive of up to 0.35 Residential/Senior Housing; f. Residential Density Divider — Senior Housing 1,250 sf; Homeownership Housing 1,500 sf (1,400 sf when all required BMRs are provided onsite); Rental Housing 1,600 sf (1,500 sf when all required BMRs are provided onsite); g. Minimum Building Setbacks … Front 15 feet, Side 15 feet, Rear 30 feet; h. Distance between Standalone Residential and Industrial Buildings 50 feet…; j. BMR Requirement. Below Market Rate Housing shall be provided pursuant to Section 7."

## S-9. IP-D — §5.O.3 and §5.O.7 (source 1, pp. 5-50 to 5-52)

§5.O.3 permitted uses (operative text): "a. Affordable Student Housing and Dormitories (225-09); b. Experimental Electronic Laboratories…; c. Research Laboratories; Administrative Offices; … Child Day Care Center. (95-021; 225-09); d. Any use conducted entirely within a Building consisting of the non-retail sale of goods; the providing of professional, personal or commercial services; or the fabrication, assembling or other handling of [listed light products]…; f. Schools (without dormitories)…; g. Colleges and Universities. (216-04); h. Art Gallery or Studio, Non-Profit (225-09); i. Data Center (225-09); j. Faculty of Staff Housing for College and Universities (225-09); k. Innovation Center (225-09); l. Media Lab (225-09); m. Laboratory, Analytical (225-09)." — No general multifamily use appears.
> §5.O.7.a: "Floor Area Ratio, shall not exceed a maximum of **0.25**… and Building Coverage shall not exceed a maximum of **twenty-five percent (25%)**… **No Building shall exceed two (2) Stories in height or forty feet (40') in height.**"
> §5.O.9: "All applications for Development and Redevelopment within the IP-D District, shall be accompanied by and subject to approval of a General Development Plan (GDP) pursuant to Section 2.H."

## S-10. M-D — §5.P.4.c (source 1, p. 5-57)

> "In the case of any M-D Designed Industrial District described in Subsection 5.P.1 herein, **the Zoning Board in its sole discretion may authorize residential use consistent with R-5 standards** or in the case of any M-D Designed Industrial District described in Subsection 5.P.1.f herein, the Zoning Board in its sole discretion may authorize any further Uses listed as permitted As-of-Right in the M-G District in Appendix A…, upon a finding that the nature, proportion and arrangement of requested uses are appropriate for the integrated functioning of the planned Development and the surrounding neighborhood, and satisfy the review standards of Section 2.D. Site Plan Review and Section 2.C. Standards and Conditions (for Special Permit Uses). (205-06)"

§5.P.2's permitted-use list (labs, offices, accessory uses, public school, Data Center, Innovation Center, Laboratory Analytical, Media Lab) contains no dwelling use; the §5.P.2 special-permit list is cannabis uses only (223-17MOD).

## S-11. Park District — §5.V.2 (source 1, p. 5-86)

> "Uses and Structures permitted in these districts are those intended for active and passive recreational purposes as well as other customary park and educational uses and Structures incidental thereto… **All other business, commercial and municipal uses and Structures not directly incidental to the above Permitted Uses and Structures are prohibited.**"

## S-12. M-G — §5.Q.2/§5.Q.3 (source 1, p. 5-59)

> §5.Q.2: "In any M-G district a Lot, Building, or other Structure may be erected, altered, arranged, designed, or used, for the purposes and in the same manner as uses designated in Appendix A, Table I."
> §5.Q.3 Special Permit list (operative text): Adult Establishment; Auto Service Station; Auto Truck Storage Area; Auto Wrecking Area, Junk Yard; Automatic Car Wash Establishments; Beach Club; Chemical Mfg. & Storage; Child Day Care Center; Demolition Materials Recycling Facility; Emergency Shelter; Family Day Care Home; Fire Station Volunteer; Historic Site; Medical Marijuana Dispensary Facility; Microwave Transmission Facilities; Official Emissions Inspection Station; Public Libraries; Public Utility Generating Plant; Radio & Television Broadcasting Stations & Masts; Recycling Preparation Operation; Roller Skating Rink; Sand & Gravel Pit; School, Non-Public; Tennis Courts, Indoor; Yacht Club. — No dwelling use.

## S-13. Appendix B footnotes (source 1, pp. B-3 to B-10)

> **Fn 2** (C-C setbacks): "Front setback: 10 feet from the Curb Line (15 feet from the Curb Line on Commercial Streets)… Side and rear setback: None required within 70 feet of a Curb Line; if provided at least 15 feet. Beyond 70 feet of a Curb Line: 15 feet from any Property Line…" (225-03; 221-14)
> **Fn 3.2**: "Apartment Building for the Elderly and Apartment Building for the Elderly-Nonprofit… may be erected in a C-G or C-C district provided the Lot Area per Dwelling Unit is not less than 400 square feet or 300 square feet in the case of such Apartment Building for the Elderly-Nonprofit built on a Lot 10,000 square feet or less in the C-C district…"
> **Fn 3.5**: "**Residential use in the C-B district shall conform to the same square foot per family standard as the R-MF district on equivalent sized Lots, or limited to the underlying Master Plan density, whichever is more restrictive.** (209-030)"
> **Fn 4**: "Below Market Rate Housing shall be provided pursuant to Section 7 of these Regulations. **For every BMR Unit provided on-site, including BMR Units provided voluntarily two Premium Dwelling Units exempt from any BMR requirement shall be permitted.** See Section 7 for more information. Residential Buildings erected in the C-G General Commercial District and used only for purposes permitted in R-MF Multiple Family Residence Districts shall have a minimum of 500 square feet of land area per Dwelling Unit. Within Master Plan Category 11 (Downtown), Mixed-Use Buildings within the C-G or C-C District shall have a minimum of 400 square feet of land area per family and shall be subject to Special Permit approval by the Zoning Board pursuant to the Floor Area, Bonus provisions in Section 3.B…"
> **Fn 5**: development fronting U.S. Route 1 exceeding total FAR 0.3 (incl. residential and structured parking) requires Special Permit.
> **Fn 6** (223-11): special standards, by Special Permit, for property in "the RM-1, R-5 and/or R-MF districts to be developed, redeveloped or rehabilitated, in whole or in part, with the use of mortgage assistance or financing, insured, procured or guaranteed through local, state, or federal housing assistance programs": min land area 3 acres; "bonus density may be increased to **15, 25, and 44 Dwelling Units per acre in RM-1, R-5 and R-MF zones respectively**"; parking "not less than 1.25 Parking Spaces per unit"; "Total Building Coverage shall not exceed thirty-five percent (35%)"; height "three (3) Stories and thirty-five (35) feet in the RM-1 district… four (4) Stories and forty-five (45) feet in the R-5 and R-MF districts, provided that the Zoning Board may authorize increased Building Height in the R-MF district not to exceed five (5) Stories and sixty-five (65) feet where sites abut zoning districts that allow five (5) or more Stories in height."
> **Fn 7**: dwelling units set back ≥15 ft from all property lines (ground-floor retail excepted); by Special Permit, building area may equal 100% of the site and App B yard setbacks may be reduced within the C-L, C-N and C-G Districts inside Master Plan Category #11 (Downtown).
> **Fn 9**: elderly-nonprofit apartment special standards by Special Permit: density by maximum floor area with average unit ≥450 sf; FAR 3.0; building area 60%; height 5 stories / 65 ft; rear setback 10 ft.
> **Fn 13**: "On Lots containing at least 30,000 square feet in area, the Zoning Board, by Special Permit, may approve the following Bonus Floor Area Ratios and Bonus Building Heights: **C-C — Bonus FAR 2.5, Bonus Building Height 350 ft** (\*400 feet, in the Mill River Corridor…); **C-G — 2.2, 150 ft; C-L — 1.2, 55 ft / 5 stories** (\*\*lesser of 75 ft or 7 stories maximum bonus height within the Architectural Design Review District)." Plus: for C-C/C-G projects fronting a Commercial Street, ground-floor retail amenity floor area up to 1.0 FAR may be exempt from the maximum FAR calculation (224-24).
> **Fn 17**: "an Apartment Building for the Elderly-Nonprofit… may be erected in the RM-1 District at a density of 2,500 square feet per family, only on Lots 30,000 square feet and over…"
> **Fn 18**: "In the RM-1 District the maximum Building Area percentage may be increased to 27 percent if a one-car enclosed garage is provided for each unit or increased to 32 percent if a two-car enclosed garage is provided for each unit…"
> **Fn 25**: "C-G (North of North Street) shall only be permitted when located in Master Plan Category 9 Urban Mixed Use…" (adaptive-reuse +1 story by Special Permit, 224-26).

## S-14. §7 BMR program — operative figures (source 4, §7 as amended by 224-24)

- §7.C.1 trigger: on-site BMR or fee-in-lieu for all new residential developments with **10+ units** (incl. additions/expansions/conversions reaching 10+, and nonresidential conversions generating 10+). Units deed-restricted **for the life of the building**.
- §7.C.1.c rehab: substantial renovation of existing rental properties with 10+ units and <7% BMR → **7% Rehab Units**; text states affordability to households at "**65% AMI or lower**." Table 7.1 lists Rehab Units at **50% AMI**. (Conflict — memo §11 item 2.)
- §7.C.1.d senior housing: ≥**7%** BMR.
- §7.C.2 sub-10 premium: 3–5 units → +1 premium unit per 1 on-site BMR (or fee); 6–9 units → +2 premium per 2 BMR (or fee).
- **Table 7.1 (§7.C.4.c), rental, developments 10+:** TCD-D, MRD-D **14% at 50% AMI**; C-C, C-G, R-HD, SRD-N, SRD-S, V-C **12% at 50% AMI**; all other districts **10% at 50% AMI**; conversion units **7%**; rehab units **7%**; elderly housing **7%**.
- §7.C.4.a rent cap: rent incl. parking for one car, fees, taxes, basic utilities ≤ **30% of criteria family income**. §7.C.3.a household-size factors: studio 0.9, 1BR 1.5, 2BR 3, 3BR 4.5 persons.
- §7.C.5 ownership: 50% of BMR at ≤65% AMI, 50% at ≤80% AMI; 30%-of-income pricing, 3% down, 30-year conventional; resale restrictions for the life of the building.
- §7.C.3.i equivalencies: 25% AMI unit = 2.00 units at 50% AMI; 65% AMI = 0.55; ownership 80% AMI = 0.40. §7.C.3.j: premium floor area/units only when BMR provided on-site. §7.C.3.l: bonus floor area/units are subject to BMR. Asset cap $100,000; 50% Stamford-resident preference; lottery at initial leasing.
- **Table 7.2 (§7.C.6) fee-in-lieu** (fee = % of Residential Gross Floor Area × $/sf; paid before building permit; to the Stamford Affordable Housing Trust Fund; base fees as of 1/1/2024, escalated each Jan 1 by ENR CCI): TCD-D/MRD-D **14% × $200**; C-C, C-G, R-HD, SRD-S, SRD-N **12% × $200**; MX-D, R-H **10% × $200**; V-C **12% × $150**; all other districts **10% × $150**; conversions **7% × $125**; rehab **7% × $125**; elderly **7% × $125**.
- §7.D: off-site deed restriction (§7.D.1) and off-site construction (§7.D.2) require **Zoning Board Special Permit**; land dedication is not a permitted alternative (removed by 224-24).
- §7.E.1 (source 1, pp. 7-9/7-10): "All developments requiring the provision of BMR Units pursuant to this Section 7 shall be accompanied by a management plan ("Affordability Plan")… For as-of-right Developments, the draft Affordability Plan is subject to review and approval by the Zoning Board staff prior to issuance of a Building Permit. No first Temporary Certificate of Occupancy, any Partial Certificate of Occupancy or the first final Certificate of Occupancy shall be granted without a complete and approved final Affordability Plan." §7.E.2(n): annual compliance reports to the Land Use Bureau by January 31 "for the life of the Building."

## S-15. Parking — §12.D and Table 12.7 as codified (source 1, pp. 12-9 to 12-13)

> §12.D.1.d: "For projects generating a parking requirement of **40 or more Parking Spaces**, where the required parking is provided in a Group Parking Facility, then (1) the parking requirement **may be reduced by up to five percent**; and (2) the Zoning Board, **by Special Permit** approval, after submission and approval of a Parking Management Plan pursuant to Subsection **19.F.** [as printed] of these Regulations, may permit an **additional 5%** percent of all required parking to be provided on an as-needed basis. (224-19)"
> §12.D.1.j: "(1) For Zoning Lots with 25,000 sf in area or less, **there shall be no parking requirement**, provided the distance from the Building entrance on such Lot is within 1,200 feet walking distance of either the entrance of a municipal Parking Facility or the entrance of a private Parking Facility that is open to the public seven days a week, 24 hours a day. (2) For Zoning Lots with more than 25,000 sf in area, the Zoning Board may by Special Permit reduce the parking requirement by **up to 50%**, subject to the payment of a Mobility Fee pursuant to Section 12.H…" (Master Plan Categories 11 and 16; 224-19)
> §12.D.2: "The off-street parking requirements in Table 12.7. shall apply for residential uses for different parking category areas as delineated on Map 12.8. For mixed income Developments the parking requirement shall be applied pro-rata, based on the number and type of units in the respective income band."

**Table 12.7 — Multi-Family Development (4 units or larger), with Group Parking Facilities** (spaces per unit; Market / BMR / Deeply Affordable):

| Unit | Cat 1 | Cat 2 | Cat 3 |
|---|---|---|---|
| Studio | 0.85 / 0.65 / 0.33 | 1 / 1 / 0.33 | 1 / 1 / 0.5 |
| 1 BR | 1 / 0.75 / 0.33 | 1 / 1 / 0.33 | 1.25 / 1.25 / 0.5 |
| 2 BR | 1 / 1 / 0.33 | 1.5 / 1 / 0.33 | 1.5 / 1.5 / 0.75 |
| 3+ BR | 1.25 / 1.25 / 0.33 | 1.5 / 1.25 / 0.33 | 1.5 / 1.5 / 1 |

> Table 12.7 fn \*: "For multi-family developments with four (4) or more Units, where reserved designated parking is separately provided for each unit (i.e., not Group Parking Facilities), such as in townhouses or apartment buildings with reserved spaces, then (i) the parking requirement shall be **2 spaces per Unit**; and (ii) **one (1) additional guest parking spot is required for every four (4) Units**."
> Table 12.7 fn \*\*: "Where more than 50% of the Units are provided as BMR Units, and Group Parking Facilities are provided, the parking requirements of Parking Category 1 shall apply."

§12.H (from sources 6/7 and the §12 text): Zoning Board may approve **by Special Permit** parking reductions in Parking Category 1 against a contribution to a City Mobility Improvements fund; multifamily reduction cap **25%** of the §12.D.2 requirement; §12.H.3 fee base **$7,500/space** (July 1985) escalated by ENR CCI. City CCI page (source 6): Dec 2025 CCI **14,118.46**, multiplier **2.34** → **$17,594 per space** (7,500 × 2.34 ≈ 17,550; the City's published figure is $17,594 — recorded as published). App 226-27 narrative (source 7) describes the current fee as "about $25,000 per parking space" (conflict — memo §11 item 3).

## S-16. Appendix C — amendment list mechanics (source 1, pp. C-1 to C-6)

> "The following table reports the application number and effective date for all amendments of the Zoning Regulations enacted since 1952. Application numbers are referenced within the text of the Regulations to indicate the paragraph or section affected. The complete text of all amendments are on file and available for inspection at the Zoning Board Office, 7th Floor, Government Center Building, 888 Washington Boulevard, Stamford, CT."

Latest entries in the August 15, 2025 book: 224-19 eff. 10/15/24; 224-24 eff. 12/03/24; 225-03 eff. 4/15/25; 225-04 eff. 4/21/25; 225-06 eff. 4/21/25; 225-07 eff. 4/21/25; 225-09 eff. 6/24/25; **225-16 eff. 7/15/25 (last entry)**. Also: 220-13 (§7) eff. 7/28/20; 221-11 eff. 5/25/21; 222-30 (TCD-D) eff. 11/15/22; 224-07 (renumbering) eff. 7/8/24; 224-11 (HT-D) eff. 10/16/24. App C carries **no subject descriptions** — subjects in this pack come from the amendment headers printed inside the amended sections themselves.

## S-17. GIS captures (sources 8 and 9)

**Viewer splash text** (app config, source 8):
> "Adopted by the Zoning Board on November 30, 1951 with subsequent amendments through **May 12, 2026**. **This map was prepared for general reference only, and is not an official zoning map.** Questions regarding this map should be directed to the Zoning Enforcement Officer." — and: "This Future Land Use Plan Map was adopted by the Stamford Planning Board on **September 30, 2025** as an integral part of the Stamford 2035 Comprehensive Plan."

**AGOL_Zoning service** (source 9): ArcGIS 10.91; serviceDescription "City of Stamford Zoning"; description "City of Stamford Zoning Test"; documentInfo Title "MyProject43_WebservicewBK.aprx", Comments/Subject "City of Stamford Zoning Test"; capabilities "Map,Query,Data"; maxRecordCount 1000; layers: 0 Architectural Review Design District · 1 Aquifer Protection Area · 2 Coastal Area Management · **3 Zoning** · 4 MasterplanOpenSpaceConservationOverlay · 5 MasterPlan · 6 AddressPoint · **7 Parcel** · 8 CT_SHPO · 9–13 Address annotation group · 14 Mill River Corridor · 15 University and Research Overlay District.

**Zoning layer (…/MapServer/3):** renderer field `ZoningDistrict`; **feature count 375** (query `where=1=1&returnCountOnly=true`, run in this fetch). No editingInfo/lastEditDate in the layer metadata.

**Zoning layer value census** (group-by query on `ZoningDistrict`, run in this fetch; sums to 375):

| Value | n | Value | n | Value | n |
|---|---|---|---|---|---|
| C-B | 12 | M-D | 2 | R-6 | 14 |
| CC (= C-C) | 1 | M-G | 13 | R-7 1/2 | 25 |
| C-D | 5 | M-L | 10 | RA-1 | 7 |
| C-G1 | 1 | MR-D (= MRD-D) | 5 | RA-1/R-D | 2 |
| C-G2 | 6 | MX-D | 8 | RA-2 | 6 |
| C-I | 3 | NX-D | 2 | RA-2/R-D | 1 |
| C-L | 15 | P | 39 | RA-3 | 3 |
| C-N | 31 | P-D | 2 | R-H | 11 |
| CW-D (= C-WD) | 5 | R-10 | 17 | R-HD | 5 |
| DW-D | 2 | R-10/R-D | 3 | RM-1 | 25 |
| HCDD (= HCD-D) | 1 | R-20 | 18 | R-MF | 25 |
| HT-D | 1 | R-20/R-D | 3 | SRD-N | 1 |
| IP-D | 1 | R-5 | 37 | SRD-S | 1 |
| | | | | TCDD (= TCD-D) | 1 |
| | | | | V-C1 | 2 |
| | | | | V-C2 | 3 |

Absent values: **B-D (0), CSC-D (0)**; ARD-D and UROD are carried in layers 0 and 15, not in the Zoning layer.

**Parcel layer (…/MapServer/7):** **feature count 25,701** (same count query). Fields: OBJECTID, UNQ_CARD (string, 12), SHAPE, ZipCode, FireMarshal, DistrictId (undocumented), ParcelLong, ParcelLat. Display field CARDNUM. **No zoning attribute** — per-parcel district requires a spatial join to layer 3. Layer description is empty; no vintage stamp in metadata. The viewer's land-use layer references a "Parcel_202311" (November 2023) parcel vintage.

**Assessor:** Stamford Vision CAMA, keyed by UNQ_CARD/PID (per the parcel layer's own key field; per-parcel owner/assessment lookup described in the connecticutresidentsdirectory.us Stamford guide — secondary).

## S-18. Moratoria captures (source 10 + news search)

Corporation Counsel opinion, May 18, 2017 (source 10), re: proposed Board of Representatives resolution LU29086 (moratorium on building permits for "multi-family/mixed use residences" until rescinded):
> "Answer: The Board of Representatives cannot intrude into the powers of the Zoning Board since it would be in derogation of the Charter and statutory provisions governing the Zoning Board… Only the Zoning Board has the power to enact a moratorium on zoning permits… The Zoning Board has the power to impose a moratorium that is limited in scope and time… under Sec. 8-2, CGS."

2022 episode (IUOE Local 478 CT Construction Digest, Apr 22, 2022, summarizing Stamford Advocate reporting): two Representatives floated suspending all Building and Land Technology projects during an engineering investigation; the City Law Department advised no legal mechanism existed; the effort did not survive the Board meeting. No moratorium adopted.

March 2026 moratorium items in news digests concern **Darien** (proposed one-year moratorium on multifamily projects of 25+ units; hearing Mar 24, 2026) — a different municipality, excluded from this pack.
