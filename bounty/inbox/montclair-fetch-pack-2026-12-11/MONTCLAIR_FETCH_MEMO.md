# Montclair, NJ — Zoning Fetch Memo (Township of Montclair, Essex County)

**Status: awaiting Muse verification** — this pack is a fetch record built from the township's own adopted code and township sources. It is not stamped VERIFIED.

- Fetch date: Dec 11, 2026 (reads crawled Dec 12, 2026 00:34–00:36 UTC).
- Source of law: Township of Montclair Code, **Chapter 347, Zoning (§§347-1 – 347-169)**, as published on eCode360 (library MO0769) and mirrored section-by-section on the township's code; adopted ordinance PDFs read on montclairnjusa.org (Township Clerk public notices). See Conflict C-1 on the chapter number.
- NJ method applied: a use counts as as-of-right only if it is a **permitted principal use** — not conditional, not a variance use. Ordinary site plan review of a permitted use (Ch. 281 Site Plan Review) is administrative and does not downgrade a district; it is recorded, not treated as a permission gate. Redevelopment-plan areas are parcel/plan-specific and are ledgered separately, never as firm general districts.

## Headline counts

- **13 base districts, all read. UNREAD base districts: 0.**
- **FIRM 6+ as-of-right: 7** — R-3, OR-3, R-4, OR-4, C-1, C-3, N-C.
- **NARROW / geography-gated: 1** — C-2 (new residential only where the site is adjoined by a residential use on at least one side, §347-84E; C-2 mixed-use has no density stated anywhere in the code — see O-3).
- **EXCLUDED: 5** — R-O, R-Oa, R-1, R-2, P.
- **Overlays read (2):** Historic Districts (Art. XXIV) and Individual Historic Landmark Overlay (Art. XXV) — both expressly leave underlying district regulations in full force; neither changes use permission or density.
- Density is expressed in **units per acre** throughout Chapter 347; there is **no residential FAR** in any district read.

## Firm 6+ districts (density / min lot / height / coverage)

| District | Permission | Density | Min lot | Height / stories | Coverage |
|---|---|---|---|---|---|
| R-3 Garden Group (§§347-53–58) | Multifamily dwellings, principal use, §347-53C | ≤18 units/acre | 12,000 SF / 75 ft frontage (§347-56B) | 40 ft / 2½ st (§347-57B) | Building ≤20%; impervious ≤65% |
| OR-3 Garden Apartment & Office (§§347-59–65) | "Uses permitted in the R-3 Zone," §347-59A (+ offices, senior housing) | 18/acre via R-3 | Same as R-3 (§347-62) | R-3 residential bulk; offices 35 ft / 2 st (§347-64) | Impervious ≤70% (§347-63) |
| R-4 Three-Story Apartment (§§347-66–71) | Same as R-3, §347-66A (+ senior housing) | **28 units/acre** (§347-70F) | 3-story MF: 15,000 SF / 150 ft (§347-69C); smaller MF per R-3 | 42 ft / 3 st (§347-70) | Building 30%; impervious 65% |
| OR-4 Three-Story Apt & Office (§§347-72–78) | Uses permitted in R-4, §347-72A (+ offices, senior housing) | 28/acre via R-4 | Same as OR-3; 3-story offices 15,000 SF / 150 ft (§347-75) | 42 ft / 3 st (§347-77) | Building 40%; impervious ≤70% |
| C-1 Central Business (§§347-79–83) | Apartments, principal use, §347-80B(1); mixed-use buildings §347-80A(7) | **55 units/acre** (residential-only); mixed-use prorated by residential floor-area share (§347-83B(5)) | MF-only 20,000 SF / 100 ft; mixed-use 10,000 SF / 60 ft (§347-83A) | 67 ft / 6 st; 10-ft stepback above 3rd floor | Front setback 0; all required parking on site (§347-79D) |
| C-3 Central Business (§§347-100–100.5) | Apartments on all but first floor, §347-100.1C(1); mixed-use §347-100.1A(13) | **40 units/acre** (§347-100.5) | Residential 20,000 SF / 100 ft; mixed-use 10,000 SF / 60 ft | 37 ft / 3 st | Front setback 0 |
| N-C Neighborhood Commercial (§§347-90–96) | Mixed-use buildings, permitted use, §347-90A | **28 units/acre** (§347-90A) | Commercial/mixed-use 6,000 SF / 60 ft (§347-93) | 36 ft / 3 st residential & mixed-use (§347-95A) | Impervious ≤80% (§347-94) |

