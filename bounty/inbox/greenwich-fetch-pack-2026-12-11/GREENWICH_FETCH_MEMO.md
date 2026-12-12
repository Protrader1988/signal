# GREENWICH, CT — ZONING FETCH PACK MEMO

**Town:** Greenwich, Connecticut (Fairfield County)
**Pack date:** December 11, 2026
**Status: awaiting Muse verification** (not VERIFIED)
**Prepared for:** BOUNTY platform — per-town fetch, district by district, from the town's own adopted Building Zone Regulations.

---

## 1. Scope and sources

This pack reads the **Town of Greenwich Building Zone Regulations** (Greenwich Municipal Code, Chapter 6, Article 1), the town's own adopted zoning code, published by the Town at greenwichct.gov/442/Building-Zone-Regulations as division PDFs plus a full-text PDF:

- **"Building Zone Regulations — Full Version August 2023"** (DocumentCenter/View/37847): regulations adopted February 1, 1926, **revisions through July 14, 2023**. Downloaded and read in full for this fetch (15,113 lines of extracted text). All section cites below are to this text unless an amendment is named.
- The town regulations page carries a standing list, **"Text Amendments approved since last Building Zone Regulations publication,"** which is the currency bridge between the August 2023 publication and today. Every amendment on that list was reviewed; the multifamily-relevant ones were read in their decision/application documents where published (see §2).
- Town GIS: the town's own ArcGIS Online organization (greenwichgis.maps.arcgis.com; services host services2.arcgis.com/cYiUUgMhu4YB7W9G), queried directly at the REST endpoints for this fetch.
- Town Resource Maps page (greenwichct.gov/440/Resource-Maps) for the map depictions.

No generalized or third-party zoning summaries were used for any standard. Where a standard could not be read from the town's own text, it is carried as UNREAD with its closing route (§9).

## 2. Code currency

