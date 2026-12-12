# Filings-watch miss diagnosis — Dec 11, 2026 baseline (9 lots)

Status: **awaiting Muse verification.** Prepared Dec 11, 2026 from primary data only.

Sources used, per claim: MapPLUTO via NYC Open Data Socrata (dataset 64uk-42ks, pulled Dec 11–12, 2026); DOB NOW Job Application Filings (w9ak-ipjd, pulled Dec 11–12, 2026); the index itself — repo Protrader1988/signal, `bounty/data/offmarket/index.csv` (8,507 rows, fetched Dec 11, 2026); the baseline log `filings-watch-log.md` in this folder. District base FARs cited are the codified Zoning Resolution district figures (PLUTO does not carry max FAR): R4A 0.75, R5D 1.1, R5 1.25, R7-1 3.44 (Quality Housing; UAP uplift 4.13), R7A 4.6.

**Method note on "filed FAR":** DOB NOW's Open Data feed carries `total_construction_floor_area` (gross construction area), not the ZD1 zoning-floor-area breakdown. Every "filed FAR" below is TCFA ÷ lot area and is therefore an upper-bound approximation of zoning FAR. Filed ≠ approved: as of the pull, none of the nine jobs was approved as filed — statuses were Pending CPE/ACPE Assignment (819 E 221st, 672 Oakland), Plan Examiner Review (3009 Barker, 422 E 237th, 809 Brady), or Objections (811 E 219th, 3866 Laconia, 1846 Washington, 191 W 168th).

**Engine math, verified before diagnosing:** the index's per-lot `units_680` reproduces exactly as floor(lot area × district base FAR ÷ 680) on every checkable row — 809 Brady 2,500 × 3.44 / 680 = 12.6 → 12 ✓; 191 W 168th 2,849 × 3.44 / 680 = 14.4 → 14 ✓; 672 Oakland 12 ✓; the in-index Barker Ave sibling lots 2,127 × 3.44 / 680 = 10.8 → 10 ✓. (1846 Washington's per-lot 17 does not reproduce from R7A 4.6, which would give 19; the index's own blocker note says MX-14 is modeled on ZR §141-22 / §141-25(J) only, so its figure comes from that model and cannot be replicated from PLUTO alone.)

---

## Group A — true misses (lot absent from the index)

### A1. 819 E 221st St — 21u, X01493821-I1, BBL 2046800028
PLUTO: R5, CD 212, lot 5,713 SF (50 × 114.25), B1, 2 existing units, built FAR 0.24, owner of record an individual.
Filed: 21 units, 4 stories + penthouse, TCFA 15,955 SF → filed FAR 2.79; 760 SF/unit gross.
**Why absent — DISTRICT SCREEN (evidenced).** A census of all 8,507 index rows by district returns exactly 25 district values; the lowest-FAR districts present are R6B (base FAR 2.0) and a split R7-1/R5A. There are **zero rows in R5** — and zero in any R2/R3/R4/R5-family district. Block 204680 has zero index rows. At codified base FAR the lot would price at 5,713 × 1.25 / 680 = 10 units, so it is not a size failure; the district itself is outside the universe.