Full per-district records, including the excluded districts and the reasoning for every classification, are in `district-ledger.md`. Verbatim operative text is in `source-captures.md`.

Notes on the firm set:
- **R-3:** townhouses are also a permitted use (§347-53D) at 10/acre (12/acre where an existing building is preserved/converted), min lot 20,000 SF / 100 ft (§347-56D). Conversions of existing buildings to multifamily are **conditional** (§347-54B, ≤24/acre) and are not counted firm. New MF buildings are capped at 24 families per building and 160 ft length (§347-57B).
- **C-1 has two sub-areas** (center and community, §347-79A). In the community area apartments are permitted on all floors; in the center area on all but the first floor (§347-80B(1)). Mixed-use buildings (Ord. O-22-17, Jul 26, 2022) require nonresidential space at least 30 ft deep along all street-facing first-floor facades.
- **N-C classification reasoning (Conflict C-4):** §347-90's heading lumps "principal and conditional uses" into one list. Mixed-use buildings carry no conditional tag in their own subsection, unlike churches (§347-90G, which expressly incorporates the conditional-use standards of §347-48B) and charitable institutions (§347-90H, via §347-48C). Classified FIRM on that textual basis; the reasoning is printed in the ledger, not hidden.
- **Senior citizen housing** is a permitted principal use in R-3, OR-3, R-4, OR-4, C-1 and C-2, "subject to the requirements for multifamily housing" — an institutional form, ledgered with the districts but not counted as general multifamily. **Assisted-living facilities** sit inside sections headed "Permitted conditional uses" in R-3 (§347-54J), OR-3 (§347-60D), R-4 (§347-67B), OR-4 (§347-73C) and C-2 (§347-84J), all at 32 units/acre, and in C-1 at §347-80D(5) at 55/acre — see Conflict C-6. Neither form is counted as firm general multifamily.

## Inclusionary zoning — Article XXVI, §§347-151 – 347-169 (read in full)

