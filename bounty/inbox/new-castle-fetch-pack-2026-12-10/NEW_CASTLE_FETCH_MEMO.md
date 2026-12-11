# TOWN OF NEW CASTLE — ZONING FETCH PACK MEMO

**Status: awaiting Muse verification** (never self-stamped VERIFIED)
**Fetched:** December 11, 2026
**Municipality:** Town of New Castle, Westchester County, NY — unincorporated areas only (Chappaqua and Millwood hamlets; the town has NO incorporated villages, so the whole town is in scope)
**Code:** Town Code Chapter 60, Zoning — eCode360 library **NE0395**

---

## 1. Scope and method

This pack works from the town's own adopted zoning code (Ch. 60, eCode360 NE0395), district by district, to the platform standard: every district is READ-AND-CITED, READ-AND-EXCLUDED (with section), or UNREAD (with the exact closing route named). The core question is which districts permit multifamily housing of 6+ units AS-OF-RIGHT (permitted principal use; Planning Board site plan review of a permitted use under §60-440 still counts as as-of-right).

Honest limitation of this fetch, stated up front: the eCode360 library root renders as a JavaScript shell to a text fetch, and the verbatim text of the core operative sections (§60-300 district list, §60-410H multifamily standards, §60-220 AFFH regulations, the MFR-district rows of §60-420F) could not be captured by text fetch despite repeated targeted searches. Two Ch. 60 sections WERE read verbatim (§60-370 WPOD definitions and §60-410L solar definitions, reached through eCode360 node pages). Every uncaptured section is carried below as an UNREAD open item whose closing route is a live-browser eCode360 NE0395 section-read pass. Secondary sources (a 1983 Appellate Division summary of the 1979 law, a ~2010 law-firm zoning abstract, applicant documents, a County Planning Board referral) are used ONLY as labeled corroboration, never as code text, and their conflicts with each other are recorded, not resolved.

## 2. Code identity and currency