### A2. 3009 Barker Ave — 30u, X01482336-I1, BBL 2045430047
PLUTO: R7-1, CD 212, lot 2,127 SF, B2, 2 existing units, built FAR 1.41, owner 3009 BARKER LLC. Filed: 30 units, 6 stories + penthouse, TCFA 23,836 SF, "QUALIFYING AFFORDABLE HOUSING ON SITE."
**Why absent — NOT determinable from the available record; every obvious screen is ruled out with evidence.** R7-1 is the index's largest district (3,348 rows). Block 204543 carries 13 index rows, including lot 46 — the same owner's G0 garage lot at 3009A Barker (units_680 = 10) — and every other Barker Ave house lot on the block (lots 41, 42, 48, each 10u). Lot 47 is the only house lot on its block face missing. Screens tested and excluded: minimum lot area (the index contains R7-1 A/B/C house lots at 1,100 SF); built-FAR ceiling (the index contains R7-1 house lots at built FAR 1.41–1.44 and above; lot 47 is 1.41); district, CD, building class, existing-unit count — all match in-index siblings.
The one PLUTO attribute that distinguishes lot 47 from all six in-index same-block siblings: **its recorded lot frontage is 50.00 ft where every sibling is 25.00 ft, so front × depth = 4,258 SF against a recorded lot area of 2,127 SF (a 2.0× geometry inconsistency; the 50-ft frontage spans lots 46+47).** Whether the universe build dropped the lot on a geometry/dedup check cannot be proven from outside. **What would determine it:** the engine's universe-generation query (Claude's side) traced on BBL 2045430047, or a forced re-run of the universe pull with this BBL watched through each filter.
Filed envelope: on lot 47 alone the filed FAR is 11.2 (physically impossible — floor plate exceeds the lot). On the same-owner pair 46+47 (4,254 SF) it is 5.60, at 795 SF/unit gross — still above the R7-1 UAP FAR of 4.13. Block precedent: 3013 Barker (lot 43, 4,254 SF) stands built as a 31-unit D1 at PLUTO built FAR 5.35, so this block already contains a building at roughly the filed FAR; the mechanism behind both is not in PLUTO or DOB NOW.

### A3. 811 E 219th St — 38u, X01446133-I1, BBL 2046780033
PLUTO: R5, CD 212, lot 5,722 SF (50.08 × 114.25), B3, 2 existing units, built FAR 0.30.
Filed: 38 units, 6 stories, TCFA 24,978 SF → filed FAR 4.37; 657 SF/unit gross. Job description identifies it as an HPD MPP project.
**Why absent — DISTRICT SCREEN**, same evidence as A1 (zero R5 rows index-wide; block 204678 has zero index rows). At base FAR the lot prices at 10 units.

### A4. 3866 Laconia Ave — 21u, X01458360-I1, BBL 2047160005
PLUTO: R5D, CD 212, lot 4,361 SF, A2, 1 existing unit, built FAR 0.15, irregular lot (irrlotcode = Y, lot type 3).
Filed: 21 units, 4 stories + penthouse, TCFA 13,691 SF → filed FAR 3.14; 652 SF/unit gross. The floor plate (~2,738 SF) fits the lot; the FAR is the anomaly, not the footprint.
**Why absent — DISTRICT SCREEN** (zero R5D rows index-wide; block 204716 has zero index rows). At base FAR 1.1 the lot prices at 7 units — below the platform's 8-unit floor — so this is the one Group A lot where even a universe extension at base FAR does not produce a briefable envelope; its filed 21 units depend entirely on the unverified premium discussed in the pattern section.

### A5. 422 E 237th St — 33u, X01497503-I1, BBL 2033850080
PLUTO: R4A, CD 212, lot 9,278 SF (the largest of the nine), B3, 2 existing units, built FAR 0.36. PLUTO addresses the BBL as 4309 Vireo Ave (corner lot; the demolition filing on the same BBL uses the Vireo address, the NB uses 422 E 237th).
Filed: 33 units, 4 stories, TCFA 19,129 SF → filed FAR 2.06 against an R4A base FAR of 0.75; 580 SF/unit gross.
**Why absent — DISTRICT SCREEN** (zero R4A rows index-wide; block 203385 has zero index rows). At base FAR the lot prices at 10 units.

---

## Group B — envelope mismatches (lot in the index, filed units far above the per-lot figure)

Headline finding: **in three of the four cases, once the filer's actual zoning lot is used as the denominator, the engine's existing math (base FAR ÷ 680) reproduces the filed unit count within 0–1 units.** The brief engine's envelope math is not systematically undercounting. The gaps are zoning-lot scope and, on the watch side, comparing filed units against the per-lot row when a cluster row exists.