- **Scope (§347-153, as amended Dec 16, 2025 by Ord. O-25-55):** applies to **all residential development, including mixed-use**. Does not apply to expansions, renovations or replacements with no net increase in units, nor to developments of **4 or fewer units**. On demolition/rebuild it applies only if net new units are 5+. **It may be superseded in redevelopment/rehabilitation areas by an adopted redevelopment plan** (N.J.S.A. 40A:12A-1 et seq.) — so the figures below do not price redevelopment-area parcels.
- **Set-aside (§347-156A, as amended Mar 12, 2026 by Ord. O-26-06):** any development with **5+ units must include at least 20% (1 in 5)** affordable units. A development approved through a **use variance (N.J.S.A. 40:55D-70d) with 4+ units must include at least 25% (1 in 4)**.
- **Supportive housing (§347-156C, added Dec 16, 2025 by O-25-55):** at least **15% of new affordable units must be permanent supportive housing** (rounding: ≥0.5% up, <0.5% down).
- **Fractions (§347-156D):** a fractional obligation is met by an additional affordable unit on-site, OR an off-site unit in a location approved by the Montclair Housing Commission (§347-160), OR a **cash-in-lieu contribution under §347-161**. The code's own example: 8 units, no variance → 1 affordable unit on-site + a 0.6 fractional obligation.
- **Cash-in-lieu (§347-161, as amended Jun 1, 2021 by O-21-09 and Dec 16, 2025 by O-25-55):** calculated as the subsidy necessary to make one housing unit affordable in Montclair's region. **The Township Council has determined the required subsidy is $250,000 (as of 2025)**, updated annually by the RS Means Construction Cost Index, calculated by the Municipal Housing Liaison and posted on the Township website. Cash-in-lieu is available by the article's terms for the **fractional** obligation (and off-site compliance as permitted) — it is **not** a general buy-out of the whole 20%.
- **Controls (§347-157.1, added Dec 16, 2025 by O-25-55):** affordability controls of **not less than 40 years for newly created rental units, 30 years for for-sale units, 30 years for extended-term units** (extension minimum 20 years if original + extended total ≥60 years). A deed restriction recorded with the Essex County Registrar is a certificate-of-occupancy precondition (§347-154B). Income split, bedroom distribution and affirmative marketing run through Ch. 65 (Affordable Housing) and UHAC (N.J.A.C. 5:80-26.7 / 5:80-26.13) — Ch. 65 itself is open item O-6.
- **Phasing (§347-158):** at 25%+1 market units complete → 10% of affordable units complete; 50% → 50%; 75% → 75%; 90% → 100%.
- **Fee credit (§347-168):** a developer who complies on/off-site and pays any required cash-in-lieu is **exempt from the developer fees in §§202-41 and 202-42**.
- **Stale-source trap (Conflict C-5):** the township's 2008 Housing Element describes the original 2006 ordinance as 7+ units → 1-in-7 affordable with cash-in-lieu at ≤6 units. That is superseded. The codified §§347-153/156 as amended 2025–2026 control. Per the O-25-55 preamble, the Dec 16, 2025 rewrite eliminated the former 8 units/acre minimum density threshold, added the 25% use-variance set-aside, the 15% supportive-housing reserve, the 40/30-year controls, fractional cash-in-lieu, and the automatic annual RS Means adjustment.
- **Durability note:** Montclair is a Qualified Urban Aid Municipality with a DCA Fourth Round **prospective need of 0** (present need 132; court order Mar 24, 2025, Docket ESX-L-000297-25). The township nonetheless **raised** its inclusionary mandate in Dec 2025. The 20% set-aside is a local policy choice, not a fair-share compulsion — record that; it bears on how durable the mandate is.

## Parking — Article XVII, §347-101 (read in full)

- The schedule states for multifamily: **"Multifamily dwelling, other than townhouses — New Jersey Residential Site Improvement Standards (R.S.I.S.) apply; provided, however, that, with the exception of multifamily dwellings created through conversions, not less than 1/3 of all such parking must be within a garage building and/or within the principal building or buildings."** Townhouses: "R.S.I.S. apply." One-family and two-family houses: RSIS apply (one-family capped at not more than 4 spaces).
- **So the ordinance itself incorporates RSIS (N.J.A.C. 5:21) by reference for multifamily — the local schedule states no numeric MF ratios.** RSIS Table 4.3 ratios are the operative numbers via the state standard, carried in this pack as RSIS-via-§347-101, not as a local table. Requirement only is reported here, per the pack standard.
- Other residential rows in §347-101: senior citizen housing **½ space per dwelling unit**; assisted-living facility 1 space per 3 beds + 1 per staff person on the maximum shift; hotel/motel/rooming house 1 per guest room (reducible by the Planning Board where occupancy is restricted to elderly/persons without automobiles); nursing home 1 per 3 beds + 1 per 3 employees on max shift.
- §347-102: minimum space 9 ft × 19 ft for 1–2 family; other dimensions per Ch. 281 §281-9. §347-102.1 (added Sep 21, 2021 by O-21-23): mechanical stackers are discouraged, **shall not count toward required spaces**, and are permitted only with site plan approval. §347-103 loading; §347-104 parking/driveway setbacks (4 ft from property lines). C-1: all required parking must be on site (§347-79D).
- **Fee-in-lieu of parking: none found** anywhere in Article XVII or the district articles read — stated as searched-and-not-found in the text read; a full-text sweep of Chapter 347 is the closing route (see O-9 sweep).

## Amendment currency

