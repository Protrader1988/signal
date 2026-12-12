# NORWALK, CONNECTICUT — ZONING FETCH MEMO

**Pack status: awaiting Muse verification** (not VERIFIED)
**Fetch date:** 2026-12-11
**Municipality:** City of Norwalk, Fairfield County, CT
**Primary source:** City of Norwalk Zoning Regulations, effective February 19, 2024 (city DocumentCenter View/32460), read in full text; city Bulk & Height Schedule 7.9.25 (View/36646) used as a cross-check only — where the schedule and the regulation text differ, the regulation text controls.

---

## 1. Scope

District-by-district fetch of the City of Norwalk's own adopted zoning regulations, to answer one question: **which districts permit multifamily housing of 6+ units as-of-right** (permitted principal use; site plan review of a permitted use still counts as as-of-right and is flagged where it applies). Every district is READ-AND-CITED, READ-AND-EXCLUDED, or UNREAD with a named closing route (see district-ledger.md). No district-name parsing: all standards come from the regulation text or its tables.

## 2. Code and currency

- **Recodification (material fact):** Norwalk replaced its former Building Zone Regulations (lettered zones AAA/A/B/C/D etc.) with a new hybrid Euclidean/form-based code ("CityZone"). The Planning & Zoning Commission **adopted the new regulations and new zoning map on December 13, 2023, effective February 19, 2024** (city cover page, DocumentCenter View/32469; Regulations Article 2, §2.1, §2.1.6). The old lettered-zone code is SUPERSEDED and is not used anywhere in this pack.
- **Naming trap (recorded, not resolved — see §10):** the March 2023 public DRAFT used district names CD-3L / CD-3S / CD-5 / CD-5W. Those districts **do not exist** in the adopted regulations. Any source using them is pre-adoption material.
- **Adopted district universe (§3.3.1):**
  - Community Districts: CD-1L, CD-1M, CD-1S, CD-2, CD-3, CD-3W, CD-3C, CD-4, CD-4W
  - Special Districts: SD-H (Hospital), SD-IC (Island Conservation), SD-LI (Light Industrial), SD-HI (Heavy Industrial), SD-MC (Marine Commercial)
  - Civic District: CV
  - Added after the Feb 2024 base text: **SD-MW (Manresa Wilds)** — see Open Items.
  - Overlays: Flood Hazard Zone, Coastal Area Management, Aquifer Protection; Village District overlays O-EAVD (East Avenue), O-EVTZ (East Norwalk TOD), O-STVD (Silvermine Tavern), O-MSVD (Main Street).
- **Version/currency:** base text = Regulations effective 2/19/2024 (View/32460). The city maintains a consolidated **"Zoning Regulations Rev 3/28/25"** (View/34823) and an amendments spreadsheet ("Amendments_7_10_26", View/38198) recording the chain 2024-03R (eff. 2/19/2024) through 2025-06R (eff. 3/28/2025), 2025-08R, 2025-15R, 2025-35R, and 2026-31R (proposed). Currency therefore runs **past** the Feb 2024 base text; two fetch items below (CD-4 approval thresholds, CD-4 parking fee-in-lieu) must be closed against the Rev 3/28/25 text, not the base text.

## 3. The 6+ unit question — verdict

Building types are defined by unit count in **Table 4.3.8.B**: **Small Multifamily Building = 3–6 units** per building; **Large Multifamily Building = 7+ units** per building. Use permissions are in **Table 4.3.9.A** (P = permitted by right; PL = permitted by right with limitations; SPU = special permit; NP = not permitted); the operative limitations are in **§4.3.9.G**.

**Counts: 4 districts carry a firm or near-firm as-of-right 6+ route (CD-3, CD-3C, CD-4, CD-4W); 1 district carries a 6-unit-only route (CD-3W); 11 base districts are excluded; 1 district (SD-MW) and the 7 overlays are UNREAD.**

### FIRM as-of-right 6+ districts