### B1. 672 Oakland Pl — filed 55u vs per-lot 12u, X01312212-I1, BBL 2030800064
The index carries a cluster row for this lot: 2030800062+63+64+67 (666/670/672 Oakland Pl + 2011 Crotona Ave) at **52 units**. PLUTO: four 2,500 SF R7-1 lots (10,000 SF total); lots 62–64 are held by sister LLCs (666 Oakland LLC / 670 Oakland PL LLC / 672 Oakland PL LLC), lot 67 by an individual. Filed TCFA 32,778 SF on the four-lot zoning lot = FAR 3.28, under the R7-1 base FAR of 3.44 — a legal-sized envelope at base FAR, no uplift needed.
**Driver of the residual gap (55 vs 52): the unit-size divisor.** The filer built at 596 SF/unit gross against the engine's 680. The headline "55 vs 12" was a watch comparison error (per-lot row instead of the cluster row).

### B2. 809 Brady Ave — filed 25u vs per-lot 12u, X01491594-I1, BBL 2042930004
PLUTO: lot 4 is 2,500 SF, R7-1, B2, 2 units. **Lot 3, immediately adjacent, is a 2,500 SF vacant (V0) lot under the same owner of record, 809 BRADY LLC.** The index carries lot 3 as its own 12u row but never clustered 3+4.
Filed TCFA 19,718 SF is physically impossible on lot 4 alone (6-story floor plate 3,286 SF > 2,500 SF lot) and fits lots 3+4 (5,000 SF) at FAR 3.94 — under the UAP FAR 4.13 and above base 3.44 only modestly; at base FAR on 5,000 SF the engine's own math gives 5,000 × 3.44 / 680 = 25.3 → **25 units, exactly the filed count.** The job description's "ONE TAX LOT ON ONE ZONING LOT" is contradicted by the floor-area arithmetic; the ZD1 zoning exhibit (not in Open Data) would settle which is right.
**Driver: zoning-lot scope — the cluster builder missed a same-owner vacant adjacent lot.** Not the divisor, not the FAR tier.

### B3. 1846 Washington Ave — filed 40u vs per-lot 17u, X01454684-I1, BBL 2029170014
PLUTO: lots 14 and 15 (2,943 SF each) are held by the same owner, 1846 WASHINGTON AVENUE LLC. The index's cluster row groups lots 11+14+15 at 74 units — but lot 11 (6,849 SF, F9 warehouse) belongs to a **different** owner (1840 WASHINGTON LLC). No 14+15 sub-cluster row exists.
Filed: 40 units, 6 stories + penthouse, mixed-use with ground-floor commercial, TCFA 27,211 SF. On the filer's actual zoning lot (14+15 = 5,886 SF) the filed FAR is 4.62 ≈ the R7A base FAR of 4.6, and the engine's math gives 5,886 × 4.6 / 680 = 39.8 → **39–40 units, the filed count.**
**Drivers: (1) the engine's cluster builder grouped across an ownership boundary and pulled in a non-residential lot, inflating the cluster to 74; (2) the watch compared filed units to the per-lot row (17).** On the correct zoning lot there is no gap at all.

### B4. 191 W 168th St — filed 34u vs per-lot 14u, X01457016-I1, BBL 2025300068
PLUTO: lot 68 is 2,849 SF, R7-1, A2, 1 unit. Filed TCFA 19,011 SF implies a 6-story floor plate of 3,169 SF — **larger than the lot itself**, so the building as filed cannot sit on lot 68 alone. With adjacent lots 70 (2,094 SF) and 71 (1,788 SF) the zoning lot is 6,731 SF: filed FAR 2.82 (under base 3.44), and engine math gives 6,731 × 3.44 / 680 = 34.05 → **34 units, exactly the filed count.** The index carries lot 70 as its own 10u row, no 68+70+71 cluster, and lot 71 is absent from the index entirely.
**Driver: zoning-lot scope.** Caveat, labeled as inference: PLUTO owners of record differ across the three lots (an individual / S6 WEST 168 STREET LLC / an individual), so a same-owner cluster rule would not have formed this group; the filer's control of lots 70–71 is inferred from the floor-plate arithmetic, not from any ownership record. The ZD1 would determine it.

---

## What the nine misses share

**Property type (all nine):** Bronx house lots — PLUTO land use 1, building class A/B, 1–2 existing units, built FAR 0.15–1.41, lot areas 2,127–9,278 SF. This is exactly the demo-to-multifamily class the Dec 2, 2026 audit already found the board thin on; the filings watch has now proven the class is not thin in the market, only in the index.