- Code current through at least **Ord. O-26-12 (adopted May 5, 2026)** — the latest amendment stamp appearing in the articles read.
- Multifamily-relevant chain: O-22-16 + O-22-17 (Jul 26, 2022 — mixed-use buildings added to C-1/C-2/C-3/N-C; C-1 stepback); O-22-23 (Feb 7, 2023 — R-3/R-4 bulk); O-22-27 as adopted Feb 21, 2023 (accessory dwelling units as an accessory use for 1- and 2-family dwellings in R-O, R-O(a), R-1, R-2 — an ADU is one extra unit, never a 6+ route); O-24-35 (Dec 17, 2024 — small cell wireless, §347-17.3); O-25-10 (Apr 22, 2025 — Art. I); O-25-29 (Aug 12, 2025 — Art. I); **O-25-55 (Dec 16, 2025 — Article XXVI rewrite, above)**; **O-26-06 (Mar 12, 2026 — IZO §§347-152/155/156)**; O-26-08 (Apr 21, 2026 — Ch. 347 amendments; only its Art. I stamp was read — O-9); **O-26-12 (May 5, 2026 — below)**.
- **O-26-12 verified from the adopted ordinance text** (Township Clerk public-notices PDF, read Dec 11, 2026): title = "rescinding Ordinance 07-43 and the Elm/New & Mission Area Redevelopment Plan and amending the Zoning Map in Section 347." It rescinds the 2007 Elm/New & Mission Redevelopment Plan (which had superseded zoning for Block 3102, Lots 1–4 and 12–26; Block 3110, Lot 10; Block 3111, Lots 1–2) and rezones the area: **properties along Bloomfield Avenue → C-3 Central Business Zone; properties fronting on side streets → R-2 Two-Family**. It also added a split-zone lot definition (§347-2) and §347-100.5F (split-zone lot rules in C-3). See Conflict C-2.
- The 2017–2018 draft Chapter 347 rewrite (which would have renamed districts to RM-2/RM-3/CBD/CI-3/NC-3/ORM etc.; township draft dated Nov 28, 2017) was **never adopted**. District names in force remain R-3/R-4/OR-3/OR-4/C-1/C-2/C-3/N-C. Do not use the draft's names or its §347-5.x numbering.

## Zoning map instrument / per-parcel source

- §347-18 (Art. III) keys minimum lot frontage widths for R-O, R-O(a), R-1 and R-2 to **"the Montclair Township Zoning Map dated August 1, 2017"** (confirmed in the O-23-08 ordinance text quoting §347-18D). The codified map-adoption section (Art. I/II) was not separately captured verbatim — open item O-2; no section number is invented here.
- Digital sources: the township's **Online Zoning Map** (referenced on the township Redevelopment Plans page; redevelopment/rehabilitation areas are indicated on it) and the township's public **ArcGIS Map Viewer** (layers include Parcels; searchable by address); the **SDL (Spatial Data Logic) portal** — the township's property system showing tax lot/owner, permits, complaints, violations and certificates (free account required); **NJGIN statewide Parcels & MOD-IV Composite** (PAMS_PIN) as fallback.
- Defects named: (1) the Online Zoning Map is a depiction — its currency against the O-26-12 (May 2026) C-3/R-2 remapping of the Elm/New & Mission area must be verified, and the township's own redevelopment webpage was stale on exactly this point (Conflict C-2); (2) MOD-IV carries **no zoning field** — a spatial join against the zoning layer is required; (3) no township-published ArcGIS REST **zoning** service endpoint was captured in this fetch (O-8). No person-check route is proposed for any of these.

## Moratoria / downzoning

- **No adopted moratorium on multifamily or 6+ development found** in Chapter 347 or in the 2025–2026 ordinance/council sources searched — stated as searched-and-not-found; a full adopted-ordinance index sweep 2025–2026 is the closing route (O-9).
- Not moratoria, recorded so they are not overstated: a Planning Board zoning-subcommittee proposal discussed Dec 7, 2026 (no vote) to curb oversized 1–2 family additions (rear-yard envelope, 25-ft height cap in nonconforming side yards, dormer limits) — draft only, targets 1–2 family bulk, not multifamily; a draft tree ordinance (Dec 2026, no vote); the **2026 Master Plan Reexamination Report adopted by the Planning Board Nov 16, 2026** (first since 2016) — a planning document, not a downzoning; it flags the R-O/R-Oa zones for possible future affordable/supportive-housing consideration.