| District | Route | Approval path | Density | Height | Coverage (max impervious) |
|---|---|---|---|---|---|
| **CD-3** | Large MF = **PL** (Table 4.3.9.A); Small MF = PL | §4.3.9.G.bb(1): ≤13 DU by zoning permit; **14–29 DU Site Plan (§8.4.5)** — still as-of-right; **>29 DU Special Permit (§8.4.8) — NOT as-of-right** | 1 DU / 1,650 SF lot area; no min lot area | 3.5 stories max | 80% (90% only for 30+ DU developments meeting public-realm/landscaping conditions — unreachable by-right because >29 DU needs a special permit) |
| **CD-3C** | Large MF = **PL**; Small MF = PL | §4.3.9.G.bb(2): >29 DU Site Plan; **30–149 DU Site Plan (§8.4.5)** — as-of-right; **>149 DU Special Permit — NOT as-of-right**; Main Street frontage conditions in (2)(a) | 1 DU / 1,650 SF; no min lot area | 2 stories min – 4 max | 80% / 90% (30+ DU w/ conditions) |
| **CD-4W** | Large MF = **PL**; Small MF = PL | PL per Table 4.3.9.A; any CD-4W-specific limitation subsection is UNREAD (Open Item 2) | 1 DU / 500 SF; no min lot area | 2 stories min – 4.5 max | 80% / 90% (30+ DU w/ conditions) |
| **CD-3W** (6 units only) | Large MF = **NP**; Small MF = **PL** | A single 6-unit Small MF building is as-of-right. 6+ via **multiple** Small MF buildings on one lot is **PROVISIONAL** — density (1 DU/1,650 SF) would allow it arithmetically, but a multi-building rule was not captured verbatim | 1 DU / 1,650 SF | 2.5 stories max | 80% |

### PROVISIONAL

- **CD-4** — Large MF = **PL** (Table 4.3.9.A), density **1 DU / 500 SF** (the city's highest), height **2 stories min – 6.5 max** (with step-downs near CD-2/CD-3 districts and street-specific caps), impervious 80%/90%. The frontage limitations at §4.3.9.G.bb(3)(a) were read (Main Street building-typology conditions; exceptions for Water St / Belden Ave / Commerce St / MLK Blvd frontages), but the **numeric approval thresholds in §4.3.9.G.bb(3)(b)** (the site-plan vs special-permit unit cutoffs, which mirror CD-3C's 30–149 / >149 structure in the CD-3C subsection) were **not cleanly captured** from the two-column base text. CD-4 is therefore PL-firm as a use, PROVISIONAL as to the unit count reachable as-of-right. Closing route: Open Item 1.

### EXCLUDED from as-of-right 6+ (READ-AND-EXCLUDED, Table 4.3.9.A)

- **CD-1L, CD-1M, CD-1S** — Large and Small MF both NP. Densities 1 DU/43,560 SF (CD-1L, min lot 43,560 SF), 1/12,500 SF (CD-1M), 1/6,250 SF (CD-1S); single-family districts.
- **CD-2** — MF NP; two-family district (2 DU per 5,000 SF lot).
- **SD-H, SD-IC, SD-HI, CV** — Large and Small MF NP. (SD-IC: min lot 2 acres, 2.5 stories, 25% coverage. SD-HI: residential density NP.)
- **SD-LI** — no multifamily building type permitted. Residential exists only as a **component** of Flex (residential portion P) or Mixed Use (residential portion PL) buildings, density 1 DU/1,650 SF "with limitations" (Bulk Schedule fn. 5). That is a mixed-use component route, not a multifamily principal use; recorded here as excluded for the platform's 6+ MF question and flagged in the ledger.
- **SD-MC** — Large MF and Small MF are **SPU** (special permit) — discretionary, therefore excluded from as-of-right. Density 1 DU/2,000 SF, min frontage 100 ft, 4.5 stories max. Townhouse = SPU-L.

### CT §8-30g — context only

Conn. Gen. Stat. §8-30g is an affordable-housing appeals/override procedure. It is **not** an as-of-right permission and is **not** counted as a 6+ route anywhere in this pack. It appears in the regulations only as context: §6.12 states the workforce program is consistent with §8-30g, and workforce max sale prices/rents are calculated under §8-30g-8 of the state agency regulations (§6.12.4.12–13).

## 4. Inclusionary / workforce housing — §6.12 (READ IN FULL)

Norwalk has a mandatory workforce-housing regulation, **§6.12**, applicable citywide to multifamily and mixed-use development. Deed restrictions run **in perpetuity** (§6.12.4.4, "maintain Workforce Housing Units as affordable in perpetuity"). Income basis is **state median income (SMI)**, not AMI, except where noted.