**Geography:** all five Group A lots are in Bronx CD 212 (Wakefield / Williamsbridge / Edenwald), within roughly a mile of the White Plains Road (2/5) elevated stations. Group B lots are CD 204/206/211. The Group A concentration is a district effect before it is a geography effect — CD 212's side streets are zoned R4A/R5/R5D — but the two coincide, so a district fix and a CD-12 fix are the same fix in practice for this class.

**Envelope pattern, Group A:** filed FARs run 2.2×–3.5× the codified base FAR of their districts (R5: 2.79 and 4.37 vs 1.25; R5D: 3.14 vs 1.1; R4A: 2.06 vs 0.75), at ordinary unit sizes (580–760 SF/unit gross — the 680 divisor is not the issue in Group A). **What mechanism, if any, makes these envelopes lawful cannot be determined from PLUTO + DOB NOW**: candidates include City of Yes low-density/transit provisions, zoning-lot mergers not visible in the filings feed, and non-compliant filings that examination will cut down (two of the five already sit in Objections). The PW1/ZD1 zoning exhibits in DOB NOW — not published in Open Data — would determine it lot by lot. The engine must not adopt filed FARs on faith; equally, the universe must not keep pretending the class does not exist.

**Envelope pattern, Group B:** no FAR-tier problem and no divisor problem of any size (worst case 3 units, Oakland). Every large gap was a **denominator problem**: the wrong lot set. Filed envelopes in this group are at or under base FAR on the filer's real zoning lot.

**Data-anomaly pattern:** the two hardest records (Barker lot 47's 2× frontage/area inconsistency; Brady's self-contradicting "one tax lot" description against impossible floor plates) are cases where a single source lies politely. Both were only visible by cross-checking sources against each other — which is what the regression test below institutionalizes.

---

## Class-level fixes

### Muse — sweep / watch changes

- **W1. Watch comparison rule.** Compare filed units against the *maximum* of (per-lot `units_680`, any cluster row containing the BBL) — never the per-lot row alone. Under this rule Oakland (55 vs 52) never flags, and Washington flags against the cluster, where the real error (lot 11) is visible. *(Proven by B1, B3.)*
- **W2. Same-owner zoning-lot scan on every kept I1 filing.** For each filing, pull PLUTO for the BBL's block face and report: adjacent lots under the same owner of record (including vacant V0 and garage G0 lots), the implied zoning-lot area, and filed FAR on both denominators (tax lot / presumed zoning lot). A filed floor plate larger than the tax lot (Brady, W 168th) or a filed FAR that only resolves on the expanded lot set is reported as ZONING-LOT-SCOPE with the recomputed figure, not as an engine undercount. *(Proven by B2, B4, and A2's 46+47 pair.)*
- **W3. Low-density house-lot stratum in the sweep.** Add R4A/R5/R5D/R5A (and any other sub-2.0-base-FAR residential district) house lots to the off-market sweep rotation, CD 12 first, carried as sweep candidates flagged "outside engine universe — district class pending E1." The class enters the candidate flow visibly instead of being silently absent. *(Proven by A1, A3, A4, A5.)*
- **W4. Geometry-anomaly surfacing.** In the sweep, flag (do not drop) any lot whose PLUTO front × depth diverges from recorded lot area by more than ~40%. *(Proven by A2: 4,258 vs 2,127 SF.)*

### Claude — brief engine changes

