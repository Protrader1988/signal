# HARRISON FETCH MEMO — BOUNTY expansion fetch pack, 2026-12-10

Town/Village of Harrison, Westchester County, NY — a coterminous town-village with a
single government and one zoning code. Hamlets: Downtown Harrison, West Harrison,
Purchase. Code: Town Code **Chapter 235 Zoning**, eCode360 library **HA0224**
(https://ecode360.com/HA0224). Full district ledger: `district-ledger.md` in this
folder. Source captures: `ecode360-browser-reads-2026-12-10.txt` in this folder.

Labeling used throughout: **CITED** = read in the Town's own codified text on
eCode360; **REPUBLISHED** = read in the zoneomics mirror of the same codified text
(spot-verified word-for-word against eCode360 where both were read — Articles VI,
VII, VIII, XVI matched); **TOWN-POSTED** = document hosted on harrison-ny.gov;
**SECONDARY** = third-party summaries, meeting transcripts, profiles. Nothing
SECONDARY is presented as code.

## 1. Code currency

- Ch. 235 spans §§235-1 – 235-96 in 17 articles (onthebooks.org chapter map,
  SECONDARY; article structure independently confirmed by the eCode360/zoneomics
  reads in this pack).
- Codifier currency: onthebooks.org states the Harrison code is **current through
  2026-04-09** (SECONDARY). The eCode360 New Laws page for HA0224, read 2026-12-10,
  states: **"There are currently no known new laws for this Code."**
- Latest codified amendment evidence inside the text itself: §235-17's history line
  runs through **9-4-2025 by L.L. No. 5-2025** (the GC-RF repeal — §7 below), and
  §235-96 (the multifamily moratorium) is in the codified text as added by **L.L.
  No. 2 of 2026**. No district, density or height change post-dating those
  instruments was found.
- Adopted-but-uncodified instruments: the moratorium **extensions are resolutions,
  not local laws** — §235-96 by its terms extends "by Town Board resolution," so
  extensions never enter the code text; they live in the Town Board record
  (§5 below). No other adopted-but-uncodified Ch. 235 instrument was identified.
- The DOS Local Laws database cross-check could not be completed from this
  environment: https://dos.ny.gov/local-law-search is an interactive form with no
  GET endpoint — named as gap **G6** (needs a live-browser session), the same
  posture as Mount Vernon's G9.
- Attachment currency caveat: the Attachment 3 copy in hand is the codifier's
  **Supp 120, Mar 2019** printing (broker-hosted copy of the codifier PDF — §2);
  the Attachment 2 copy in hand is the **Town-posted PDF** whose amendment line
  ends 3-29-2010 by L.L. 4-2010. Post-printing attachment amendments are tracked
  in §8 (G7).

## 2. District count and the 6+ unit town test

Harrison's substance lives in the chapter attachments: residence uses in
**Attachment 1** (§235-9A), residence dimensions in **Attachment 2** (§235-9B),
business uses in **Attachment 3** (§235-12A), business dimensions in
**Attachment 4** (§235-12B), TOD uses/dimensions in **Attachments 5/6**
(§§235-89/235-91). Framework sections: §235-8 (residence — uses only as indicated
in §235-9A, dimensions per §235-9B), §235-11/§235-12 (business), §235-7 (map and
boundary rules).

**20 districts** are in the current code: 10 residence (R-2.5, R-2, R-1, R-1/2,
R-1/3, R-75, R-50, B, GA, MF) and 10 business (PB, NB, CBD, SB-0, SB-1, SB-35,
SB-100, MFR, GC, TOD). The 19-district pre-TOD set is corroborated three ways:
the Westchester County GIS Generalized Zoning layer carries exactly those 19
values for Harrison (all YEARUPDATED 2011 — §7); the Town's 2006 comprehensive
plan profile counts 19 (7 single-family, 1 two-family, 1 garden apartment, 2
multi-family, 8 commercial); Attachment 3's columns are the 10 business
districts including TOD. TOD was added 12-21-2017 by L.L. No. 2-2018. A 21st
district, **GC-RF, existed 2023–2025 and was repealed** (see the district
ledger and captures §F; it is NOT a current district). The verbatim
§235-6 list itself is gap **G1**; the district set above is established by the
three corroborating sources named, not by the §235-6 text.

**Districts permitting 6+ unit multifamily AS-OF-RIGHT: 3 — MF, GA, MFR.**

| District | Basis | Envelope (code-printed) | Status |
|---|---|---|---|
| **MF** — Multifamily Residence (residence) | Attachment 2 sets a per-DU lot area and per-DU habitable minimum for MF and prints "Multifamily dwellings not a permitted use in these districts" across R-2.5…B only; §235-7I treats MF as a full district; district name is the use | Min lot 4,000 SF; **750 SF of lot per DU** (~58 DU/acre theoretical); max coverage 50%; height **4 stories / 45 ft**; min habitable 600 SF/DU; yards F20/S15 (30 total)/R20; lot width 50 ft (Att. 2, TOWN-POSTED) | ✔ counted — use row in Att. 1 verbatim is G3; classification rests on the Att. 2 + §235-7I + district-name chain, labeled |
| **GA** — Garden Apartment (residence) | Same Att. 2 chain as MF | Min lot **80,000 SF**; **2,500 SF of lot per DU** (~17.4 DU/acre); max coverage 20%; height **2½ stories / 26 ft**; min habitable 600 SF/DU; yards F50/S30 (60 total)/R50; lot width 80 ft (Att. 2) | ✔ counted — same G3 label as MF |
| **MFR** — Multifamily Limited Retail (business) | Attachment 3: "Multiple dwelling" = **P** in MFR; "Dwelling units over first-floor nonresidential uses" = P in MFR (Att. 3, Supp 120 Mar 2019 copy) | **UNREAD** — the MFR column of Attachment 4 was not obtained (G2). No density, height or coverage figure is printed here because none was read | ✔ counted on use; **envelope MISSING (G2)** — do not price MFR briefs until Att. 4 is read |

**Excluded, with the excluding basis:**

- **R-2.5, R-2, R-1, R-1/2, R-1/3, R-75, R-50** (one-family): Att. 2 habitable-area
  row — "Multifamily dwellings not a permitted use in these districts"; per-DU lot
  area equals the full single-family lot minimum (2.5 acres → 5,000 SF). §235-10.1/
  10.2 cluster is single-family detached only, discretionary, R-1/R-2/R-2.5.
- **B** (two-family): same Att. 2 note; district is two-family by name and by
  §235-4 definition (DWELLING, TWO-FAMILY = two units only).
- **PB, CBD, GC, SB-1, SB-35, SB-100**: Attachment 3 "Multiple dwelling" = **X**
  in each. (Dwelling units over first-floor nonresidential uses = SE in PB, CBD,
  GC — special exception, not as-of-right.)
- **SB-0**: "Multiple dwelling" = X; the separate "SB-0 multiple dwelling" row =
  **SE**, governed by **§235-17X** (read in full, CITED): min site 5 acres, only
  on parcels **south of I-684**, 350 ft frontage, cap **450 units** (750 if
  ≥25 acres AND adjacent to the Hutchinson River Parkway ROW), coverage ≤45%,
  6 stories, 350 SF lot area per family unit, min unit sizes 475 SF studio /
  600 SF 1BR, parking 1.25/DU. Special exception = excluded from the as-of-right
  screen. (Precedent: Renaissance Harrison, 80 West Red Oak Lane, ~28 acres —
  final SE approval granted by the Town Board Nov 5, 2026, 726 units, SECONDARY
  trade-press reports of the Town's own action.)
- **NB**: "Multiple dwelling" = **SE**, governed by **§235-17V** (CITED):
  dimensional per Attachment 4 NB column, except height — within 1,500 ft of the
  Harrison Metro-North station max **45 ft / 4 stories**; on Halstead Avenue max
  **40 ft / 3 stories**; usable open space as set by the Planning Board at site
  plan (superseding §235-25).
- **TOD**: the whole TOD Development requires **Special Exception Use approval**
  (Planning Board, subject to Town Board confirmation) plus site plan approval —
  **§235-94** (CITED). Excluded from as-of-right regardless of Attachment 5's
  per-use marks, which are in any case UNREAD (G4).
- **GC-RF**: repealed — captures §F and the editor's note at the end of §235-17.

Other residential routes, all discretionary and therefore excluded: **§235-17Z
Senior Living Facility** (SE; 55+; ≤25 units/acre; 55 ft / 4 stories; parking
0.5/unit; siting: ≥6 acres, ≥1,500 ft arterial frontage, single ownership at
enactment, previously non-residential — CITED); **SB-0 Attached Single-Family
Dwelling** (townhouse definition added 9-20-2022 by L.L. No. 4-2022, §235-4 —
its Attachment 3 cell is UNREAD, G7; the 2500-2700 Westchester Ave townhome
project proceeded by SE approval + text-amendment petition, SECONDARY county
referral HAR 21-003B).

**Procedural gate on everything above:** §235-71 (Article XII) — site plan
approval by the Planning Board is required for all uses other than one- or
two-family detached dwellings, in all districts. Procedural, not a use bar;
as-of-right classifications above already account for it the same way the other
town packs do.

**Moratorium overlay on the screen:** §235-96 freezes multifamily (3+ units)
applications and permits **inside the Areas of Concern only** (downtown street
set) through **May 28, 2027** — §5. MF/GA/MFR parcels inside that area are
zoning-valid but application-frozen until that date (waiver route exists);
parcels outside it are unaffected.

## 3. Affordability rule in effect

**Harrison has NO mandatory inclusionary or affordable-housing requirement.**
Searched: all of Ch. 235 as read for this pack (Articles I, II, III, V, VI, VII,
VIII, X, XI, XII, XVI, XVII; §235-17 complete; §235-4 definitions complete — no
"affordable housing" or "workforce housing" definition exists in §235-4), and
the parking article for any housing fee-in-lieu (none). The only
affordability-adjacent provisions in the code are:

- **§235-93A (TOD density bonus):** one of two *alternative* eligibility routes
  for a *discretionary* bonus of at most 10 extra units (studio/1BR only, fifth
  story allowed) is that "at least 10% of the total number of residential units
  within the TOD Development are reserved for workforce housing." **No AMI band,
  income standard, or control period is stated** in §235-93A, §235-17BB, or
  §235-4. The alternative route (§235-93B) is LEED Silver design. This is not a
  mandate: it prices nothing and applies only inside a TOD Development that
  itself needs SE approval (§235-94).
- **§235-17X(8)** (SB-0 multifamily): unit mix must be "primarily geared toward
  young people, empty nesters, and residents without young children" — a design
  standard for a special exception use, not an affordability requirement.
- **§235-17Z** senior living is age-restricted (55+), not income-restricted.

No set-aside percentage, no AMI band, and no affordable-housing fee-in-lieu
exists in Harrison's code. (The per-unit park/recreation fee referenced in the
Article VI usable-open-space rule is set by Town Board resolution under §137-1
— a recreation fee, not a housing fee; recorded so it is not mistaken for one.)

## 4. Parking (multifamily)

All CITED from Article VII unless noted:

- **§235-36** (Schedule for Residential Uses): **Multiple dwelling = 1½ spaces
  per dwelling unit; 1.25 per DU for parcels within the Downtown Revitalization
  Target Area.** 1-/2-family = 2/DU.
- **§235-17X(10)**: SB-0 Multifamily Residential = minimum **1.25 spaces/DU**
  (supersedes §235-36 for that SE use).
- **§235-17Z(6)**: Senior Living Facility = 1 space per 2 units.
- **TOD**: residential parking follows §235-36 **at the DRTA rate (1.25/DU)** —
  §235-90A places the whole TOD District inside the DRTA for parking purposes;
  §235-17BB(1) sets TOD retail/office SE parking at 2 per 1,000 SF GFA;
  §235-90B fixes the MTA Site structure at 475 commuter + 45 short-term + 64
  residential spaces; shared-parking reductions available on Planning Board
  findings (§235-90F).
- **No residential parking waiver:** the §235-35D/E/F first-10-spaces waivers
  (DRTA, Halstead Avenue Commercial Corridor, Silver Lake Commercial Area)
  apply to §235-37 *nonresidential* requirements; §235-35E(1) states expressly
  "The parking waiver shall not apply to residential uses."
- **No parking fee-in-lieu for residential uses** was found anywhere in
  Article VII (§§235-34–235-41 read in full).
- Supplemental bulk rule carried from Article VI: usable open space for
  multiple dwellings **200 SF per DU** (§235-25 standard, referenced by
  §235-17X(9) and §235-17V(6)); multiple-dwelling building separation ≥30 ft or
  ⅔ the height of the higher building (need not exceed 35 ft in the stated
  low-rise case).

## 5. The multifamily moratorium — §235-96 (Article XVII)

This is the single most consequential currency item in the pack.

**Codified text (REPUBLISHED, chapter 17 read):** §235-96's definitions
subsection provides — MULTIFAMILY DWELLING = a building or portion thereof
containing **three or more dwelling units**; MORATORIUM = no new permit, land
use application, or request for the development of a Multifamily Dwelling
**within the Areas of Concern** shall be accepted or reviewed by the Town
Board, Planning Board, ZBA or any town agency during the moratorium period,
and no building permit, special permit or variance shall be permitted or
issued for a non-exempt Multifamily Dwelling within the Areas of Concern
during the period; EXEMPT PROJECT = new one-family and two-family dwellings
and renovations/alterations to one- and two-family dwellings (incl. structural
additions, garages, accessory structures, pools); MORATORIUM PERIOD = six
months following the effective date of the section, thereafter without force
or effect **unless extended by Town Board resolution**. The AREAS OF CONCERN
definition names the downtown street set: **Oakland Avenue, Halstead Avenue,
Calvert Street, Harrison Avenue, Grant Avenue** (the definition's full
bounding text is a partial capture — G5).

**Chain (each link sourced; transcripts/agendas are SECONDARY records of the
Town's own actions):**

1. Original moratorium adopted **May 2025**, six months (Town Attorney
   statement, Jul 16, 2026 meeting; Planning Board referral PB25-010, Apr 2025).
2. Codified at §235-96 by **Local Law No. 2 of 2026** (identified as the
   operative instrument in the Town's Dec 3, 2026 agenda). Its adoption/
   effective date was not captured — G5. (The codifier's currency line,
   current through 2026-04-09, and the section's presence in the codified
   text bound it to on/before that date.)
3. **May 14, 2026:** Town Board extended the moratorium six months, to expire
   **November 28, 2026**. The Dec 3, 2026 agenda describes L.L. 2-2026 as
   "as amended by Town Board Resolution No. 2026-516" — identifying
   Res. 2026-516 with the May extension is consistent with the record but is
   **INFERRED, not proven**.
4. **November 18, 2026:** Town Board **approved (4–1)** a further six-month
   extension (item D.7, request of Deputy Village Attorney Andrea C. Rendo),
   new expiration **May 28, 2027**.
5. A proposed local law to amend §235-96 by adding a formal waiver process
   (plus fee waivers for exempt projects whose approvals expired during the
   moratorium) was heard Jul 16 / Sep 17 / Oct 1 / Oct 22, 2026 and **TABLED
   Oct 22, 2026 — not adopted** on the record read. A waiver mechanism is
   nevertheless in active use under the existing law: ALPHA5MK PLAYHOUSE,
   LLC's waiver request for **227-239 Harrison Avenue** was set for a Town
   Board public hearing on **December 17, 2026** (Dec 3, 2026 meeting).

**Status at this pack's date: the moratorium is IN FORCE within the Areas of
Concern through May 28, 2027.** It is geographically limited — it does not
freeze multifamily elsewhere in town (Purchase, West Harrison, the SB-0
corridor). Briefs for parcels fronting the five named streets must carry the
freeze and the May 28, 2027 expiry; the waiver route is discretionary and is
not an as-of-right path.

## 6. The adopted zoning map instrument

**§235-7A (REPUBLISHED, verified against the §235-7 framework):** "The
boundaries of each of the districts listed in § 235-6 are hereby established as
shown upon the duly adopted map entitled **'Zoning Map, Town of Harrison, New
York,'** which map, identified by the signature of the Town Clerk, is **on file
in the office of said Town Clerk** and which, with all notations, references
and other matters shown thereon, is hereby declared a part of this chapter."
Editor's Note: "The Zoning Map is on file in the offices of the Building
Department and the Town/Village Clerk."

- The section states **no adoption date** for the map; the instrument is the
  signed paper map as amended. Boundary interpretation rules are codified at
  §235-7B–J (boundaries follow Assessor's Maps as of the boundary's adoption
  date; Building Inspector scaling determinations; Board of Appeals appeals
  under §§235-58/235-59; the §235-7I MF-into-B extension for parking/yards/
  open space; §235-7J/§235-61A split-lot extensions).
- **No published copy of the adopted map was found online.** Routes tried:
  harrison-ny.gov uploads and agenda/document files (the Town posts code
  tables and applications there — the residential dimensional table was found
  there — but no zoning map PDF surfaced in any search); the county GIS
  depiction (a compilation, expressly "not an officially adopted map" — §7);
  the October 2026 Zoning Ordinance Update materials (a **draft** map for a
  pending rewrite — not the adopted instrument). Named as gap **G8**: the
  adopted map's current state is provable only as *adopted map + amendment
  chain*, per the platform's standing currency model.
- **Map amendment chain identified:** TOD district created by L.L. No. 2-2018
  (adopted 12-21-2017; corrections 10-1-2018); GC-RF created by L.L. No. 7 and
  8 of 2023 and **repealed 9-4-2025 by L.L. No. 5-2025**; no other post-2011
  map amendment affecting multifamily was identified. A 2026 petition to
  rezone ten parcels to R-50 (Hassett, Orchard Street area) was pending at
  public hearing Jul–Aug 2026 with no adoption on the record read —
  single-family, watch item only.

## 7. Per-parcel district source — SOLVED as a county derivation

No town-run ArcGIS organization or vendor-hosted Harrison zoning service was
found (routes: the Town website's own links; the county services directory
enumerated in full; the NR lesson applied — Harrison has no equivalent of New
Rochelle's unlinked LiRo service on any host found; the Town's eTRAKiT portal,
etrakit.townharrison.org, is a permit/submission system, and the Town stopped
accepting new building applications through it effective Sep 3, 2024).
**"Person check" is not used anywhere in this pack** (Nikko's rule,
2026-12-10).

The solved source is the **Westchester County GIS ArcGIS Server**
(giswww.westchestergov.com/arcgis/rest/services), service
**MunicipalTaxParcels_Query (MapServer)**, data last updated **April 2025**:

- **Parcels: layer 371 "Harrison Parcels" — 7,049 parcels** (live count query,
  2026-12-10). Fields: PRINTKEY, SBL, SWIS, PROPADDRESS, PROPAPT, PROPCITY,
  PROPZIP, OWNERNAME/OWNERADDRESS, PROPERTYCLASS, LOC_ST_NBR/LOC_STREET,
  SCHOOL_CODE/NAME, SHAPE.AREA. **The parcel layer carries NO zoning field** —
  identity and geometry only.
- **Zoning: layer 10 "Generalized Zoning"** — polygon layer, fields ZONING,
  ZONE_NAME, GENCODE, GENZDESC, OVERLAY, YEARUPDATED, MUN. A live
  distinct-values query for MUN='HAR' returned exactly the **19 pre-TOD
  districts**, **every polygon YEARUPDATED = 2011**, OVERLAY blank throughout.
  The layer's own description states it is a compilation digitized from the 43
  municipalities between 2011 and 2024, "not an officially adopted map… a
  depiction — or 'snapshot'"; its update lists (2015/16, 2021, 2022/23, 2024)
  do **not** include Harrison. Its STORIES / BLDG_COVER / TOT_COVERA attributes
  are county-compiled values, **not code values** — do not use them as
  envelope inputs (the Mount Vernon caution applies verbatim).
- **Method:** spatial join of layer 371 parcel centroids (with an
  area-weighted pass for split parcels) against layer 10 polygons = a
  **COUNTY DEPICTION** basis for every parcel, labeled as such. It is a
  depiction of the 2011 state of the adopted map, not the adopted map.

**Known depiction defects the build must carry:**

1. **TOD is absent** (created 2017). Downtown parcels inside the TOD footprint
   read their 2011 districts (CBD/MFR/NB/B). They must be re-based onto the
   TOD district as created by L.L. No. 2-2018 before any brief prints. The
   MTA Site is identified in the code itself: Town tax map **Section 18,
   Block 182, Lots 12 and 15** (§235-90B). The full TOD boundary is defined
   by the adopted map as amended by that law — re-basing the whole footprint
   is open fetch item **F1** (method: the L.L. 2-2018 boundary description/
   exhibit, then the Town's application record for the station-area parcels).
2. **GC-RF residue: none expected.** The county layer predates GC-RF's 2023
   creation, so no parcel carries it; post-repeal (Sep 2025) the pre-2023
   districts govern again — the 2011 depiction and the current state agree
   unless an intervening amendment touched the same land (none identified).
3. Any post-2011 individual rezoning other than TOD/GC-RF would be missed by
   the depiction; none was identified in the amendment record read for this
   pack. The count of parcels the join cannot assign (split/ROW/water
   polygons) is produced by the join itself and must print in the town pack
   as an open fetch count with the F1-style routes — never as a person check.

## 8. Funding — town-specific items

The Westchester funding memo
(`hidden_files/westchester-funding-2026-12-08/funding-sources-memo.md`, goal
workspace) was grepped for Harrison: **zero Harrison-specific items.** No
Harrison-only program, NOFA, or set-aside exists in that record. The
county-wide Westchester layer applies to Harrison as it does to every
Westchester town in the expansion: NHLA acquisition financing, HIF, Flex
Fund II, PRP, the Predevelopment Revolving Loan Fund via Community Capital
NY, Westchester County IDA, and the county HOME/CDBG programs — terms as
stated in that memo (including the 4% LIHTC equity price registered for the
Westchester packs). Nothing Harrison-specific is MISSING on the funding side;
the memo simply has no town page for Harrison.

## 9. Gaps — UNREAD / MISSING with exhaustion logs

Nothing below is routed to a clerk, a FOIL request, a purchase, or a person
check. Each is a fetch problem with the routes actually tried.

- **G1 — §235-6 district list, verbatim UNREAD.** Routes: eCode360 HA0224
  chapter TOC (JS-driven; does not render via text fetch); zoneomics chapter 2
  (begins at §235-7A — the §235-6 text is not on the page); indexed search for
  the section text (returned other municipalities). The district SET is
  established by three corroborating sources (§2); what is missing is the
  codified list's exact wording and district order. Next route: a live-browser
  read of the eCode360 HA0224 tree (the browser is a different renderer than
  the fetch shell).
- **G2 — Attachment 4 (Business Districts: Table of Dimensional Regulations)
  UNREAD.** This is the pack's most material gap: it carries the **MFR
  envelope** (density/height/coverage) and the NB base dimensions that
  §235-17V incorporates. Routes: eCode360 attachment nodes (the
  /attachment/<id>/ pattern is not indexed for HA0224 — searches returned
  other towns' attachments only); harrison-ny.gov uploads (the Town posts
  Attachment 2 there; no Attachment 4 file surfaced); applicant EIS documents
  (Renaissance Harrison DEIS scoping, 2500-2700 Westchester Ave DEIS/FEIS
  record, Webb Avenue FEIS — zoning chapters describe §235-17X but do not
  reproduce the Attachment 4 table); Westchester County Planning Board
  referral letters HAR 21-003B / HAR 22-001 (narrative only). Next routes:
  live-browser eCode360 attachment read; the Renaissance Harrison FEIS land
  use chapter appendix (accepted 2024, Town-held, agenda-posted in part).
- **G3 — Attachment 1 (Residence Districts: Table of Use Regulations)
  verbatim UNREAD.** The multifamily answer for GA/MF is established by the
  Attachment 2 chain (§2) and labeled; the table's remaining rows (e.g.,
  1-/2-family marks inside MF, townhouse rows) are unread. Routes: same
  eCode360/attachment and town-upload routes as G2; zoneomics chapter 3
  carries §§235-8–235-10.2 prose only. Next route: live-browser eCode360
  attachment read.
- **G4 — Attachments 5 and 6 (TOD use/dimensional tables) UNREAD.** TOD is
  excluded from the as-of-right screen by §235-94 regardless, so this gap
  blocks only the TOD envelope description, not any verdict. Routes: as G2.
  Next route: L.L. No. 2-2018's own exhibits (the adopting law contains the
  tables) via the Town Board's December 2017 agenda packet.
- **G5 — §235-96 partial capture.** In hand: the full definitions subsection
  (REPUBLISHED). Not in hand: the findings/applicability subsections, the
  AREAS OF CONCERN definition's full bounding text beyond the five named
  streets, any hardship subsection's codified wording, and L.L. No. 2 of
  2026's adoption/effective date. Routes: zoneomics chapter 17 (extraction
  begins mid-section at the definitions); eCode360 Article XVII node (node
  ID not indexed); Town Board agendas/transcripts (establish the chain and
  the waiver's operation, not the section's full text). Next routes:
  live-browser read of the codified Article XVII; the L.L. 2-2026 filing in
  the Town Board's early-2026 agenda packets.
- **G6 — DOS Local Laws database cross-check not completed.** The search at
  dos.ny.gov/local-law-search is an interactive form; no GET endpoint
  responded from this environment. The currency case rests on the codifier's
  New Laws page + the in-text history lines (§1). Next route: one
  live-browser DOS session for Harrison 2023–2026 filings.
- **G7 — Attachment 3 post-2019 state, partially tracked.** In hand: the Supp
  120 (Mar 2019) printing in full for the residential rows. Known post-2019
  changes: GC-RF column added by L.L. 7/8-2023 and removed by L.L. 5-2025;
  an "SB-0 Attached Single-Family Dwelling" row follows from the L.L. 4-2022
  definition but its P/SE/X cell is UNREAD; whether L.L. No. 2-2025
  (4-24-2025, amending §235-17) also touched any attachment is unverified.
  Next route: the current codifier printing via live-browser eCode360.
- **G8 — Adopted zoning map: no published copy found.** §6 lists the routes.
  The pack's currency position is the standing model — adopted map +
  amendment chain (§6) — with the county depiction (§7) as the working
  geometry, labeled.
- **G9 — §235-17X(4) amendment scope.** §235-17 was amended 4-24-2025 by L.L.
  No. 2-2025; the Mar 20, 2025 Town Board agenda referred a proposed
  §235-17(X)(4) amendment (the unit-cap subsection) to the Planning Board and
  County Planning Board with a hearing set Apr 24, 2025. The codified X(4)
  text in hand (450 / 750-unit tiers) is the current text either way; which
  words the 2025 law changed is unverified. No action needed for the build;
  recorded for the amendment chain.

## 10. Watch items (not law; do not build on these)

- **Village of Harrison Zoning Ordinance Update** — a comprehensive rewrite
  is in public draft (draft zoning map and draft district language dated
  **October 2026**, public information video and comment form live). NOT
  adopted. If adopted it would supersede this pack's district framework;
  the moratorium study (§5) is its predicate. Highest-priority watch item
  for this town.
- **Hassett rezoning petition** (ten parcels → R-50; hearings Jul–Aug 2026;
  no adoption on the record read) — single-family only.
- **Webb Avenue** (760-800 Owner LLC): 200-unit SB-0 apartment proposal that
  required a text amendment because the site sits outside §235-17X's
  geography; FEIS accepted Mar 29, 2022 (county referral HAR 22-001);
  outcome not captured in this pass.
- **Colonial Place Lofts, 207 Harrison Avenue** (PB25-033): mixed-use
  application under existing downtown zoning, in site plan/SEQR review at
  Dec 2025 — an application, not a rezoning; relevant to how the downtown
  districts are being used while the moratorium runs (it predates / sits
  outside the Areas of Concern freeze as an in-process application — its
  exact posture under §235-96 was not read; do not assume).

## Status lines (checklist form)

- Complete and cited: Ch. 235 framework and Articles I, II (§235-7), III, V
  (§§235-13–235-17 complete, incl. 17V, 17X, 17Z, 17BB and the GC-RF repeal
  note), VI, VII (§§235-34–235-41), VIII, X, XI, XII (§235-71), XVI
  (§§235-86–235-94), XVII (§235-96 definitions); Attachment 2 in full
  (Town-posted); Attachment 3 residential rows (Supp 120, Mar 2019);
  parking §235-36; no-inclusionary finding (§3); moratorium chain through
  the Nov 18, 2026 extension to May 28, 2027; adopted-map instrument
  (§235-7A); per-parcel source solved as a county derivation (§7).
- UNREAD or MISSING, named: §235-6 verbatim (G1); Attachment 4 — MFR and NB
  envelopes (G2); Attachment 1 verbatim (G3); Attachments 5/6 (G4); §235-96
  beyond its definitions + L.L. 2-2026 effective date (G5); DOS cross-check
  (G6); Attachment 3 post-2019 cells (G7); adopted map published copy (G8);
  L.L. 2-2025 scope (G9); TOD footprint re-base (F1, §7).
- Acceptance count: 20 districts accounted for — 3 as-of-right for 6+
  multifamily (MF, GA with full envelopes; MFR on use with envelope
  MISSING), 17 excluded with the excluding basis cited; GC-RF recorded as
  repealed history. This pack is a FETCH pack: status is **awaiting Muse
  verification** of the build, per the checklist — the fetch agent does not
  stamp the town verified.