- **3–9 DU** (multifamily or mixed-use): either include **one (1) Workforce Housing Unit affordable at ≤80% SMI**, **or** pay an **inclusionary zoning fee of $10 per $1,000 of residential construction cost (1%)** into a city fund for housing at ≤60% SMI (§6.12.4.1).
- **10+ DU**: designate a minimum of **10% of units** as Workforce Housing Units, either:
  - (a) at **≤60% SMI** — and the development then may not be required to provide more than **1 parking space per DU**; or
  - (b) at **≤80% SMI** **plus** the 1% inclusionary fee ($10/$1,000 of residential construction cost).
  - Fractional requirements: designate one additional unit or pay the 1% fee on the fractional remainder. **No fee-only buyout exists for 10+ DU developments in the text read.**
- Counting credits: a 2BR workforce unit counts as **1.5 units**; a 3BR workforce unit counts as **2 units** (each capped at the aggregate number of market-rate units of the same bedroom count) (§6.12.4.5–6).
- Non-residential construction over 25,000 SF also pays the 1% fee (§6.12.4.3). Pre-existing (as of May 16, 2021) multifamily/mixed-use developments adding units comply for the new units only (§6.12.4.4 [numbering as extracted]).
- **Optional density bonus (§6.12.4.15):** a 10+ DU development may increase maximum density by **5%** (rounded up) for additional units deed-restricted in perpetuity at ≤90% SMI.
- **Majority-affordable relief (§6.12.4.16):** Multifamily (Large and Small), Mid-Rise and Mixed-Use developments with a majority (>50%) of units at ≤80% SMI or ≤60% AMI in perpetuity: parking capped at **0.5 spaces/unit**, may exceed district density by up to **50%**, and may exceed max stories by **+1 story in CD-3/CD-3W** and **+1.5 stories in CD-3C/CD-4/CD-4W/SD-LI**.
- Administration: Affordability Plan required (§6.12.5.1); units dispersed, same bedroom mix/quality on average (§6.12.5.1); units built on the same site (§6.12.6); occupancy priority to displaced tenants, then city/BOE employees, then city residents of 1+ year, then city workers (§6.12.4.7); income certified by the Planning & Zoning Commission (§6.12.4.8).

## 5. Parking — §4.3.12, Table 4.3.12.B-1 (ratios are code facts)

- **Large Multifamily: 1.3 spaces/DU. Small Multifamily: 1.3 spaces/DU.**
- Residential portions of Flex / Live-Work / Mid-Rise / Mixed-Use buildings: **1.3 spaces/DU**.
- **Townhouse: 1 space/DU.**
- Single-family / two-family: 2 spaces/DU, except **1.3/DU** in CD-3, CD-3W, CD-3C, CD-4, CD-4W, SD-MC, SD-LI.
- Workforce relief (§6.12): 10%-at-60%-SMI developments capped at 1 space/DU required; majority-affordable developments capped at 0.5 spaces/DU (see §4 above).
- City amendment **2024-58R** "clarified 1.3 parking spaces/unit in MF dwellings" (amendments list) — consistent with the table as read.
- **Fee-in-lieu:** **No parking fee-in-lieu exists in the adopted Feb 2024 base text** (full-text search of the base regulations for "in lieu" returned only unrelated uses). The city's amendment list records **2025-06R (eff. 3/28/2025)** as adding **"fee-in-lieu & other potential opt-outs in CD-4"** for parking/public-realm requirements. Whether a fee-in-lieu now exists in CD-4, and its amount, is **UNREAD** — closing route at Open Item 3. No amount is stated anywhere in this pack.

## 6. Zoning map — instrument and amendment chain