- **E1. Name or lift the district screen.** The index universe currently contains only districts with base residential FAR ≳ 2.0 (25 district values; nothing in the R2–R5 families). If that screen is deliberate, it should be documented as a platform decision, because it excludes the entire Bronx house-lot class that the market is actively filing on. If lifted, price the class at **codified base FAR** (819 E 221st 10u; 811 E 219th 10u; 422 E 237th 10u; 3866 Laconia 7u — sub-floor, correctly out) with a printed flag "filed-envelope premium unverified" where a filing exists above base FAR. Do not price filed FARs: their lawfulness is unestablished (see pattern section). *(Proven by A1, A3, A4, A5.)*
- **E2. Cluster builder — ownership-bounded clusters with sub-clusters.** (a) Form clusters from same-owner adjacency *including* vacant and garage lots held by the house lot's owner (Brady 3+4; Barker 46+47). (b) Do not group across an ownership boundary into a non-residential lot (Washington lot 11, F9, different owner, inflated the cluster 40 → 74). Where a maximal adjacency cluster is kept, also emit each same-owner contiguous run as its own row (a 14+15 row at ~40u would have matched the filing exactly). *(Proven by B2, B3.)*
- **E3. Universe-build exception report.** Lots rejected by the universe build should be emitted with the rejecting filter named, per lot — starting with a trace of BBL 2045430047, the one Group A lot whose exclusion no available evidence explains (every tested screen passes; its only distinguishing attribute is the PLUTO frontage/area inconsistency in W4). A silent rejection is how a single anomalous record becomes a permanent blind spot. *(Proven by A2.)*
- **E4. No change to the envelope core.** Base-FAR × lot area ÷ 680 reproduced the filed count within 0–1 units in B2, B3, B4 and within 3 in B1 once the zoning lot was right. Do not "fix" the divisor or add a UAP uplift to the base case on this evidence; the misses were scope, not math.

### Regression test — weekly filings watch (zero-miss check)

For every kept I1 new-building filing in each weekly window, assert all three, and print any failure in that week's report as a named miss with its class label:

1. **Presence:** the filed BBL appears in the index as a per-lot row or as a member of a cluster row. Failure label: DISTRICT-SCREEN (district absent index-wide) or UNIVERSE-GAP (district present, lot absent — the Barker class; each occurrence re-triggers the E3 trace).
2. **Envelope:** filed units ≤ 1.15 × the W1 comparison figure (max of per-lot / cluster `units_680`), **or** the excess is fully explained by the W2 zoning-lot recomputation printed alongside (recomputed envelope on the same-owner lot set, at base FAR ÷ 680, within the same 15%). Failure label: ZONING-LOT-SCOPE (explained by a lot set the engine has not clustered — feeds E2) or UNEXPLAINED (no denominator makes the filing fit — the Group A premium class; feeds E1's flag, never silently absorbed).
3. **Anomaly:** no PLUTO geometry inconsistency (W4 test) on the filed BBL goes unreported. Failure label: PLUTO-ANOMALY.

Baseline scoring under this test, Dec 11 window: 9 diagnosed lots → 4 DISTRICT-SCREEN (A1, A3, A4, A5 — resolve when E1 lands), 1 UNIVERSE-GAP (A2 — resolves when E3 traces it), 3 ZONING-LOT-SCOPE (B2, B3, B4 — resolve as E2 clusters land; B3 also corrects an engine overcount), 1 within tolerance after the W1 comparison fix (B1). A class that recurs two cycles running after its fix has landed is reported to Nikko as a fix failure, not as a new miss.

---

## What the evidence does not support

- **No claim that the Group A filed envelopes are lawful as filed.** None of the nine jobs was approved as filed in the data pulled; the lawful mechanism for FARs 2.2×–3.5× above codified base FAR in R4A/R5/R5D is undetermined, and the determining documents (PW1/ZD1) are not in Open Data.
- **No named criterion for Barker lot 47's exclusion.** District, CD, class, lot-size, and built-FAR screens are each excluded by counterexample rows inside the index itself. The frontage/area inconsistency is the lot's only distinguishing attribute, offered as the lead for E3's trace — not as a proven cause.
- **No claim that 191 W 168th's zoning lot includes lots 70–71 as a matter of record.** It is an arithmetic inference (the filed floor plate exceeds lot 68), labeled as such wherever used.
- **No replication of the MX-14 per-lot figure** (1846 Washington, 17u): the index's own note attributes it to a §141 model whose inputs are not in PLUTO; the diagnosis relies only on the cluster-level reproduction (39.8 ≈ 40), which uses the codified R7A FAR.
- The Dec 3, 2026 "verification universe" CSV in this workspace is a 125-row pull list, not the index universe; it was checked and carries no information about these exclusions.