- Chapter 60 (Zoning) spans **§60-100 – §60-730** (confirmed on the onthebooks.org mirror of the town code, which names ecode360.com/NE0395 as the official source). There is **no Article VIII / form-based district in the adopted code**: the Chappaqua Hamlet Form-Based Code (draft §§60-800–60-930, Draft #3.1 dated 2/3/2020; FEIS accepted October 2021 per NYSDEC ENB notice) was **never adopted**. No FBC draft text is law and none is used in this pack.
- Code architecture (from the town's own Diagnostic Analysis, Joel Russell Esq., Sept 4, 2019, town DocumentCenter View/1886, read in full): Art. I Purposes (§60-100s); Art. II Definitions (§60-200s — **§60-220 contains the AFFH unit regulations**, anomalously placed in the Definitions article); Art. III Establishment of Districts (§60-300s — §60-300 lists districts in three categories: Residence / Business / Industrial; B-RP is item B(7); §60-340 order of restrictiveness; §60-350 Millwood Center Area Design Plan Overlay; §60-360 Office Park Retail Overlay; §60-370 WPOD); Art. IV Regulations (§60-410 District Regulations — A Residence, B Business/Industrial, C Supplementary (Attachment 6 table), H Multifamily districts; §60-420 General Regulations — F Off-street parking and loading, G Parkland or parkland fees with multifamily site plan approval; §60-430 Permitted Special Uses — incl. (15) workforce housing and (19) NG-Zero; §60-440 Site development plan approval procedure, Planning Board); Art. V Administration (§§60-500–60-560); Art. VI Amendments (§60-600); Art. VII Miscellaneous (§60-700s).
- **Currency signal observed:** the codified §60-370 text read on Dec 11, 2026 contains the battery-energy-storage (BESS) tier definitions, i.e. the codified text is current at least through the town's 2025 BESS amendments. The onthebooks mirror states "Current through 2025-07-08" — that is the mirror's stamp, not the codifier's own supplement stamp; the codifier's own stamp for NE0395 is an open item (live-browser read of the library's currency page).
- Adopted-but-uncodified: not fully enumerable from this fetch. Known adopted laws touching Ch. 60 in 2022–2026 are listed in §8 below; a DOS local-law cross-check was not runnable from the fetch environment (interactive form) and is an open item.

## 3. The 6+ multifamily verdict

**FIRM as-of-right districts: 4** — multifamily is a permitted principal use (Planning Board site plan approval under §60-440 applies; that is review of a permitted use, not a discretionary use approval):

| District | Where | Basis |
|---|---|---|
| **MFR-C** — Multi-Family Residence District, Chappaqua Hamlet | §60-410H (special multifamily districts) | District's existence and MF purpose confirmed by the code's own fee-schedule references ("MFDRD and all proposals in MFPD, MFR-M & MFR-C"), the town Diagnostic, the county zoning depiction, and the zoning abstract |
| **MFR-M** — Multi-Family Residence District, Millwood Hamlet | §60-410H | Same basis as MFR-C |
| **B-R** — Retail Business | Apartments at **§60-410H(6)** | L.L. #2 of 2022 extended the AFFH provisions to B-R/B-RP multifamily (County Planning Board referral NWC 22-001, Feb 7, 2022) — which presupposes MF is permitted there; §60-410H(6)(k) carries the apartment development standards incl. AFFH |
| **B-RP** — Retail Business and Parking | Apartments at **§60-410H(6)** | Same basis as B-R; a 50-unit apartment application at 50 North Greeley Ave was processed under §60-410H(6)(k) in 2023–2025 (town DocumentCenter View/5131) |

**PROVISIONAL: 2** — **B-PO** and **B-D**: the ~2010 zoning abstract lists multifamily as permitted in both (in B-PO subject to the same requirements as MFR-C), but no code text was captured. Neither is counted firm; both close on the §60-410B live-browser read.

**FLOATING (not as-of-right anywhere until designated): 1** — **MFPD** (Multi-Family Planned Development District), §60-410H: a floating zone for tracts ≥5 acres within ½ mile of a business district; designation requires a Town Board rezoning. The standing designation is Chappaqua Crossing (former Reader's Digest campus, rezoned from B-RO-20 in April 2011 Town Board findings; a 30.6-acre MFPD district within the 113.7-acre campus). MFPD parcels already designated are as-of-right under the district; undesignated land is not.

**EXCLUDED routes (discretionary, not as-of-right):**
- **MFDRD** (Multifamily Designed Residential Development), §60-410H — by **special permit** in the R-1/2A / R-1A / R-2A one-family districts on tracts ≥100× the applicable one-family lot size.
- **NG-Zero** — §60-430(19), adopted by L.L. #6 of 2023: mixed-use buildings in B-RP by **Town Board special permit** (standards captured from the adopted-law draft text, DocumentCenter View/3932 — see source-captures.md; the adopted height figure is unconfirmed, drafts show 50 ft struck to 60 ft).
- **Workforce housing** — §60-430(15), a permitted **special use** (Chappaqua-hamlet-only per the Diagnostic).
- **Accessory apartments** in one-family districts, §60-410H(4) — accessory use, not 6+ principal multifamily.

**EXCLUDED districts (no multifamily):** R-2A, R-1A, R-1/2A, R-1/4A (one-family); B-RO-150, B-RO-20, B-RO-4 (research & office business); I-G, I-P (industrial). Full ledger: district-ledger.md.

### Envelopes — what is and is not in hand

The **verbatim §60-410H envelopes are UNREAD** (open item O-1). What exists is labeled corroboration only, and it must not be printed in a brief as code:

- *1979-era figures from a court summary* (Blitz v. Town of New Castle, App. Div. 1983, summarizing L.L. No. 16 of 1979, which created the MF provisions after Berenson v. Town of New Castle, 38 NY2d 102, struck the town's total MF exclusion): MFR-C permitted at **10–20 units/acre** (2BR-average basis) via incentive density bonuses; MFR-M **6.6–13.2 units/acre** on the same bonus system; MFPD **4.5–9 units/acre**; MFDRD base density **1.4 DU/acre** (1-acre districts) / **0.7 DU/acre** (2-acre district). These are 1979 figures as summarized in 1983 — corroboration of the system's shape, NOT current code text.
- *~2010 zoning abstract* (DelBello firm municipal zoning abstracts, New Castle section): the 3 MF residence districts carry min lot 1–5 acres; density on a sliding scale of **2,200 SF net lot area/unit to 13,200 SF/unit by bedroom count**; FAR n/a; building coverage 15–20%; impervious coverage 30–35%; height **3 stories / 35 ft**. Also historical, labeled as such.
- *B-R/B-RP apartments:* the abstract describes units above ground-floor commercial, capped at the lesser of 1,000 SF or 30% of building area, max 2BR — but that description likely predates the 2022 H(6) rewrite (L.L. #2 of 2022) and is contradicted in practice by the 50-unit 50 North Greeley application processed under H(6)(k). **Conflict recorded, not resolved** (see §10).

**Bottom line for the finder:** New Castle's 6+ yield is real but narrow — two small hamlet MF districts (MFR-C, MFR-M) and apartment rights in the two hamlet retail districts (B-R, B-RP), plus already-designated MFPD land. No brief can be priced until O-1 (verbatim §60-410H) closes.

## 4. Inclusionary / affordable housing (AFFH)

New Castle has no townwide inclusionary mandate. What exists is a district-by-district AFFH regime:

- **§60-220** (Article II, Definitions) contains the AFFH unit regulations; "Affordable Affirmatively Furthering Fair Housing (AFFH) Unit" is a defined term. **Workforce housing** is defined at **§60-210**: workforce = household income **≤90%** of Westchester County AMI (per the NG-Zero EAF's citation of the definition).
- **L.L. #2 of 2022 ("AFFH Units")** extended the AFFH model-ordinance provisions to multifamily in **B-R and B-RP**. County Planning Board referral **NWC 22-001 (Feb 7, 2022**, read in full) confirms the amendment's scope and states there is **NO townwide AFFH requirement** — requirements attach district by district and not all districts carry set-asides.
- **§60-410H(6)(k)** carries the B-R/B-RP apartment standards including AFFH. As applied in the 50 North Greeley application (applicant cover letter, May 20, 2025, DocumentCenter View/5131): 50 units → **10 affordable units (20%)**: 6 at ≤60% of Westchester County AMI + 4 workforce units. An earlier applicant document (EAF, Aug 3, 2023, View/4129) gives a different split (4 AFFH at 60% AMI + 1 workforce). **Applicant documents disagree; the verbatim §60-220 / §60-410H(6)(k) trigger, percentage, term, and any fee-in-lieu are UNREAD** (open item O-2). Do NOT import another town's model-ordinance numbers (e.g. North Castle's 10+ units → ≥10% AFFH) into New Castle — the county referral expressly frames New Castle's regime as district-specific.
- **NG-Zero (§60-430(19), special permit):** developments of 10+ units → **≥12% AFFH units, OR ≥10% AFFH if ≥2% (min 1) workforce units**; partial units rounded up (from the adopted-law draft text — see source-captures.md).
- **Fee-in-lieu of AFFH:** none found in any Ch. 60 text or document read in this fetch. Recorded as not found on the routes tried; the §60-220 verbatim read (O-2) is the closing route. (The **parkland/recreation fee** at §60-420G is a different charge — see §5.)
- Historical note (corroboration only): the 1979 system carried a density-bonus incentive of 2% per 1% low/mod units up to +30%, then 1% per 1% up to +50% max, with income eligibility a CPI-adjusted multiple of $17,000 and a residency-preference ladder (abstract + Blitz). Whether any of this survives in current §60-410H/§60-220 is exactly what O-1/O-2 close.

## 5. Parking (§60-420F) and the parkland fee (§60-420G)

- **§60-420F** is the off-street parking and loading section. Captured verbatim-by-quotation for the business-district multifamily row: **§60-420F(3)(a)(1) — multifamily in B-RP: 1 space per dwelling unit + ⅓ space per bedroom** (quoted in the AKRF parking memorandum for 50 North Greeley, Sept 29, 2023, DocumentCenter View/4185; that memo computes 72 residential spaces for the 50-unit project under the existing code). §60-420F also contains a B-RP parking-waiver mechanism (easement dedication to the New Castle Parking District) — a waiver mechanism, not a priced fee-in-lieu.
- **NG-Zero (§60-430(19))** carries its own reduced schedule: 1 space/unit with on-site car share; otherwise per-DU rental studio 0.85 / 1BR 1.1 / 2BR 1.4 (ownership 0.9 / 1.2 / 1.5); 1 enclosed bicycle space per unit. Special-permit district only.
- **MFR-C / MFR-M / MFPD parking rows: UNREAD** (open item O-3, same §60-420F live-browser read).
- **Parking fee-in-lieu:** none found in Ch. 60 on the routes tried. (The never-adopted FBC draft contained one; it is not law.)
- **Parkland / recreation fee — §60-420G** ("Parkland or parkland fees with multifamily site plan approval"), amounts per the town fee schedule citing §60-420G (code facts only): studio **$2,275**; 1BR **$3,500**; 2BR **$4,900**; 3BR **$5,950**; 4BR / single-family **$7,000**. This is a recreation fee on MF site plan approval, not an affordability fee-in-lieu.

## 6. Adopted map instrument and amendment chain

- **Adopting instrument: UNREAD.** The §60-300/§60-310 text that adopts the Zoning Map (its title and date) was not captured (open item O-4, live-browser eCode360 Article III read). The draft FBC's §60-820 referenced a map titled "Town of New Castle Westchester County New York Zoning Map" — draft language only, NOT evidence of the adopted instrument.
- **Depictions (not the adopted map):** the Westchester County Planning "Base Studies" zoning map (M12-1Zoning.pdf) and the county GIS Generalized Zoning layer (§7) both depict New Castle districts; the county expressly disclaims its layer as "not an officially adopted map... a depiction — or 'snapshot'."
- **Amendment chain (partial, from sources actually read):**
  - **L.L. No. 16 of 1979** — created the five MF provisions (MFR-C, MFR-M, MFPD, MFDRD, accessory apartments) after Berenson (per Blitz, App. Div. 1983).
  - **April 2011** — Town Board rezoned the Chappaqua Crossing campus (113.7 acres, former Reader's Digest) from B-RO-20, creating a 30.6-acre MFPD district (Town Board findings; Supplemental Findings Statement, Oct 14, 2013).
  - **L.L. #2 of 2022** — "AFFH Units": AFFH provisions extended to B-R/B-RP multifamily (text amendment; §60-220 / §60-410H(6)(k)).
  - **L.L. #7 of 2022** — "Apartment Below Street Level" (text; scope unread).
  - **L.L. #9 of 2022** — "Pin Oak & Briarcliff Road" (possible map amendment — unverified; open item O-5).
  - **L.L. #6 of 2023** — NG-Zero special permit adopted as §60-430(19) (text).
  - The chain's completeness is NOT proven: the town's Approved Legislation lists (2022–2026) and the NYS DOS local-law filings were not fully enumerated in this fetch (open items O-5/O-6). Per the platform's map-currency doctrine, the adopted map plus this chain — once O-4/O-5 close — is the district basis; depictions are corroboration only.

## 7. Per-parcel district source — SOLVED as a county derivation

- **Parcels:** Westchester County **MunicipalTaxParcels_Query** MapServer (county ArcGIS Server, giswww.westchestergov.com), **Layer 399 "New Castle Parcels"** (service item e66ae8dfd26b46339f3b07d5584be804). Service description: parcel data for all 43 municipalities, **data last updated April 2025**. Fields include SWIS, SBL, PRINTKEY, PROPADDRESS, OWNERNAME, PROPERTYCLASS, CITYTOWN_NAME/SWIS. **The parcel layer carries NO zoning field** — districts come from the spatial join below.
- **Zoning:** **Layer 10 "Generalized Zoning"** in the same county service. Fields: MUN (3-char), ZONING, ZONE_NAME, OVERLAY, YEARUPDATED, plus county-compiled STORIES / BLDG_COVER / TOT_COVERA. Layer description (read in full): "a compilation of local zoning districts... digitized from each of Westchester's 43 municipalities **between 2011 and 2024**. It is important to note that **it is not an officially adopted map** of local zoning, but rather a depiction — or 'snapshot'." **New Castle was one of the municipalities updated in the county's 2022/2023 outreach project** — comparatively good vintage for this layer.
- **Named defects:** (1) it is a COUNTY DEPICTION, not the adopted map — the §60-300 instrument (O-4) plus the amendment chain govern; (2) the layer's STORIES/coverage attributes are county-compiled values, NOT code values — never print them as standards; (3) NG-Zero is a special permit, not a district — no polygon is expected and none should be inferred; (4) the Chappaqua Crossing MFPD geography must be checked against the 2011 rezoning record at build; (5) the county depiction shows a combined "MFR-M/I-P" label in Millwood — a depiction artifact to be resolved against the code districts at build, not a district.
- **AGOL alternatives:** the county's AGOL compilation **wczoneupdate22** (org XKEHpOulfycN9cGC, services.arcgis.com) covers New Castle (fields incl. TOWN/ZONING/ZONE_NAME/MIN_LOT), compiled 2011–2020, last edited Nov 17, 2022, with the same not-an-adopted-map disclaimer. Standing warning from Waves 1–2: the sibling county **Zoning_ecode** AGOL service (org wcgis) was found truncated in other towns' checks — verify any AGOL county layer before building on it; the MapServer Layer 10 above is the primary route. The Zoning_ecode service was not queried for New Castle in this fetch (open item O-7).
- **Town-hosted / vendor AGOL:** none found. ArcGIS Online enumeration by search surfaced no Town of New Castle org or vendor-hosted zoning service (the town links county mapping). Recorded as searched-and-not-found on the search route; a direct AGOL org enumeration is open item O-7.
- **Feature counts:** NOT pulled — a REST count query against Layer 10 failed once on Dec 11, 2026 (network error) and was not retried. Counts for Layer 399 parcels and Layer 10 New Castle polygons are open item O-8 with the exact query route (REST query, MUN filter on Layer 10; unfiltered count on Layer 399).
- **Build instruction:** spatial join Layer 399 parcels × Layer 10 polygons (centroid-in-polygon), labeled COUNTY DEPICTION (2022/2023 outreach vintage for New Castle), with the MFPD/Chappaqua Crossing correction and the amendment chain applied from the ordinance record. No person-check endpoints anywhere in this route.

## 8. Moratoria sweep

- **L.L. #5 of 2022 — "Development Moratorium": EXPIRED, not live.** A Chappaqua-hamlet development moratorium (a continuation of prior town moratoria tied to the hamlet rezoning/FBC process). Per the Oct 11, 2022 special-permit application letter for 50 North Greeley (DocumentCenter View/3730), quoting the law: absent further Town Board action **the moratorium was set to expire November 19, 2022**; §3 of the law allowed the Town Board to terminate it earlier by resolution. No extension was found in any source read, and the 50 North Greeley application proceeded through site-plan and special-permit review in 2023–2025 — consistent with expiry. An extension check via the DOS filings / town Approved Legislation list is open item O-6 (belt-and-braces; nothing found suggests an extension exists).
- **BESS moratorium — not a multifamily moratorium:** L.L. No. 1 of 2025 (adopted Feb 11, 2025; filed with the Secretary of State Mar 3, 2025) imposed a six-month moratorium on battery energy storage system applications; L.L. No. 7 of 2025 (passed Sept 30, 2025) extended it six months; separate BESS legislation appears as L.L. #3 of 2026. Battery storage only — no effect on the multifamily screen. Recorded so no later reader mistakes it for a housing freeze.
- **No live multifamily moratorium found** in any source read on Dec 11, 2026.

## 9. UNREAD / open items — each with its closing route (no person checks, no Clerk/FOIL)

- **O-1 — §60-410H verbatim** (MFR-C, MFR-M, MFPD, MFDRD standards; H(6) B-R/B-RP apartment standards): live-browser eCode360 NE0395 read of the §60-410H node. Blocks pricing of every New Castle brief.
- **O-2 — §60-220 verbatim** (AFFH trigger, %, AMI basis, term, fee-in-lieu if any) and §60-410H(6)(k) verbatim: same live-browser pass.
- **O-3 — §60-420F full schedule** (MFR-C/MFR-M/MFPD rows): same live-browser pass.
- **O-4 — §60-300 verbatim district list + the map-adopting section** (instrument title and date): live-browser eCode360 Article III read (§60-300–§60-320 nodes).
- **O-5 — Amendment chain completion:** full enumeration of the town's Approved Legislation lists 2022–2026 (town website page) incl. the scope of L.L. #9 of 2022 (Pin Oak & Briarcliff Road) and L.L. #7 of 2022; live-browser read.
- **O-6 — DOS cross-check + L.L. 5-2022 extension check:** NYS DOS local-law filings for New Castle 2022–2026 (DOS interactive database, live-browser route) — confirms the chain and that the development moratorium was never extended.
- **O-7 — GIS remainder:** query the county Zoning_ecode AGOL service (org wcgis) for New Castle and complete a direct AGOL org enumeration for any town/vendor New Castle zoning service.
- **O-8 — Feature counts:** REST count queries — Layer 399 (parcels) and Layer 10 filtered to New Castle's MUN code — via the county MapServer query endpoints.
- **O-9 — Codifier currency stamp:** NE0395's own supplement/version stamp (live-browser read of the eCode360 library page), to replace reliance on the mirror's "current through 2025-07-08."
- **O-10 — §60-430(15) workforce housing and §60-440 verbatim:** same live-browser pass (confirms the special-use geography and the site-plan procedure's non-discretionary character for permitted uses).

## 10. Conflicts recorded, not resolved

1. **B-R/B-RP apartment form:** the ~2010 abstract describes B-R/B-RP units as above ground-floor commercial, ≤ the lesser of 1,000 SF or 30% of building area, max 2BR. The 2022 H(6) rewrite (L.L. #2 of 2022) and the 50-unit 50 North Greeley application under H(6)(k) point to a broader apartment right. The abstract likely predates the current H(6). Ordinance text (O-1) governs when read.
2. **50 North Greeley affordable split:** applicant's May 20, 2025 cover letter (6 AFFH at ≤60% AMI + 4 workforce = 10 of 50) vs. the Aug 3, 2023 EAF (4 AFFH + 1 workforce). Applicant documents, not code; O-2 governs.
3. **NG-Zero height:** the adopted-law draft text shows 50 ft struck and 60 ft inserted; the adopted figure is unconfirmed. Special-permit route in any event (excluded from the as-of-right count either way).
4. **County depiction "MFR-M/I-P"** combined label in Millwood vs. the code's separate MFR-M and I-P districts — depiction artifact; code governs.
5. **§60-300's own list vs. districts existing elsewhere in the chapter:** in other towns this pattern (enumeration lagging later-created districts) is common; whether New Castle's §60-300 lists MFPD/MFDRD and the overlays is part of O-4. Nothing in this pack depends on resolving it by inference.

## 11. Funding

**No town-specific funding items identified in this fetch.** (No New Castle-specific item surfaced in any source read; nothing is invented here. County/state programs live in the Westchester funding memo, not this pack.)

## 12. Pack contents

1. NEW_CASTLE_FETCH_MEMO.md (this file)
2. district-ledger.md — one row per district with status and section cites
3. source-captures.md — key verbatim captures with source URLs/sections

**Status: awaiting Muse verification.**