- **Published text:** August 2023 edition, revisions through **July 14, 2023**.
- **Adopted-but-uncodified amendments** (from the town's own amendments list on the regulations page, observed December 11, 2026), multifamily-relevant:
  1. **PLPZ 2023 00303** — approved Dec 12, 2023, eff. Dec 20, 2023: new **§6-116 BEX-50R** overlay (residential in BEX-50). **Text READ in full** from the Commission's decision letter (DocumentCenter/View/39961).
  2. **PLPZ 2023 00312** — approved Nov 2, 2023, eff. Nov 10, 2023: §6-110(c)(1)(B), §6-110(d)(1), §6-17(d) — ground-floor residential permitted in LBR-2; waiver standards for the LB/LBR-2 ground-floor prohibition. Description read from the town list; full text UNREAD (route in §9).
  3. **PLPZ 2024 327 (00327)** — approved Nov 26, 2024, eff. Dec 4, 2024: new **§6-117 Old Greenwich Village District Overlay (OGVDO)**. **Text READ** (DocumentCenter/View/45228).
  4. **PLPZ 2024 00358** — approved Feb 25, 2025, eff. Mar 5, 2025: §6-116(f)(2) Affordable Housing Trust Fund payment timing clarified; §6-116(f)(3)(F) amended re clusters of 4–5 units up to 3% of units. Description read from the town list; full text UNREAD (route in §9).
  5. **PLPZ 2025 00177** — approved Jun 3, 2025, eff. Jun 11, 2025: §§6-5(a), 6-13, **6-93** amended to permit **conversion of an existing, vacant nursing home into multifamily housing subject to summary review** as defined in CGS §8-2r, in RA-4/RA-2/RA-1/R-20/R-12. Description read from the town list; operative conditions read in the §6-13 restatement inside the PLPZ 2026 00190 document (below).
  6. **PLPZ 2026 00080** — approved Apr 28, 2026, eff. May 6, 2026: §6-110 amended — BMR standards / Affordability Plan administration clarified. Description read from the town list; full text UNREAD (route in §9).
  7. **PLPZ 2026 00190** — approved Jun 23, 2026, **eff. July 1, 2026**: §§6-5(a), 6-13, 6-101, 6-110, 6-139.1, 6-155 amended to comply with **Special Session Public Act 25-1** (Oct 2025). **Text READ** from the town-posted copy of the adopted amendment (DocumentCenter/View/56696 — see the provenance caveat in §10, Conflict C-3).
  8. Also listed, not multifamily-substantive: PLPZ 2026 00273 (coastal §6-111, eff. Aug 12, 2026), PLPZ 2026 00207 (signs, eff. Jul 1, 2026), PLPZ 2025 00362 (smoke shops §6-195, eff. Dec 3, 2025), PLPZ 2025 00370 (HO §6-109, eff. Dec 3, 2025), PLPZ 2023 00405 (lighting, eff. Mar 27, 2024).
- The full text PDF's own back matter is a **chronological list of text amendments by section with effective dates** — the text-amendment chain of record for the published edition.

## 3. The 6+ as-of-right verdict

Greenwich's published (Aug 2023) code, standing alone, permits **no** general multifamily housing of 6+ units as-of-right anywhere in town: the district named Multi-Family (R-MF) makes new multifamily a **special permit** use (§6-98.1(a)(2)(A)); business-zone dwelling units at 5+ units require **special permit + site plan** (§6-110(F)(2)); waterfront multifamily is special permit (§6-107(b)); and every planned/conservation/elderly district requires a Commission **zone approval or zone change** (Divisions 3–8, §§6-115, 6-116(c), 6-114). Section 6-101(d) states the general rule: in all residential zones a special permit is required for two or more dwelling units on a lot (exceptions only as provided in §§6-98–6-99, as restated eff. 7/1/2026).

Two adopted amendments change the answer for two narrow routes. With amendments in force today:

### FIRM 6+ as-of-right — 2 routes

**Route A — Transit Community Middle Housing (TCMH), 6–9 units, business zones (eff. July 1, 2026).**
PA 25-1 (new CGS §8-2s) requires that a transit community middle housing development — a residential building of **2–9 units** — be allowed on any lot zoned commercial or mixed-use **subject only to summary review**. Greenwich implemented it (PLPZ 2026 00190) by: adding TCMH to **Use Group 3** (§6-100); adding the "Summary Review" definition to §6-5(a) (approval "without requiring that a public hearing be held, a variance, special permit or special exception be granted or some other discretionary zoning action be taken, other than a determination that a site plan is in conformance with applicable zoning regulations"); new **§6-13(b)(1)** (TCMH of 2–9 units in a commercial zone requires Summary Review rather than full Site Plan approval); and amended **§6-101** (TCMH developments of 2–9 units in commercial zones "shall not be subject to special permit, even if above these volume number, but Summary Review per Sec. 6-13"). Summary review is a ministerial conformance review — under the platform standard it counts as as-of-right, and the procedure is named here as required.
- **Districts (6): LB, LBR-2, CGB, CGBR, GB, GBO** — the zones where Use Group 3 dwelling units are a permitted use under §6-110(c)(1). (LBR-1 is NOT in the §6-110(c)(1) list — see §9, Open Item O-4.)
- **Envelope (base, §6-205(b) schedule + §6-110):**
  - LB: 2½ stories / 35 ft; FAR 0.5; max building area 30%; max lot coverage 75%.
  - LBR-2: 2½ / 35 ft; FAR 0.5; building area 30%; coverage 75%. (Units above ground floor per §6-110(c)(1)(B) as published; PLPZ 2023 00312 permits ground-floor residential in LBR-2 — text UNREAD, O-5.)
  - CGB: 3 / 40 ft; FAR 0.3 (0.9 only for qualifying historic structures / pre-1982 UG 2a filings); building area 30%; coverage 75%.
  - CGBR: 3 / 40 ft; FAR 0.3 for Use Group 2a/2b, **0.9 for all other permitted uses**; building area 30%; coverage 75%. (UG3 units above ground floor only, §6-103.1.)
  - GB: 3 / 40 ft; FAR 0.5; building area 25%; coverage 60%.
  - GBO: 3 / 40 ft; FAR 0.5; building area 25%; coverage 60%.
  - §6-110(f)(1): "There are not limits on the number of dwelling units permitted within those structures" (printed list: LB, LBR-2, CGB, GB, GBO) — yield is governed by FAR/bulk, not a unit cap; the TCMH building definition itself caps the route at 9 units per building.
  - Minimum lot area: the §6-205(b) table states "Note 1" for most business zones (no numeric minimum in the table; governed through §6-110).
  - Parking: **no minimum** for a residential-only development under 16 units (amended §6-155(a), eff. 7/1/2026), except inside a Conservation and Traffic Mitigation District (§5 below).
  - Affordability: whether the §6-110(d) BMR incentive tables condition a summary-review TCMH project is **not resolved by the amendment text read** — recorded as Conflict C-2 / Open Item O-2. The §6-110(F)(2) special-permit language for 5+ units was not itself amended — Conflict C-1.

**Route B — Nursing-home conversion, RA-4/RA-2/RA-1/R-20/R-12 (eff. June 11, 2025).**
§6-93 as amended by PLPZ 2025 00177 permits **conversion of an existing, vacant nursing home into multifamily housing subject to summary review** (CGS §8-2r) in the five single-family residence zones. Conditions as restated in amended §6-13(b)(2)/(a)(11): the structure is freestanding; it is not a nonconforming use; the conversion does not substantially alter the footprint; it does not result in total demolition; the owner has declared in writing that the nursing home has been vacant not less than 90 days immediately preceding the application; decision within 65 days of receipt (one consented extension of up to 65 days). If the conversion would substantially alter the footprint or demolish the structure, the Commission may require a public hearing, variance, or special permit. **This is a conversion route for existing structures only — no new-construction yield.** Unit count is whatever the existing structure holds (the route is not capped at 9 units in the text read).

### Counts

- **Firm 6+ as-of-right districts: 6** (LB, LBR-2, CGB, CGBR, GB, GBO — TCMH 6–9 units per building, summary review), **plus 5 districts carrying the site-specific conversion route** (RA-4, RA-2, RA-1, R-20, R-12 — existing vacant nursing homes only).
- **Provisional 6+: 0.** (Nothing was stretched to manufacture a provisional call; the two open questions that could widen the count — LBR-1 and the §6-110(d) BMR condition — are carried as open items, not provisional districts.)
- **All other districts and overlays: READ-AND-EXCLUDED** on cited reads (district ledger). The ledger carries 41 rows: every §6-2 class, the LBR-1/LBR-2 split, the mapped conservation subzones, H-1/H-2 separately, and the three post-2023 overlays (BEX-50R, OGVDO, CTMD).

### What is NOT a route (recorded so it is never misread downstream)

- **R-MF** ("Multi-Family" district): new multifamily is special permit, §6-98.1(a)(2)(A). Envelope if pursued discretionarily: §6-205(a) multi-family row — 4 stories / 40 ft, minimum lot area 2,400 SF per family, lot coverage 50% (per the schedule note for dwellings of 3+ families), yards 50/50/50 ft; §6-98.1(a)(2)(C) caps total ground floor area at 30% of gross lot area and total lot coverage at 50%; 15% moderate-income at >5 units (§6-98.1(e)).
- **R-6**: new two-family only, by administrative site plan on lots ≥7,500 SF (§6-98(a)(3)) — 2 units maximum; multifamily construction/conversion is special permit (§6-98(a)(4)); >5-unit developments carry the 15% moderate-income rule (§6-98(e)).
- **Business-zone dwelling units at 10+ units**, and at 5–9 units outside the TCMH form: special permit + site plan under §6-110(F)(2) (Aug 2023 text; see Conflict C-1 on its post-2026 scope).
- **WB**: multifamily (Use Group 7c) is special permit (§6-107(b)); conditions at §6-107(e)(4): min lot 20,000 SF; net density ≤1 DU per 4,200 SF of lot area; >5 units → 15% deed-restricted moderate-income; building coverage ≤15% of gross lot area for UG 7c (§6-107(e)(2)(B)); no residential use in FEMA V-zones.
- **CGS §8-30g**: an affordable-housing appeals/override procedure — **context only, never an as-of-right route**, per the platform standard. Context facts from the town's own Affordable Housing Trust Fund FAQ: Greenwich's affordable share is approximately 5.93% of housing (about 1,523 units, as of 2025), below the 10% statutory threshold, and the town has **no active §8-30g moratorium** and is unlikely to qualify for one in the foreseeable future (town FAQ, greenwichct.gov/2269).

## 4. Inclusionary / affordable requirements (read in the regulations)

Greenwich has **no single townwide inclusionary ordinance**. The requirements are route- and district-specific, all read in the text:

1. **§6-110 BMR regime (business zones LB, LBR-2, CGB, CGBR, GB, GBO)** — the incentive structure for dwelling units (rewritten 5/19/2021; administration clarified by PLPZ 2026 00080, text UNREAD):
   - **MID** (moderate-income dwelling units): income caps are multiples of the **median annual Town paid wages of Greenwich municipal + Board of Education full-time employees** — 1-person 1.2×, 2–3 person 1.5×, 4–5 person 1.8×, 6 person 1.9× (§6-110(b)). Not an AMI measure.
   - **AHU** (affordable housing units): ≤80% of median family income for the **Stamford-Norwalk HUD Metro FMR Income Area**, per CGS §8-30g-8 criteria (§6-110(b)).
   - Incentive tables (§6-110(d)): GB/GBO/CGB Table One — ≤4 units: 1 MID unit unlocks FAR 0.6 / 40 ft / 3 stories; ≤10 units: 1 AHU → FAR 0.75 / 45 ft / 4 stories; 11–24 units: **15% AHU** → FAR 0.75 + 1,000 SF per AHU up to 0.9, 47'5", 4 stories; 25+ units: **20% BMR split equally MID/AHU** → FAR 0.75 + 1,000 SF per BMR up to 0.9, 47'5", 4 stories. LBR-2/LB Table Two — ≤4 units: 1 MID → FAR 0.6 / 35 ft / 3 stories; 5+ units: **15% MID** → FAR 0.75 / 40 ft / 3½ stories.
   - Caps (§6-110(G)): MID max rent = 1.5% (studio) / 2% (1BR) / 2.5% (2BR) / 3% (3BR) of median annual Town paid wages per month, including common charges; MID max first-sale price = 4× (1BR) / 5× (2BR) / 6× (3BR) median Town wages. AHU rent/price per §8-30g-8 set-aside calculations.
   - **Term: BMR restrictions run in perpetuity** from the Certificate of Occupancy (§6-110(G)(3)); Declaration of Restrictions and Lien recorded on the land records; an **Affordability Plan** is required with the special permit + site plan application; Town / Housing Authority / qualified nonprofit purchase-option chain applies.
   - **Fee-in-lieu: none in §6-110.**
2. **§6-98(e) (R-6) and §6-98.1(e) (R-MF):** residential developments of **more than 5 units → 15% of units deed-restricted as moderate-income dwelling units**, procedures per §6-110(g); does not apply to §8-30g assisted housing developments (both eff. 5/19/2021).
3. **§6-107(e)(4) (WB, Use Group 7c):** developments of more than 5 units → **15% deed-restricted moderate-income** (§6-110(g) procedures).
4. **§6-116(d)(4) (BEX-50R overlay):** **20% of total dwellings as affordable housing units** (≤80% Stamford-Norwalk HUD median family income, §8-30g-8 eligibility; requirements apply **in perpetuity**, §6-116(d)(4)(A)(x)) **OR, at the applicant's election, a cash contribution to the Greenwich Affordable Housing Trust Fund** of **$250,000 × 20% of the total number of residential units** (= $50,000 per affordable-unit equivalent), paid 30% ($15,000) on the certificate of occupancy for each market-rate unit and 70% ($35,000) on initial sale of each market-rate unit (§6-116(f)(2), as adopted Dec 2023; payment-timing language clarified by PLPZ 2024 00358, text UNREAD). This is the only fee-in-lieu of affordable units found in the regulations read.
5. **Planned/senior districts** carry their own affordability purposes (R-PHD-N: Housing Authority-set prices for moderate-income households, §6-92(a)(2); R-PHD-E: elderly housing eligible for state/federal assistance, Housing Authority or nonprofit sponsor, §6-35/§6-42) — all zone-approval routes, excluded from the as-of-right count.

## 5. Parking (Division 15, §§6-154–6-155)

**Current law (as amended eff. July 1, 2026 by PLPZ 2026 00190):**
- **Residential-only developments of fewer than 16 units: NO minimum off-street parking** (§6-155(a)), unless the Zoning Enforcement Officer or Commission finds a specific adverse impact on public health and safety that cannot be mitigated by approval conditions without substantial adverse impact on viability.
- **Inside a Conservation and Traffic Mitigation District** (§6-155(b)): the least of (1) 1 space per studio/1BR unit, (2) 2 spaces per unit with 2+ bedrooms, or (3) the number recommended by a developer-submitted **parking needs assessment**.
- **Residential-only developments of more than 16 units** (§6-155(d)–(f)): the same least-of formula — 1 space per studio/1BR; 2 spaces per 2+BR unit; or the parking-needs-assessment number.
- **§6-110(e)(3) as amended:** no minimum parking for residential-only BMR developments under 16 units; over 16 units the per-bedroom ratios apply (studio/1BR 1 space per bedroom; 2BR 1.25 per bedroom; 3BR+ 1.5 per bedroom); mixed-use follows §6-155. (The amendment document prints two alternative drafts of this subsection — Conflict C-3.)
- **Mixed-use residential-commercial developments:** 1 space per dwelling unit unless the Commission deems a greater or lesser number appropriate (§6-155, retained paragraph (g)).
- **Parking fee-in-lieu:** CGS §8-2c (quoted in the amendment document) *authorizes* a town to adopt a fee-in-lieu-of-parking regulation for residential/mixed-use developments of 16+ units or commercial development. **No Greenwich fee-in-lieu regulation text was included in the amendment package read, and none was found in Division 15 of the published text** — recorded as not adopted in the sources read (Open Item O-6).
- **Pre-amendment §6-155 table (Aug 2023 text, superseded for residential-only developments by the above):** 1–2BR: 1 garage + 1 outdoor space per DU (2.0 total); 3+BR: 1 garage + 1.6 outdoor (2.6); studio: 1 garage + 0.6 outdoor (1.6); Housing Authority public housing: same formula, all spaces may be outdoors. Recorded for completeness; do not price from it for residential-only projects.

## 6. Zoning map — instrument, chain, depictions

- **Adopted map instrument: §6-3** — "The boundaries of the zones designated in Section 6-2 are established as shown on a map entitled, **'Building Zone Regulation Map, Greenwich, Connecticut,' dated September 30, 1947, and all amendments thereto.** The Building Zone Map and its amendments are, by this reference made a part of this Article and are displayed in the Town Hall."
- **Amendment chain:** map amendments are adopted by the Planning and Zoning Commission under §6-22 / CGS §8-3 (the same actions that carry text amendments). Confirmed map-amendment actions in the sources read: the **OGVDO boundaries** (PLPZ 2024 00379, companion to PLPZ 2024 00327, eff. Dec 4, 2024); the **BEX-50R designation at 1 American Lane** (PLPZ 2024 00260, 154.53 acres, BEX-50 → BEX-50R, filed with site plan/special permit PLPZ 2024 00261); the **CTMD boundaries** (two districts, §7 below). **A complete consolidated list of map amendments is not published online** — Open Item O-7 (closing route: the Town Hall map itself + the Commission's decision record; digital route: successive vintages of the town GIS Zone_Boundaries layer).
- **Depictions (not the adopted map):** the town's **Interactive Zoning Map** (greenwichgis.maps.arcgis.com, app "Zoning," item dd08394df7544ef7862d946a2ad5d7a5, owner Daniel.Clark_greenwichgis); the **Town Zoning Map PDF** (DocumentCenter/View/14293, linked from the Resource Maps page and from the app itself); the **Business Zone Maps PDF** (Resource Maps page). All are depictions of the §6-3 map as amended.

## 7. Per-parcel district source — SOLVED (town GIS)

All services are the **Town of Greenwich's own ArcGIS Online organization** (services2.arcgis.com/cYiUUgMhu4YB7W9G), queried December 11, 2026:

| Service | Content | Count | Vintage |
|---|---|---|---|
| **Parcels_PZ** /FeatureServer/0 | Parcels with **ZONING** and **gis_zone** fields per parcel, plus TAX_ACCT, owner (OWNER1/2, OWN_ADDR), ADDRESS, ACRES_GIS/SQFT_GIS, PROPERTY_C | **19,357 parcels** | layer last edited 2026-02-19 |
| **Zone_Boundaries** /FeatureServer/0 | Zone polygons; District field in **descriptive names** (e.g., "Multi-family residential," "General Business"), plus UseGroup/Conserv fields | 285 polygons | last edited 2026-02-17 |
| **ZoneBoundaries_ArcGIS** /FeatureServer/0 | Second zone polygon set (District/ZoneType) — the Interactive Zoning Map carries both layers | 54 polygons | last edited 2026-02-18 |
| **ImpactOverlayZones** /FeatureServer/0 | Central Greenwich Impact Overlay; Post Road Impact Overlay; Old Greenwich Village District Overlay; R-PHD-SU Overlay | 12 polygons | last edited 2026-07-23 |
| **CTMD** /FeatureServer/0 | The two Conservation and Traffic Mitigation Districts, Location = "West" and "East" | 2 polygons | last edited 2026-07-23 |

- **Parcels_PZ ZONING values** use regulation codes, including the LBR-1/LBR-2 split and overlay suffixes (e.g., CGB-HO, GB-IND-RE, R-20-HRO), conservation codes (RA-C1/C2/C4, RA-CC4, R-C7/C12/C20), R-PHD-E, R-PHD-SU, R-PR, BEX-50, H-1, H-2, WB, plus "P" (parking) and "W" (water).
- **Named defects (recorded, not resolved):**
  1. **16 parcels** return NULL/empty ZONING; the distinct-value list also contains a blank " " value and a **"zz"** placeholder value.
  2. **No BEX-50R value** in the parcel ZONING list — the 1 American Lane BEX-50R designation (PLPZ 2024 00260) is not yet reflected, or is carried under BEX-50; BEX-50R status must be confirmed per-parcel from the decision record before any BEX-50 brief.
  3. **No R-PHD-TH, R-PHD-N, CCRC, or MRCO values** in the parcel ZONING list (these districts may exist only as approved-but-unmapped designations, or not at all in town — the adopted map at Town Hall governs).
  4. **Inconsistent code spellings**: "RC-12-HO"/"RC-20-HO"/"RC-7-HO" alongside "R-C12"/"R-C20"/"R-C7"; "R-20-HRO" alongside "-HO" suffixes.
  5. **CTMD AreaSF = 0** for both districts (attribute unpopulated); CTMD boundaries are the town's depiction — the adopted district descriptions were filed with the Secretary of OPM per PA 25-1 §19(d) (closing route, O-3).
  6. Zone_Boundaries' District field is descriptive prose, not regulation codes — join parcels on Parcels_PZ.ZONING, not on the polygon layer's names.
- **Non-source warning:** a third-party-org service named "Zones" (services2.arcgis.com/HfsHDBmkGwb1UtID/…/Zones/FeatureServer, 288 features) returns district codes (CD-1L, CD-4, CV, SD-H…) that are **not Greenwich codes** — it is not a Greenwich source and must not be used for this town.
- CT ECO / UConn MAGIC statewide parcels were not needed: the town's own Parcels_PZ is the authoritative per-parcel district source. (Statewide parcel compilations would be a fallback only.)

## 8. Moratoria sweep

- **No live local multifamily development moratorium found.** Routes tried: the town's amendments list on the regulations page (runs through August 2026; no moratorium instrument); the full text of the August 2023 regulations; web search of town P&Z actions and news (Dec 2026). Recorded as searched-and-not-found with routes.
- **Not a moratorium:** in July 2026 the First Selectman and other officials publicly *called for* a state-level moratorium on state zoning/housing mandates (utility-capacity grounds). That is a political request directed at the Governor/General Assembly, not an adopted Greenwich moratorium; it changes no regulation cited here. Watch item only.
- **§8-30g moratorium:** none active (town AHT FAQ, §3 above) — context only.

## 9. UNREAD / open items (each with its closing route)

- **O-1 — PLPZ 2026 00190 signed decision letter.** The amendment text was read from the town-posted DocumentCenter copy (View/56696), which is titled a "Working Draft — post 4-23-26" and contains CAUSE/EFFECT commentary. Closing route: the Commission's decision letter for PLPZ 2026 00190 in the P&Z decision records on greenwichct.gov (AgendaCenter/DocumentCenter), to confirm the adopted text matches the posted copy, in particular §§6-13, 6-101, 6-155.
- **O-2 — §6-110(d) BMR tables vs. TCMH summary review.** Whether a 6–9 unit TCMH project approved by summary review must satisfy the §6-110(d) incentive-table BMR counts (or only when it claims bonus FAR/height) is not answered by the texts read. Closing route: PLPZ 2026 00080 decision text (BMR/Affordability Plan administration) + the PLPZ 2026 00190 decision letter (O-1); if still silent, the first TCMH summary-review approvals in the P&Z decision record.
- **O-3 — CTMD adopted descriptions.** Boundaries read from the town GIS CTMD layer (2 polygons, West/East, edited 2026-07-23); the adopted district descriptions and effective date not yet read. Closing route: P&Z agenda/decision records, July–September 2026 (the districts were discussed Jun 23 / Jul 7 / Jul 21, 2026), and the property description filed with the Secretary of OPM under PA 25-1 §19(d).
- **O-4 — LBR-1 and the TCMH mandate.** §6-110(c)(1) omits LBR-1 from the zones where dwelling units are permitted, so LBR-1 is carried READ-AND-EXCLUDED; whether CGS §8-2s nonetheless reaches LBR-1 lots (LBR is a commercial zone class; §6-103 permits Use Group 3 in "LBR" generally) is unresolved on the texts read. Closing route: PLPZ 2026 00190 decision letter + §6-103/§6-110 as republished in the next BZR edition. Do not count LBR-1 until closed.
- **O-5 — PLPZ 2023 00312 full text** (§6-110(c)(1)(B)/(d)(1), §6-17(d)): ground-floor residential in LBR-2 and the LB/LBR-2 ground-floor waiver standards. Affects ground-floor unit placement in LBR-2/LB only, not the 6+ count. Closing route: the amendment document on greenwichct.gov (DocumentCenter) / P&Z decision record for PLPZ 2023 00312.
- **O-6 — Parking fee-in-lieu.** No Greenwich fee-in-lieu-of-parking regulation found in Division 15 or the PA 25-1 amendment package (CGS §8-2c is enabling only). Closing route: the next republished Division 15 PDF on the regulations page; if a fee schedule is adopted it will print there or in a §6-155 amendment on the town's amendments list.
- **O-7 — Complete map-amendment chain.** Not published as a single consolidated list online. Closing route: successive vintages of the town GIS Zone_Boundaries layer + the Commission's map-amendment decision record; the adopted map itself is displayed in Town Hall (§6-3). Digital routes are exhausted first per platform rule; the Town Hall display is named as the instrument's location, not as a fetch route for this pack.
- **O-8 — PLPZ 2024 00358 full text** (§6-116(f)(2) payment timing; (f)(3)(F) clusters of 4–5 units up to 3% of units). Affects BEX-50R mechanics only (a special-permit overlay; no effect on the as-of-right count). Closing route: P&Z decision record for PLPZ 2024 00358 on greenwichct.gov.
- **O-9 — PLPZ 2026 00080 full text** (§6-110 BMR standards / Affordability Plan administration). Closing route: P&Z decision record for PLPZ 2026 00080 on greenwichct.gov. Also closes part of O-2.
- **O-10 — R-MF schedule extraction.** The §6-205(a) R-MF rows are partially garbled in the full-text PDF's table extraction (the multi-family row's "2,400 sq. ft. per family" and the FAR .60 placement). R-MF is special-permit in any event, so nothing in the verdict turns on it. Closing route: Division 21 PDF (DocumentCenter/View/37828) read in a table-faithful rendering.

## 10. Conflicts recorded — not resolved

- **C-1 — §6-110(F)(2) vs. the 2026 TCMH provisions.** The August 2023 text requires special permit + site plan for any §6-110 development of 5+ units. PLPZ 2026 00190 did not amend (F)(2), but amended §6-101 to exempt TCMH (2–9 units, commercial zones) from special permit and added §6-13(b)(1) summary review for the same class, implementing CGS §8-2s's "subject only to summary review" mandate. This pack follows the later, specific provisions for TCMH-form buildings and flags the unamended (F)(2) language here rather than silently harmonizing it.
- **C-2 — §6-110(d) BMR tables vs. TCMH.** See O-2. The incentive tables tie FAR/height tiers to MID/AHU counts for §6-110 developments generally; the PA 25-1 materials read do not state whether they condition a summary-review TCMH approval at base §6-205 FAR.
- **C-3 — PLPZ 2026 00190 provenance and the §6-110(e)(3) alternative.** The town-posted copy of the adopted amendment is a working-draft-format document (CAUSE/EFFECT commentary, bold/strikethrough) and prints **two alternative drafts** for amended §6-110(e)(3) (one without, one with the CTMD exception). The §6-155(a) no-minimum rule is stated without the alternative ambiguity, and the town's regulations page confirms approval (Jun 23, 2026) and the July 1, 2026 effective date; the (e)(3) alternative is resolved only by the signed decision letter (O-1).
- **C-4 — §6-104 cross-reference defect.** §6-104(C) (LB height) cross-references "6-103(C)" as printed — an apparent drafting slip in the code itself. Recorded as printed; the operative LB height (35 ft) is confirmed by the §6-205(b) schedule.
- **C-5 — §6-110 subsection lettering drift.** The extracted §6-110 mixes (f)/(F)/(G)/(H) lettering, and §6-104's cross-reference to "Sec. 6-110(g)" dates from 1987 while the current moderate-income procedures sit in the (G)/(H) material as extracted. Cites in this pack follow the section as printed in the August 2023 full text, with this drift noted.
- **C-6 — §6-101(d) vs. §6-98(a)(3).** §6-101(d) (special permit for 2+ units on a lot in all residential zones) sits alongside §6-98(a)(3)'s administrative site plan route for new two-family dwellings in R-6 on lots ≥7,500 SF (2023). The 2026 restatement of (d) ("Except as otherwise provided under Sections 6-98 through 6-99") confirms §6-98 governs in R-6. No effect on the 6+ count either way.
- **C-7 — Parcel-layer code inconsistencies** (GIS): "RC-12-HO" vs. "R-C12" spellings, "zz"/blank ZONING values, missing BEX-50R/PHD-TH/PHD-N values — §7 above. Depiction-layer defects; the adopted map and regulation text govern.

## 11. Funding

- **Greenwich Affordable Housing Trust Fund (town-specific, identified in this fetch):** created 2022; provides grants / low-interest loans to developers of affordable housing (town FAQ reports typical commitments of $50,000–$100,000 per project); $550,000 of federal ARPA funds allocated for FY 25-26; as of June 30, 2025, $400,000 committed to five qualifying projects covering 132 affordable units. The Fund also receives the §6-116(f)(2) BEX-50R contributions (CGS §8-2i fees). Source: Town of Greenwich Affordable Housing Trust Fund Board FAQs, greenwichct.gov/2269 (read for this fetch).
- No other Greenwich-specific funding items identified in this fetch. (State/federal programs are platform-level inputs, not town fetch items; §8-30g is recorded as context only, §3.)

## 12. Bottom line

Greenwich is the low-yield town it was expected to be — but not zero. On the published code alone there is **no** as-of-right 6+ multifamily anywhere (even R-MF is special permit). The yield that exists today comes from two 2025–2026 state-driven amendments: **6–9 unit middle-housing buildings by summary review in the six business zones (LB, LBR-2, CGB, CGBR, GB, GBO)** at base FARs of 0.3–0.9 with **no parking minimum under 16 units**, and the **vacant-nursing-home conversion** route in the five large-lot single-family zones. Everything else — R-MF, WB, the planned housing design districts, MRCO, CCRC, BEX-50R, HO, IND-RE — is discretionary (special permit and/or zone change) and is excluded from the as-of-right count on cited reads.

*Pack status: awaiting Muse verification.*