## Redevelopment plans — separate ledger, never firm

Per §347-153B, an adopted redevelopment plan supersedes Article XXVI within its area, and each plan carries its own standards — none of the following is a general as-of-right district.

- In effect per the township Redevelopment Plans page (read Dec 11, 2026): Amended Hahnes; Hospital; Bay Street Station; Pine Street; Montclair Center Gateway – Phase 1; Eastern Gateway; Seymour Street; HUMC/Mountainside Hospital; Bellevue Theatre; Deteriorated Housing Project. The same page still lists **Mission Street / Elm Street** as in effect — **stale; that plan was rescinded by O-26-12 (May 5, 2026)** (Conflict C-2).
- **Lackawanna Plaza Redevelopment Plan** — adopted by Council May 23, 2024 per R-24-135; ~8 acres; the plan anticipates 300 dwelling units including 60 affordable (20%) + 30 workforce (10%), 90,000 SF retail including a supermarket, and 100,000 SF office (per the township's Feb 17, 2026 redevelopment/financial-agreements presentation and the draft 2026 Reexamination Report).
- Draft: Municipal Complex Redevelopment Plan (Ord. O-26-39) — reported tabled indefinitely by Council Nov 10, 2026 (secondary reporting; the plan concerned a PSE&G substation at 205 Claremont Ave — not a housing plan).
- Designated areas with **no plan yet adopted**: Glenridge Avenue Redevelopment Area; Montclair Center Gateway – Phase 2 Redevelopment Area.

## Funding

- **No township-specific developer funding program identified in this fetch.** The Affordable Housing Trust Fund appears as the recipient of §347-161 cash-in-lieu contributions and of development fees (Ch. 65 / §§202-41–42) — a charge/recipient, not a developer program. Five-year tax exemptions and long-term tax abatements/PILOTs named by the township attach to redevelopment plans and are ledgered with those plans, not as a townwide funding item.

## Conflicts (recorded, not resolved silently)

- **C-1 — Chapter number.** The task brief specifies "Chapter 348." Montclair NJ's zoning ordinance is **Chapter 347, Zoning (§§347-1 – 347-169)** in the township's own codified code (eCode360 MO0769); township ordinances consistently amend "Chapter 347." No Chapter 348 zoning text was found. This pack is built on Ch. 347. (Montclair, California has a Title 11 zoning code with similar district names — a persistent search-pollution trap; every CA result was disregarded.)
- **C-2 — The phantom "C-D" district.** A secondary real-estate blog (updated Nov 25, 2026) claims O-26-12 created a new "Montclair Center Downtown (C-D)" district. The adopted ordinance text does not do that: it rescinds the Elm/New & Mission plan and rezones to the existing **C-3** and **R-2** districts. No C-D district is created in the ledger. Related defect: the township's Redevelopment Plans webpage still lists the rescinded Mission Street / Elm Street plan as in effect.
- **C-3 — C-2 residential height.** §347-88A states permitted residential uses in C-2 follow R-4 standards (42 ft / 3 stories), while §347-88C/D state a general C-2 maximum of 35 ft / 3 stories. Unresolved on the face of the text; closing route at O-4.
- **C-4 — N-C use list.** §347-90's heading lumps principal and conditional uses in one list; the FIRM classification of mixed-use buildings rests on the textual reasoning printed in the ledger (no conditional tag in §347-90A, unlike §347-90G/H).
- **C-5 — Stale IZO description.** The 2008 Housing Element's 1-in-7-at-7+ description vs. codified §§347-153/156 (20% at 5+, 25% on use-variance approvals). Codified text controls; the stale source is flagged, not followed.
- **C-6 — Assisted living.** Assisted-living facilities sit inside sections headed "Permitted conditional uses" in R-3/OR-3/R-4/OR-4/C-2 while their own text calls them "permitted as a principal use, subject to conditions" (C-1 §347-80D(5) likewise). Recorded; they are not counted as general multifamily under either reading.

## Open items (each with a digital closing route)

- **O-1 — §347-18 full text.** Capture the complete lot-formation section verbatim, including the Aug 1, 2017 map width schedule. Route: eCode360 MO0769, Ch. 347 Art. III, browser read.
- **O-2 — Map adoption section.** Capture the codified zoning-map adoption section (Art. I/II) verbatim — exact section number and map-date language as codified, reconciled against the Aug 1, 2017 date carried in §347-18. Route: eCode360 MO0769, Ch. 347 Arts. I–II, browser read.
- **O-3 — C-2 mixed-use density.** Confirm whether any density standard exists for §347-84M mixed-use buildings beyond the R-4 lot rule (§347-87B). If none, C-2 mixed-use stays unpriceable on density. Route: full-text read of §§347-84–89 plus a Chapter 347 full-text search for "mixed-use" density terms.
- **O-4 — C-2 height conflict (C-3).** Check for any later amendment or published Planning Board interpretation resolving §347-88A vs. §347-88C/D. Route: township ordinance-adoption index + Planning Board minutes, both online.
- **O-5 — O-26-12 depiction check.** Confirm the Online Zoning Map now depicts Block 3102/3110/3111 parcels as C-3 (Bloomfield Ave frontage) / R-2 (side streets) per Exhibit A of the adopted ordinance. Route: township Online Zoning Map / ArcGIS Map Viewer, parcel-by-parcel read against the ordinance's block/lot list.
- **O-6 — Chapter 65 full read.** Income split (very-low/low/moderate percentages), bedroom distribution, and any Montclair-specific deviations from UHAC for Article XXVI units. Route: eCode360 MO0769, Ch. 65, browser read.
- **O-7 — Current §347-161 figure.** The code fixes $250,000 "as of 2025" plus an annual RS Means adjustment; the priceable figure is the current-year amount posted by the Municipal Housing Liaison. Route: township website posting (Planning & Community Development / Municipal Housing Liaison page).
- **O-8 — Per-parcel build.** Capture the township ArcGIS REST zoning service endpoint and the Online Zoning Map's currency date; produce per-district parcel counts by spatial join against NJGIN parcels. Route: township ArcGIS Map Viewer service directory + NJGIN Parcels & MOD-IV Composite download.
- **O-9 — Ordinance index sweep.** Full adopted-ordinance index sweep 2025–2026 to harden the "no moratorium / no downzoning" statement, including the full text of O-26-08 (Apr 21, 2026). Route: Township Clerk ordinance-adoption public notices page, montclairnjusa.org.
- **O-10 — Art. II conditional-use standards.** Read §347-12 (schools), §347-17.2 (cannabis) and §347-17.3 (small cell) for completeness. They do not affect the firm multifamily classifications. Route: eCode360 MO0769, Ch. 347 Art. II, browser read.

## Sources read for this pack

- eCode360, Township of Montclair library MO0769, Chapter 347 — articles read directly: Art. I (ecode360.com/37962601), Art. IX OR-3 (ecode360.com/7190132), Art. XII C-1 (ecode360.com/7190256), Art. XVI C-3 (ecode360.com/31398565), Art. XXVI Inclusionary Zoning (ecode360.com/7190899); remaining articles read through the codified text as published (district articles IV–VIII, X, XI, XIII–XV, XVII, XXIV, XXV).
- Adopted Ordinance O-26-12 (May 5, 2026), Township Clerk public-notices PDF, montclairnjusa.org.
- Township Redevelopment Plans webpage; Township Ordinance Adoption public notices; Fourth Round Housing Element & Fair Share Plan (adopted May 19, 2025; amended Jul 21, 2025 and Apr 13, 2026); DCA NJHOMES Atlas municipality page for Montclair Township (present need 132 / prospective need 0); court order Mar 24, 2025, Docket ESX-L-000297-25.
- NJGIN / NJOGIS Parcels & MOD-IV Composite metadata (maps.nj.gov ArcGIS REST; ArcGIS Online item metadata).