- **Instrument:** the Zoning Map is established in **Article 2, §2.1** of the Regulations; **§2.1.6** provides for adoption by the Planning and Zoning Commission. The Commission adopted the new map with the new regulations on **December 13, 2023, effective February 19, 2024**. The official map document is **"ApprovedZoningMap_Effective2_19_24"** (DocumentCenter View/32441).
- **Amendment chain:** the city's amendments spreadsheet (View/38198) records text/map amendments from **2024-03R (eff. 2/19/2024)** through **2025-06R (eff. 3/28/2025)**, plus 2025-08R, 2025-15R, 2025-35R, and 2026-31R (proposed). A later amendment added district **SD-MW (Manresa Wilds)** (city doc View/39354, referencing buildings existing as of 2026). Per the platform's map-currency doctrine, the operative map = the 2/19/2024 adopted map **plus** this amendment chain; the GIS depiction in §7 below is a snapshot of the adopted map only and does not carry the chain.
- District standards are also published by the city as standalone per-district PDFs "effective 2/19/24" (linked from the GIS layer's RegLink field, e.g. View/32362 CD-1L, View/32375 SD-LI) — depictions/extracts of the adopted text, not separate instruments.

## 7. Per-parcel district source — SOLVED DIGITALLY, with named defects

**Source:** City of Norwalk ArcGIS Online org (services2.arcgis.com/HfsHDBmkGwb1UtID, owner CityOfNorwalkCT), queried live via REST on 2026-12-11. **No person-check route is used or needed; the gaps below are OPEN FETCH items with digital closing routes.**

**Working route (use this):** spatial join of parcels against **`Zoning_Map_21924` / FeatureServer layer 10 ("Zoning Map")** — 288 polygons, field **`ZONING`** carries the adopted CD/SD/CV codes, field `RegLink` links each polygon to its per-district regulation PDF. Service data last edited **2024-03-08**, i.e. the depiction of the adopted 2/19/24 map. Polygon counts by district: CD-1L 8, CD-1M 9, CD-1S 51, CD-2 29, CD-3 27, CD-3W 2, CD-3C 2, CD-4 3, CD-4W 5, SD-H 1, SD-IC 26, SD-LI 10, SD-HI 4, SD-MC 8, CV 97, WATER 6. Overlays are a **separate** service (`Overlay_Zones_and_Village_Districts_21924`, layer 3) and must be joined separately. Parcels: **`Parcels` FeatureServer layer 0** — 21,911 features, full assessor attribute set, service last edited 2024-11-13; or `Municity_BaseMap` layer 4 (29,903 features — includes condo-unit records; count difference vs. the standalone Parcels service is recorded, not resolved).

**Named defects:**
1. **Assessor `Zone1` attribute is STALE — do not use.** In both parcel services, `Zone1` still carries **pre-2024 lettered zones** (B 9,395 parcels; C 4,546; A1 3,858; D 2,785; A2 2,320; A3 2,185; B2 1,128; I1 770; NB 641; RB 279; WSDD 256; CBDA/CBDB/CBDC; RPDC/RPDE; RI; LI2; IC; SNBD; 746 null). The assessor's zone field was never migrated to the CD districts. Per-parcel district **must** come from the spatial join, never from `Zone1`.
2. **The city's other zoning layers are pre-recodification.** The standalone `Zoning` service (261 features) was last edited **2020-05-22**, and `Municity_BaseMap` layer 2 "Zoning" (261 features) was last edited **2020-06-30** — both depict the superseded lettered-zone map. Only `Zoning_Map_21924` depicts the current code.
3. **`Distict` field data error in Zoning_Map_21924:** 8 polygons carry `Distict = "CD-3S"` — a district that does not exist in the adopted code; their `ZONING` code is **CD-1S**. The `ZONING` field controls; `Distict` (a descriptive-name field, misspelled in the source) should not be parsed for codes.
4. **Depiction ≠ adopted map, and the depiction is frozen at adoption:** `Zoning_Map_21924` reflects the map as adopted 2/19/2024. It does not reflect post-adoption map amendments (e.g. SD-MW; individual rezonings such as the Nov 19, 2025 P&Z hearing item to rezone 7 & 9 Couch St from CD-2 to CD-3). Any parcel-level reliance must run the amendment chain in §6 on top of the join.
5. CT ECO / UConn MAGIC: not needed as the primary route because the city org publishes the adopted-map depiction directly; MAGIC's municipal zoning compilations are derivative depictions and were not relied on.

## 8. Moratoria sweep

**No live multifamily moratorium in Norwalk, CT was identified.** Routes tried: (i) web search for Norwalk CT P&Z / Common Council moratoria 2024–2026; (ii) city DocumentCenter/ArchiveCenter results. Findings:
- The only adopted Norwalk CT moratorium surfaced was a **contractor-yard moratorium** tied to the Industrial Zones Study (2020, extended to September 2022) — expired and non-residential.
- A November 2023 East Norwalk Neighborhood Association letter **requested** a 6–12 month moratorium on special permits in the former RI zone pending a planning study — a request by a neighborhood association; no adoption was found, and the RI zone no longer exists under the 2024 code.
- DPW street-specific road-excavation moratoria (e.g. Richards Ave until Oct 9, 2026) are public-works paving holds, not zoning moratoria.
- Caution: several search results concern **Norwalk, California** (LA County shelter/commercial moratorium ordinances 24-1752U / 25-1758U) — a different city; disregarded.
- This is a searched-and-not-found result with routes above; a P&Z Commission agenda sweep for 2024–2026 remains the deeper closing route if certainty is required (Open Item 5).

## 9. Funding

**No city-specific funding items identified in this fetch.** (The §6.12 inclusionary fee is a code exaction paid into a city affordable-housing fund, recorded in §4 above as a regulation, not as a funding source for acquisitions.)

## 10. Conflicts recorded — NOT resolved

1. **Draft vs adopted district names:** March 2023 draft (CD-3L/CD-3S/CD-5/CD-5W) vs adopted §3.3.1 universe. The draft names appear in pre-adoption city documents still on the city site. Adopted text controls for this pack; the conflict is recorded because third-party sources still circulate draft names.
2. **Inside the city's own GIS layer:** `Distict = "CD-3S"` vs `ZONING = "CD-1S"` on 8 polygons (§7, defect 3).
3. **Assessor Zone1 vs adopted districts** (§7, defect 1) — unresolved in the city's data.
4. **Bulk & Height Schedule (7.9.25, View/36646) vs regulation text:** the schedule is a summary depiction. Densities/heights in §3 were cross-checked against it, but the regulation text and tables control; any schedule-only figure is labeled as such in the ledger.
5. **Subsection numbering drift:** the Feb 2024 base text's §4.3.9 limitation structure (F/G) vs the 2025-06R referral's restatement of §4.3.9.G (Large MF "shall comply with Workforce Housing standards Section 6.12"; CD-3 14–29 DU site plan). Substance agrees; numbering differs across versions.
6. **Parcel counts:** standalone `Parcels` service 21,911 features vs `Municity_BaseMap` parcels 29,903 features (condo-unit records appear to explain the difference; not verified feature-by-feature).

## 11. UNREAD / open items — each with its closing route

1. **§4.3.9.G.bb(3)(b) — CD-4 Large MF numeric approval thresholds** (site-plan vs special-permit unit cutoffs). Closing route: read §4.3.9.G in the consolidated **Zoning Regulations Rev 3/28/25 (DocumentCenter View/34823)** — the base text's two-column extraction garbles this subsection.
2. **CD-4W-specific limitation subsection**, if any, and any **multi-building rule** for Small MF in CD-3W. Closing route: same read of View/34823, §4.3.9.G and §4.3.8.
3. **Parking fee-in-lieu in CD-4** (existence and amount) as added by amendment **2025-06R (eff. 3/28/2025)**. Closing route: View/34823, §4.3.12 as amended; cross-check the adopted 2025-06R amendment text on the city DocumentCenter.
4. **SD-MW (Manresa Wilds) standards** — district added after the Feb 2024 base text; use table entry, density, and height unread. Closing route: city doc **View/39354** and its adopting amendment in the View/38198 chain.
5. **Moratorium certainty** — P&Z Commission agenda/minutes sweep 2024–2026 (ArchiveCenter) to convert the §8 searched-and-not-found into an exhaustive negative.
6. **Village District overlay standards** (O-EAVD, O-EVTZ, O-STVD, O-MSVD) — listed in the adopted regs but not read line-by-line; they modify base-district standards on affected parcels (O-EVTZ is a transit-oriented overlay and may carry its own density/height rules). Closing route: read the overlay sections of Article 3/4 in View/32460 (or View/34823) before any overlay-parcel reliance. Base-district verdicts in §3 do not depend on the overlays.
7. **Per-parcel amendment-chain application** — post-2/19/2024 map amendments (incl. SD-MW and individual rezonings) are not in the GIS depiction. Closing route: apply the View/38198 chain over the §7 spatial join at brief-build time.

---

*Sources actually read for this pack: Norwalk Zoning Regulations eff. 2/19/2024 (View/32460) — §§2.1/2.1.6, 3.3.1, Tables 4.3.1-E/H, 4.3.8.B, 4.3.9.A, 4.3.9.G, 4.3.12.B-1, 6.12; Bulk & Height Schedule 7.9.25 (View/36646); adoption cover page (View/32469); amendments list (View/38198); city ArcGIS REST services (Zoning_Map_21924, Zoning, Municity_BaseMap, Parcels, Overlay_Zones_and_Village_Districts_21924) queried 2026-12-11.*
