# BOUNTY acceptance run: one vintage

Started 2026-12-15T10:51:01Z · finished 2026-12-15T10:54:38Z · code ab58549be

coverage table: 58 programs (10 PRICED, 19 STRUCTURE-ONLY, 25 FLAGGED, 4 MISSING) -> /home/runner/work/signal/signal/bounty/data/program_coverage.md

Inputs (sha256, first 12):
- bounty/inbox/rent_schedule.csv 833b1d68599b
- bounty/inbox/market_rents.csv d1c73b620e2f
- bounty/inbox/deal_inputs.csv c548558d40d7
- bounty/inbox/status.csv 6b9acd5fc635
- bounty/inbox/letters_log.csv ab7434efdb74
- bounty/engine/brief_config.json 79507c579e4b
- bounty/engine/cost_params.json 4bac20284083
- bounty/engine/subsidy_params.json 249c215408e7
- bounty/snapshot/manifest.json f864a4897688

Briefs coverage (finder, 12,665 candidate lot sets): 0 of 17 screen-passing lot sets with a real price carry a live brief. 9,145 lot sets pass on the DOF proxy: 0 carry a live brief + 8,504 an off-market brief = 8,504 (641 without). The off-market index holds 8,507 rows (3 not in the current finder).

Briefs generated in this run: 0 (finder top 20 + every brief key on record + the Job 9 acceptance cases), all at UTC

```
== brief_test.mjs
FAIL  brief_test.mjs exited 134:  1: 0xe48c12 node::OOMErrorHandler(char const*, v8::OOMDetails const&) [node] (no silent failures)
== job9_test.mjs
FAIL  job9_test.mjs exited 134:  1: 0xe48c12 node::OOMErrorHandler(char const*, v8::OOMDetails const&) [node] (no silent failures)
== job10_test.mjs
FAIL  job10_test.mjs exited 134:  1: 0xe48c12 node::OOMErrorHandler(char const*, v8::OOMDetails const&) [node] (no silent failures)
== job11_test.mjs
FAIL  job11_test.mjs exited 134:  1: 0xe48c12 node::OOMErrorHandler(char const*, v8::OOMDetails const&) [node] (no silent failures)
== job13_test.mjs
FAIL  job13_test.mjs exited 1: Error: ENOENT: no such file or directory, open '/home/runner/work/signal/signal/bounty/data/briefs/briefs.csv' (no silent failures)
== job14_test.mjs
PASS  K1. NCF Table 2 confirmed in the text layer (caveat closed); 4% column >= 120 units, 9% column < 120
FAIL  K2. every NCF route line prints the sponsor-equity field (0.25% of TDC per point over 60% AMI; land discount up to 50%) — 0 lines
PASS  K3. every NCF route line prints HPD's acquisition rule (lesser of price and appraisal, no rezoning uplift) with appraisal MISSING
PASS  K4. HDC second caps print where the HDC second prices ($65,000/unit, $20M, 1% paid in perm)
PASS  K5. NCF paid fee schedule tiered ($50K to 100 units, $20K to 250, $10K beyond); deferred fee capped at 15 years of net cash flow
PASS  K6. BCP treatment note carried (capitalized remediation; credits syndicated or bought at conversion; excess 50/50); flag only, no cost
PASS  K7. SHLP $100K / $210K and SARA $75K / $235K confirmed at July 2025 vintage
FAIL  K8. every subsidy brief prints its IH studio-rent basis (2025 AMI at 0.7 HHF election, or 2026 at 0.6) — 0 briefs
PASS  K9. finder emits one row per lot set (no duplicate assemblage rows) — 12665 rows, 0 duplicates
FAIL  K10. acceptance run prints the brief-count and off-market reconciliations
FAIL  K11. every 4% route under 120 units names NCF subsidy as an unpriced case-by-case option (standing rule, Muse 2026-12-08); no brief says the NCF columns are unverified or the subsidy is excluded — 0 sub-120 4% lines
JOB 14: 4 FAILED (7 passed)
FAIL  job14_test.mjs exited 1:  (no silent failures)
== acceptance.test.mjs
PASS  1. 1337 Inwood Ave standard ZFA = 76,430 BSF  — 76430 BSF
PASS  1. 1337 Inwood Ave ~96 units @795  — 96 units @795, 112 legal max @680
PASS  2. 121 E 169th St standard ZFA ~ 25,280 BSF  — 25284 BSF (4,200 x 6.02)
PASS  2. 121 E 169th St ~31 units @795  — 31 units
PASS  3. R6 5000 SF reads 2.20 / 3.90  — 2.2 / 3.9
PASS  3. R6 4278 SF reads 2.20 / 3.90  — 2.2 / 3.9
PASS  3. R6 2500 SF reads 2.20 / 3.90  — 2.2 / 3.9
PASS  4. R7X portion only: 8,424 x 5.00 = 42,120  — 42120
PASS  4. M1-2 portion (no MX pairing) contributes zero  — M1-2: residential use not permitted
PASS  4. total not double-counted (42,120, not 67,000 or 83,730)  — 42120
PASS  4. affordable tier on R7X only: 50,544  — 50544
PASS  6. one merged envelope  — 60 ft x 135.65 ft, 8139 SF
PASS  6. one combined BSF ~ 31,362 (pipeline)  — 31358 BSF, wide-street blend
PASS  6. per-lot contributions shown and sum to total  — 745 E 180th St 10453, 747 E 180th St 10453, 749 E 180th St 10453
PASS  5. compliant rear yard: clean plate  — 19 units, typical floor 4 units, efficiency 64%
PASS  5. 5 ft rear yard: affected floors flagged, no clean plate  — 5 floors flagged; units 19 -> 9; e.g. floor 1: rear windows 5 ft from the rear lot line; ZR §23-372 needs 20 ft; 2 rear units not counted
PASS  5. shallow lot (60 ft): window distance follows the shallow rear yard (min 10 ft), still clean  — rear yard 10 ft
PASS  7. Inwood (J, narrow, MIH): 125 ft standard / 145 ft affordable  — 95/125 std, 105/145 aff (ZR §23-432 R8A)
PASS  7. J R8A on a wide street outside MIH: R8 wide-street rules (§141-22 / §141-25)  — FAR 6.6846 / 8.011, height 135 std, 175 aff
ALL ACCEPTANCE TESTS PASS (spec 1-6, plus 7: Jerome height regression)
== snapshot.test.mjs
PASS  0. manifest: pluto  — OK · 89169 rows · release 26v3 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: lot_geom  — OK · 89169 rows · release 26v3 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: ztld  — OK · 89301 rows · release 2026-11-05 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: dob  — OK · 225318 rows · release BIS updated 2026-12-12; DOB NOW updated 2026-12-12 · extracted 2026-12-13T13:39:25Z
PASS  0. manifest: acris_legals  — OK · 758964 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-15T06:30:37Z
PASS  0. manifest: acris_master  — OK · 643022 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-15T06:30:37Z
PASS  0. manifest: acris_parties  — OK · 1690048 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-15T06:30:37Z
PASS  0. manifest: fema_zones  — OK · 799 rows · release DFIRM 34003C, 360497, 36059C, 36119C; panels effective 2007-09-05 to 2019-08-28 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: fema_panels  — OK · 52 rows · release effective 2007-09-05 to 2019-08-28 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: dof  — OK · 218844 rows · release roll 2027; updated 2026-09-14 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: zoning_districts  — OK · 1053 rows · release service data last edited 2022-12-14 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: dcm_streets  — OK · 4803 rows · release service data last edited 2025-12-01 · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: e_designations  — OK · 1665 rows · release service current at extraction · extracted 2026-12-06T16:07:22Z
PASS  0. manifest: context  — OK · 89169 rows · release derived · extracted 2026-12-12T18:29:24Z
PASS  1. 1337 Inwood Ave 76,430 SF std  — 76430 (R8A, 12696 SF, Inwood Avenue: 60 ft mapped (DCM snapshot))
PASS  1. 1337 Inwood Ave 96 units @795  — 96
PASS  2. 121 E 169th St read as a wide street from the City Map snapshot  — East 169 Street: 80 ft mapped (DCM snapshot)
PASS  2. 121 E 169th St 30,240 SF std (R8 wide-street row)  — 30240 · pipeline 25,284 was narrow-street
PASS  2. 121 E 169th St 38 units @795 (pipeline said 31)  — 38
PASS  2. 121 E 169th St affordable tier 36,288 (8.64, outside MIH)  — 36288
PASS  2. 121 E 169th St: 7.20 labeled as the STANDARD tier's wide-street row (site attribute), affordable tier labeled UAP / not MIH  — standard · wide-street row (ZR §23-22 fn 1, site attribute: whole site within 100 ft of a wide street) | affordable · UAP (lot not in an MIH area)
PASS  2. 121 E 169th St narrow-street arithmetic still 25,284  — fixture
PASS  3. R6 2.20 / 3.90 on all 8338 narrow-street single-district R6 lots
PASS  4. 458 Southern split from GIS  — R7X 8472 / M1-2 8342 · DCP zoning districts x lot polygon (snapshot)
PASS  4. 458 Southern M portion contributes zero  — M1-2: residential use not permitted
PASS  4. 458 Southern 42,120 SF std (±0.5%)  — 42189
PASS  6. E 180th lots found in snapshot  — 2030960009, 2030960008, 2030960006
PASS  6. E 180th assemblage 31,358 SF std  — 31358 · 2030960009 10453, 2030960008 10453, 2030960006 10453 · East 180 Street: 80 ft mapped (DCM snapshot)
JOB 1 ACCEPTANCE PASS: manifest complete; Phase 1 values reproduced from the snapshot with the network off
== zola_test.mjs
PASS  ZL1 1720 Boone Ave prints exactly Inclusionary Housing Zone, FRESH Zone, Coastal Zone, Environmental Designation, Appendix I (ZoLa: Inclusionary Housing Zone, FRESH Zone, Coastal Zone, Environmental Designation, Appendix I)
PASS  ZL1 Boone E-designation carries hxm3-23vy detail: Environmental Designation: E-277 (Hazardous Materials, Air Quality, Noise; effective 2011-10-05; CEQR 10DCP017X; ULURP C100310ZMX): Air Quality - HVAC fuel limi
PASS  ZL1 Boone context block: Surrounding zoning (lots on this block and within ~500 ft): R7A 8 lots, R6A/C2-4 5 lots, R7X/C2-4 5 lots, R7-1 4 lots, R6A 3 lots, R7X/R7A 3 lots
PASS  ZL2 500 Gerard Ave MIH: OUT per DCP MIH Areas (per source, extracted 2026-12-13); MapPLUTO agrees
PASS  ZL3 500 Gerard Ave (2023500034): Inclusionary Housing Zone, FRESH Zone, Environmental Designation, Appendix I vs ZoLa Inclusionary Housing Zone, FRESH Zone, Environmental Designation, Appendix I
PASS  ZL3 3114 Park Ave (2024180005): FRESH Zone, Appendix I vs ZoLa FRESH Zone, Appendix I
PASS  ZL3 1577 Westchester Ave (2037750001): FRESH Zone, Appendix I vs ZoLa FRESH Zone, Appendix I
PASS  ZL3 Revere Ave (Block 5306 Lot 19) (2053060019): FRESH Zone, Lower Density Growth Management Zone, Mandatory Inclusionary Housing Area, Environmental Designation vs ZoLa FRESH Zone, Lower Density Growth Management Zone, Mandatory Inclusionary Housing Area, Environmental Designation
PASS  ZL4 ZFA line printed; 0 named source gap(s)
PASS  ZL5 500 Gerard amendments match ZoLa's dcp_zoning_map_amendments (090303zmx 2009-06-30, 970463zmx, 870498zmx): Adopted zoning map amendments on this lot: LOWER CONCOURSE (ULURP 090303zmx, effective 2009-06-30, 100.0% of lot); HOSTOS COMMUNITY COLLEGE REZONING (ULURP 970463zmx, effective 1997-10-14, 100.0% of l
PASS  ZL5 1720 Boone amendment 100310zmx (2011-10-05) matches ZoLa's table
PASS  ZL5 Limited Height: ZoLa's dcp_limited_height_districts has no polygon in the Bronx (hand query 2026-12-13); the Manhattan check lot 36 E 67 St reads LH-1A there, outside this snapshot
PASS  ZL5 Boone split lot (R7A/R7X in the geodatabase, R7A in MapPLUTO) prints its disagreement
PASS  ZL6 500 Gerard prints its Appendix F determination (IHDA: within Lower Concourse)
PASS  ZL6 Appendix F register bounty/snapshot/appendix_f_register.csv: 453 rows, 0 UNRESOLVED
PASS  ZL7 1720 Boone E-277: hazmat, air and noise NOT SATISFIED; OER Final NOS null; no ACRIS line
FAIL  ZL8 live briefs with an (E): 0; with per-component lines and OER cross-check: 0; undetermined or ACRIS-based: 0
== livemap_test.mjs
FAIL  livemap_test.mjs exited 1: Error: ENOENT: no such file or directory, open '/home/runner/work/signal/signal/bounty/data/briefs/index.json' (no silent failures)
== expansion zoning rule
PASS  X1. expansion zoning rule: every town counted 6+ or 20+ unit capable cites its own code's district, section and official source — 5 towns counted
== input_register.mjs (Job 16)
PASS  R16. input register: every numeric input carries a class, a source and a date; MISSING carries no number; national figures current; LIHTC equity is NYC observed or MISSING — 443 inputs, 0 violations
REGISTER: 53 LOCAL OBSERVED · 313 PUBLISHED TERMS · 52 NIKKO CONVENTION · 25 NATIONAL VERIFIED · 0 MISSING
== letter_gate_test.py
PASS  planted post-letter deed caught (2301 Grand Concourse)  — new deed 2026-06-10 (doc 2026060800646001) GRAND CONCOURSE GROUP LLC → 2301-15 GC OWNER LLC; BERLINER, ERIC; CONCOURSE HEIGHTS HOLDINGS LLC; new DOB filing 2026-08-24: DOB NOW Alteration X01448337-I1 
PASS  unchanged letter returns GO (742 E 214th)
PASS  owner mismatch caught (742 E 214th to prior owner)  — owner mismatch: letter addressed to 'LETTERA, DIANA M', latest ACRIS deed shows 'ABREU, STALIN'
PASS  unchanged letter returns GO (747 E 180th)  — owner of record COSME, GERARDO; COSME, JULIA
PASS  result older than 48 hours reads STALE
PASS  Dec 5-6 run: GO on all except provable changes (each CHANGED names its evidence)  — 19 GO, 0 CHANGED
JOB 5 PASS
== ledger_test.py
PASS  status.csv line 2: 742 East 214th Street -> 2046610051
PASS  status.csv line 3: 1925 Grand Concourse -> 2028080021
PASS  status.csv line 4: 2800 Webster Avenue -> 2032730109
PASS  status.csv line 5: 2917 Bruckner Boulevard -> 2053090050
PASS  status.csv line 6: 2923 Bruckner Boulevard -> 2053090047
PASS  status.csv line 7: 3817 Bailey Avenue -> 2032710079
PASS  status.csv line 8: 288 Walton Avenue -> 2023440017
PASS  status.csv line 9: 2301 Grand Concourse -> 2031640031
PASS  status.csv line 10: 690-698 East 166th Street -> 2026400024
PASS  status.csv line 11: 2116 Crotona Avenue -> 2030960051
PASS  status.csv line 12: 716-722 East 181 Street -> 2030960056
LEDGER KEYS PASS
== finder_test.py
PASS  re-finds >= 90% of open offmarket.csv Bronx targets  — 150/161 = 93.2%; not re-found: 233 East 204 Street 2033110152 R8 K1; 5235 Broadway None None None; 26 Bruckner Boulevard 2023080015 M1-5/R8A O5; 3914 Laconia Avenue 2049000024 R5D B1; 4231 Byron Avenue 2049980089 R5 A1; 845 East 219 Street 2046780016 R5 B3; 4315 Martha Avenue 2033860037 R4A A1; 4306 Vireo Avenue 2033980011 R4A B1; 1454 Needham Avenue 2047250055 R5 B3; 2262 Sedgwick Avenue 2032250062 R5 B2; 3860 Cannon Place 2032630247 R4A A1; excluded as closed/church: 2301 Grand Concourse (SOLD); 716-722 East 181 Street (KILLED); 2116 Crotona Avenue (KILLED); 288 Walton Avenue (KILLED)
PASS  every Bronx listing carries an envelope at intake  — 34 of 34 listings evaluated (19 in qualifying districts); unresolvable rows are named in finder.md
PASS  top-20: no church-held parcel (church lots only if both limbs are cleared)
PASS  top-20: no pure-manufacturing parcel
PASS  top-20: no already-sold parcel (ledger + ACRIS deeds since 2025-12)
JOB 6 PASS
== watcher_test.py
PASS  2301 Grand Concourse June 2026 deed flagged  — 2026-06-10 DEED GRAND CONCOURSE GROUP LLC → 2301-15 GC OWNER LLC; BERLINER, ERIC; CONCOURSE HEIGHTS HOLDINGS LLC (doc 2026060800646001)
PASS  288 Walton deed to WALTON STREET GC DEVELOPMENTS LLC flagged  — 2025-01-06 $1,030,250 → WALTON STREET GC DEVELOPMENTS LLC
PASS  288 Walton development construction-loan recording flagged  — 261 Grand Concourse 2025-08-14 MTGE $20,000,000 (doc 2025081200191004)
JOB 4 REPLAY PASS
== corrections_test.py
PASS  SC1 SC-2026-11-23-intervale-1331: 1 listings row(s), 1 site record(s) carry the correction
== lowdensity_test.py
PASS  LD1 3914 Laconia Ave R5D: standard 23 (want 23), QRS none (want none); n/a (R5D)
PASS  LD2 4231 Byron Ave R5: standard 23 (want 23), QRS 31 (want 31); conditional (GTZ met; frontage unverified)
PASS  LD3 845 E 219th St R5: standard 14 (want 14), QRS 19 (want 19); conditional (GTZ met; frontage unverified)
PASS  LD4 X01497503 (R4A): filed FAR 1.48 vs cap 1.5: within cap; printed as claimed, not verified
PASS  LD4 X01446133 (R5): filed FAR 1.92 vs cap 2: within cap; printed as claimed, not verified
PASS  LD4 X01493821 (R5): filed FAR 1.86 vs cap 2: within cap; printed as claimed, not verified
PASS  LD5 no R5D row carries a QRS uplift (0 found)
PASS  LD6 no assembly-flagged row is letter-ready; 13726 rows print 'assembly-flagged — zoning lot not assembled'
== town_price_test.py
PASS  TP1 Mount Vernon: 121 briefs, all in the firm set, each printing its district basis
PASS  TP2 basis labels as delivered (COUNTY DEPICTION flagged on base districts; ADOPTED LAW on TOD-1/DTOAD/MX-1), none upgraded
PASS  TP3 Mount Vernon: parking in spaces only, no parking dollars (242 parking lines); no inclusionary; in-lieu window printed as a fact
PASS  TP4 MX-1 width convention: 65 parcels carry §267-19.A(10)(g) and a GEOMETRY-MEASURED width; 43 tiered and priced (2158 envelope units), 22 under 45 ft assembly-scale unpriced; 13 near a threshold, 5 irregular
PASS  TP5 residuals as delivered: 6 unassigned edge parcels, DTOAD 40 of 41 (165.70-3123-11 not in the 2021 county data)
PASS  TP6 RMF-SC overlay prints flagged wherever carried (10 briefs)
PASS  TP7 pricing on Nikko's doctrine (Dec 14): offer = ceiling math on every brief (lawful BSF x $120; $125 only with approvals in hand); active asks print their $/BSF against the ceiling (0); recorded sales display-only (38); no PASS/FAIL, TDC or all-in lines; no equalization proxy
PASS  TP7b hard cost $200-250/SF with the $200 floor on every brief; no TDC at the town stage
PASS  TP8 owner filter and condominium set-aside applied (WP 361 briefs)
PASS  TP9 schema conversion (Nikko, Dec 14): White Plains and Mount Vernon briefs and finder rows HELD until Muse verifies and Nikko releases; the Dec 13 release of the prior form stays on record (482 briefs)
PASS  TP10 MX-1 release recorded (32 briefs, 32 rows; HELD under the schema conversion)
PASS  TP11 MVW on the §267-19B code text: only permitted forms per district, both caps printed, tower 15 st / 85% / 130 SF open space (11 tower-governed), MFA 6 st, mixed-use 5 st; 42 briefs
== town_build_test.py
PASS  TB1 every brief sits in a district the town's verified ledger reads and cites (new-rochelle 576, peekskill 12, port-chester 1, yonkers 2857)
PASS  TB2 every envelope line is section-cited to the town's own code
PASS  TB3 Nikko's doctrine (Dec 14): offer = ceiling math on every brief; active asks only (1), recorded sales display-only (230); no PASS/FAIL, TDC or all-in; no equalization
PASS  TB7 existing apartment buildings (class 411) excluded from every town universe (Nikko, Dec 13); excluded count per town: white-plains 169, mount-vernon 79, new-rochelle 915, peekskill 18, port-chester 1, yonkers 1949
PASS  TB4 schema conversion (Nikko, Dec 14): every New Rochelle, Yonkers, Peekskill and Port Chester brief and finder row HELD until Muse verifies and Nikko releases; the Dec 13 release of the prior form stays recorded in town_release.json
PASS  TB5 parking in spaces only (no dollars); inclusionary rule (or its MISSING) printed
PASS  TB6 parcels with no computable envelope are named, not priced: new-rochelle 204, peekskill 137, port-chester 1308, yonkers 2456 (form-based districts await a massing convention)
== yimby_test.py
PASS  YB1 every YIMBY item carries a verification state (32 items)
PASS  YB2 every VERIFIED item shows its DOB NOW / ZAP evidence (11 verified)
PASS  YB3 leads stay leads: no YIMBY item appears in a brief or finder file (0 found)
== expansion_town_test.py
PASS  XT1 ardsley: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 ardsley: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 ardsley: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ardsley: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 ardsley: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 ardsley: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 ardsley: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 ardsley: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 ardsley: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-4 23, RO 6
PASS  XT1 bedford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (129 briefs; districts ['CB', 'NB', 'PB-O', 'PB-R', 'VA'])
PASS  XT2 bedford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (129/129)
PASS  XT3 bedford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bedford: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 bedford: one brief file per finder row and no orphan briefs (129 files, 129 rows)
PASS  XT6 bedford: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 bedford: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 bedford: every parcel in a 6+ district is accounted for: 129 briefs + named set-asides {'public / institutional / exempt': 16, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 301, 'existing apartment buildings (class-411 equivalent)': 12, 'below the minimum lot area for every 6+ form': 12, 'no parcel key on the parcel layer': 2, 'under 6 units as-of-right': 92} = 562 of 562 district parcels; 0 parcels without a district on the layer named
PASS  XT9 bedford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: DH 71
PASS  XT1 briarcliff-manor: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 briarcliff-manor: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 briarcliff-manor: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 briarcliff-manor: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 briarcliff-manor: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 briarcliff-manor: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 briarcliff-manor: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 briarcliff-manor: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 5, 'under 6 units as-of-right': 131} = 136 of 136 district parcels; 0 parcels without a district on the layer named
PASS  XT9 briarcliff-manor: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B 5, RT4B 196, BT 1, EC 1, B1A 23
PASS  XT1 bridgeport: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (7650 briefs; districts ['DX1', 'DX2', 'MX1', 'MX2', 'MXN', 'NX2', 'NX3', 'NX4', 'RX1', 'RX2'])
PASS  XT2 bridgeport: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (7650/7650)
PASS  XT3 bridgeport: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bridgeport: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 543 recorded-sale context lines)
PASS  XT5 bridgeport: one brief file per finder row and no orphan briefs (7650 files, 7650 rows)
PASS  XT6 bridgeport: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 bridgeport: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 bridgeport: every parcel in a 6+ district is accounted for: 7650 briefs + named set-asides {'public / institutional / exempt': 567, 'condominium units / common elements': 166, 'existing apartment buildings (class-411 equivalent)': 685, 'NX1 Row route: street frontage not measured (units MISSING)': 5339, 'no parcel key on the parcel layer': 30, 'under 6 units as-of-right': 316} = 14723 of 14723 district parcels; 13 parcels without a district on the layer named
PASS  XT9 bridgeport: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 bronxville: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (45 briefs; districts ['Business A', 'Business B', 'Residence B', 'Residence C', 'Residence D'])
PASS  XT2 bronxville: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (45/45)
PASS  XT3 bronxville: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bronxville: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 bronxville: one brief file per finder row and no orphan briefs (45 files, 45 rows)
PASS  XT6 bronxville: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 bronxville: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 bronxville: every parcel in a 6+ district is accounted for: 45 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 170, 'public / institutional / exempt': 21, 'under 6 units as-of-right': 32, 'below the minimum lot area for every 6+ form': 370, 'no parcel key on the parcel layer': 2} = 638 of 638 district parcels; 0 parcels without a district on the layer named
PASS  XT9 bronxville: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 cortlandt: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (33 briefs; districts ['DNO', 'MOD'])
PASS  XT2 cortlandt: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (33/33)
PASS  XT3 cortlandt: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 cortlandt: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 cortlandt: one brief file per finder row and no orphan briefs (33 files, 33 rows)
PASS  XT6 cortlandt: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 cortlandt: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 cortlandt: every parcel in a 6+ district is accounted for: 33 briefs + named set-asides {'public / institutional / exempt': 3, 'below the minimum lot area for every 6+ form': 20} = 56 of 56 district parcels; 8 parcels without a district on the layer named
PASS  XT9 cortlandt: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: PVD 59, COND M-1 1
PASS  XT1 croton-on-hudson: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 croton-on-hudson: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 croton-on-hudson: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 croton-on-hudson: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 croton-on-hudson: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 croton-on-hudson: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 croton-on-hudson: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 croton-on-hudson: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {'public / institutional / exempt': 1, 'existing apartment buildings (class-411 equivalent)': 1, 'below the minimum lot area for every 6+ form': 101, 'no parcel key on the parcel layer': 2} = 103 of 103 district parcels; 1 parcels without a district on the layer named
PASS  XT9 croton-on-hudson: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: WDD 455
PASS  XT1 danbury: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (93 briefs; districts ['RH-3', 'RH3', 'RMF-4', 'RMF-6', 'RMF4', 'RR10'])
PASS  XT2 danbury: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (93/93)
PASS  XT3 danbury: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 danbury: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 danbury: one brief file per finder row and no orphan briefs (93 files, 93 rows)
PASS  XT6 danbury: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 danbury: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 danbury: every parcel in a 6+ district is accounted for: 93 briefs + named set-asides {'public / institutional / exempt': 22, 'D-TOD permits apartments with no SF/DU density, 100% coverage and a 65 ft height with no story count (PHD-OZ to 85 ft): yield turns on design, not printable from the code': 1282, 'under 6 units as-of-right': 1467} = 2864 of 2864 district parcels; 429 parcels without a district on the layer named
PASS  XT9 danbury: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: LCI4 34, RA00 2, RA 1, R-0 3, RA-4 2, CG20 673, RA74 1, MURM 5, RA2 1, RMF46 277, RA-2 1, CG-20 16, RM12 1263, R8 1, CN5 46, CL10 91, RA12 2, CA80 91, RM20 1, CA8 26, CA-80 8, RMF1 441, RMF-1 30, RA4 1, RA3 2, CRP 2, RM15 1, CCBD 1, RM8 439, 1L40 1, CLCB 1, RM-8 1, RM16 34, RM4 88, RD 1, RM-1 1, IG 1, CL-20 1, RS 1, CN20 327, RAUO 1
PASS  XT1 darien: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 darien: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 darien: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 darien: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 darien: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 darien: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 darien: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 darien: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 darien: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 dobbs-ferry: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (163 briefs; districts ['B', 'CP', 'DB', 'DG', 'DT', 'MDR-H', 'MF-1', 'MF-2'])
PASS  XT2 dobbs-ferry: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (163/163)
PASS  XT3 dobbs-ferry: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 dobbs-ferry: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 15 recorded-sale context lines)
PASS  XT5 dobbs-ferry: one brief file per finder row and no orphan briefs (163 files, 163 rows)
PASS  XT6 dobbs-ferry: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 dobbs-ferry: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 dobbs-ferry: every parcel in a 6+ district is accounted for: 163 briefs + named set-asides {'public / institutional / exempt': 23, 'existing apartment buildings (class-411 equivalent)': 185, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 26, 'below the minimum lot area for every 6+ form': 128, 'under 6 units as-of-right': 28} = 553 of 553 district parcels; 1 parcels without a district on the layer named
PASS  XT9 dobbs-ferry: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 eastchester: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (23 briefs; districts ['M1500', 'M350', 'M700', 'ORB', 'RTD'])
PASS  XT2 eastchester: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (23/23)
PASS  XT3 eastchester: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 eastchester: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 eastchester: one brief file per finder row and no orphan briefs (23 files, 23 rows)
PASS  XT6 eastchester: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 eastchester: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 eastchester: every parcel in a 6+ district is accounted for: 23 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 117, 'public / institutional / exempt': 3, 'under 6 units as-of-right': 30} = 173 of 173 district parcels; 12 parcels without a district on the layer named
PASS  XT9 eastchester: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: M1 132
NOT YET  XT0 edgewater: rules on file, build waiting on its parcel snapshot (bounty/snapshot/edgewater/parcels.csv)
PASS  XT1 elmsford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (32 briefs; districts ['B', 'R-3'])
PASS  XT2 elmsford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (32/32)
PASS  XT3 elmsford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 elmsford: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 elmsford: one brief file per finder row and no orphan briefs (32 files, 32 rows)
PASS  XT6 elmsford: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 elmsford: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 elmsford: every parcel in a 6+ district is accounted for: 32 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 1, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 4, 'public / institutional / exempt': 4, 'below the minimum lot area for every 6+ form': 92} = 133 of 133 district parcels; 0 parcels without a district on the layer named
PASS  XT9 elmsford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: UNZONED 18
PASS  XT1 fairfield: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 fairfield: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 fairfield: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 fairfield: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 fairfield: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 fairfield: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 fairfield: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 fairfield: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {"CAPPED §6.3.2 conversion: residential by conversion of an existing commercial building that was vacant or under 50% occupied for the prior year; yield is capped by the existing building's floor area, which is not in the parcel record: not printable": 421} = 421 of 421 district parcels; 54 parcels without a district on the layer named
PASS  XT9 fairfield: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: CDBD/A 1, DCD/C 1, C/DCD 1
PASS  XT1 greenburgh: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (30 briefs; districts ['CA', 'M-14', 'M-174', 'M-6'])
PASS  XT2 greenburgh: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (30/30)
PASS  XT3 greenburgh: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 greenburgh: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 1 recorded-sale context lines)
PASS  XT5 greenburgh: one brief file per finder row and no orphan briefs (30 files, 30 rows)
PASS  XT6 greenburgh: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 greenburgh: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 greenburgh: every parcel in a 6+ district is accounted for: 30 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 2091, 'public / institutional / exempt': 12, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 7, 'below the minimum lot area for every 6+ form': 191, 'under 6 units as-of-right': 6} = 2337 of 2337 district parcels; 12 parcels without a district on the layer named
PASS  XT9 greenburgh: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 greenwich: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (285 briefs; districts ['CGB', 'CGBR', 'GB', 'GBO', 'LB', 'LBR-2'])
PASS  XT2 greenwich: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (285/285)
PASS  XT3 greenwich: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 greenwich: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 greenwich: one brief file per finder row and no orphan briefs (285 files, 285 rows)
PASS  XT6 greenwich: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 greenwich: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 greenwich: every parcel in a 6+ district is accounted for: 285 briefs + named set-asides {'nursing-home conversion route only: an existing, vacant nursing home converted by Summary Review; no new-construction yield; site-specific (no nursing home identified on this parcel record)': 11876, 'condominium units / common elements': 6, 'public / institutional / exempt': 30, 'under 6 units as-of-right': 559} = 12756 of 12756 district parcels; 22 parcels without a district on the layer named
PASS  XT9 greenwich: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-PHD-E 9, RA-C4 147, R-C12 6, RA-C2 71, BEX-50 1, RA-CC4 1, RA-CC4-HO 33, RA-C1 26, R-C7 11, R-PHD-SU 8, zz 3, RC-12-HO 3, P 6, RC-7-HO 2, GB-IND-RE 2, R-PR 17, H-1 2, H-2 2, R-C20 6, LBR 1, W 1, RC-20-HO 1
PASS  XT1 harrison: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (32 briefs; districts ['GA', 'MF', 'MFR'])
PASS  XT2 harrison: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (32/32)
PASS  XT3 harrison: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 harrison: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 harrison: one brief file per finder row and no orphan briefs (32 files, 32 rows)
PASS  XT6 harrison: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 harrison: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 harrison: every parcel in a 6+ district is accounted for: 32 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 105, 'public / institutional / exempt': 3, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'under 6 units as-of-right': 4, 'below the minimum lot area for every 6+ form': 13} = 158 of 158 district parcels; 2 parcels without a district on the layer named
PASS  XT9 harrison: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 hastings-on-hudson: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (82 briefs; districts ['CC', 'MR-1.5', 'MR-2.5', 'MR-C', 'MR-O'])
PASS  XT2 hastings-on-hudson: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (82/82)
PASS  XT3 hastings-on-hudson: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 hastings-on-hudson: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 6 recorded-sale context lines)
PASS  XT5 hastings-on-hudson: one brief file per finder row and no orphan briefs (82 files, 82 rows)
PASS  XT6 hastings-on-hudson: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 hastings-on-hudson: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 hastings-on-hudson: every parcel in a 6+ district is accounted for: 82 briefs + named set-asides {'public / institutional / exempt': 14, 'existing apartment buildings (class-411 equivalent)': 223, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 12, 'under 6 units as-of-right': 60, 'below the minimum lot area for every 6+ form': 69} = 460 of 460 district parcels; 3 parcels without a district on the layer named
PASS  XT9 hastings-on-hudson: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 hoboken: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (76 briefs; districts ['C-2', 'R-1', 'R-2', 'R-3'])
PASS  XT2 hoboken: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (76/76)
PASS  XT3 hoboken: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 hoboken: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 hoboken: one brief file per finder row and no orphan briefs (76 files, 76 rows)
PASS  XT6 hoboken: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 hoboken: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 hoboken: every parcel in a 6+ district is accounted for: 76 briefs + named set-asides {'public / institutional / exempt': 90, 'condominium units / common elements': 525, 'existing apartment buildings (class-411 equivalent)': 91, 'under 6 units as-of-right': 1015, 'below the minimum lot area for every 6+ form': 10447} = 12244 of 12244 district parcels; 85 parcels without a district on the layer named
PASS  XT9 hoboken: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-3 1290, RPA 1587, C-1 119, C-4 1, UD 12
PASS  XT1 irvington: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 irvington: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 irvington: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 irvington: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 irvington: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 irvington: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 irvington: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 irvington: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 4, 'below the minimum lot area for every 6+ form': 69} = 73 of 73 district parcels; 1 parcels without a district on the layer named
PASS  XT9 irvington: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B 110, I 8
PASS  XT1 jersey-city: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (495 briefs; districts ['NC-1', 'NC-2', 'R-2', 'R-3', 'RC-1', 'RC-2', 'RC-3', 'WPD'])
PASS  XT2 jersey-city: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (495/495)
PASS  XT3 jersey-city: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 jersey-city: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 jersey-city: one brief file per finder row and no orphan briefs (495 files, 495 rows)
PASS  XT6 jersey-city: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 jersey-city: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 jersey-city: every parcel in a 6+ district is accounted for: 495 briefs + named set-asides {'lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)': 4, 'existing apartment buildings (class-411 equivalent)': 198, 'public / institutional / exempt': 112, 'condominium units / common elements': 1466, 'below the minimum lot area for every 6+ form': 2671, 'no 6+ route on this lot (district rule)': 1517, 'under 6 units as-of-right': 1380} = 7843 of 7843 district parcels; 66 parcels without a district on the layer named
PASS  XT9 jersey-city: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: N.J.S.E.A. 252, Summit Avenue 48, Tonnele Avenue Light Industrial 1, Cambridge North 29, Central Avenue Block 2901 24, 325 Palisade 59, Beacon Avenue 17, Hopkins and Central 3, Hoboken Avenue 6, Jersey Avenue Park 53, Jersey Avenue Light Rail 427, Journal Square 2060 1368, St. John's 843, Jersey Avenue Tenth Street 90, Enos Jones 156, Holland Tunnel 10, Newport 1413, Hackensack River Edge RDP 26, Ninth Street II 62, Ninth Street 132, Hamilton Square 131, Betz Brewery 2, Fayette-Broadway 10, Sixth Street Embankment 13, Grove Street N.D.P. 137, Luis Munoz Marin 16, Block 10102 2, Sip Avenue Gateway 61, Merseles Street 56, Village 209, School #2 32, 8 Erie 32, Henderson Street South 7, 174 Newark Avenue 1, Newark Ave RDP 42, 244 Bay Street 1, Powerhouse 1392, Morgan Grove Marin 25, Laurel Saddlewood 39, Paulus Hook 2, Exchange Place 7, Exchange Place North 477, Harsimus Cove Station 1110, Block 11606 1, Montgomery Street 167, Montgomery Gateway 128, Dixon Crucible 503, Wayne Street 7, Grove and Mercer 29, Majestic Theater 54, Grove Street Station 1, Columbus Corner 5, Block 239 Lot 47 1, Grove Street II 70, Gregory Park 6, Block 13102 3, McGinley Square 42, Armory 1, The Beacon 340, Bates Street 50, Bright and Varick 1, Bright Street RDP 72, Liberty Harbor North 1100, Grand Jersey 45, Majestic Theater II 4, Grand Street 26, Tidewater 413, Colgate 1507, 1 Exchange Place 1, Boland Street RDP 45, Jackson Hill 595, Summit and Fairmount 3, Morris Canal 1394, Lafayette Park 148, Liberty Harbor 110, Marine Industrial 3, Boyd McGuiness Park 7, 23-25 Duncan RDP 25, Western Gateway 5, Communipaw West Community Center 2, Jackson Avenue 87, Green Villa 134, 826 Ocean 1, Canal Crossing 109, Water Street 206, Route 440 - Culver 50, West Side Ave 102, NJCU West Campus 22, Bayfront I 18, Ocean/Bayview 203, Garfield Ave 17, Caven Point 921, Claremont Industrial 21, Turnkey 191, Droyers Point 1420, Chapel Avenue Industrial Park 11, Greenville Industrial 66, Ocean Avenue South 103, Republic Container 118
PASS  XT1 larchmont: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (25 briefs; districts ['MF', 'RB'])
PASS  XT2 larchmont: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (25/25)
PASS  XT3 larchmont: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 larchmont: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 larchmont: one brief file per finder row and no orphan briefs (25 files, 25 rows)
PASS  XT6 larchmont: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 larchmont: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 larchmont: every parcel in a 6+ district is accounted for: 25 briefs + named set-asides {'public / institutional / exempt': 5, 'existing apartment buildings (class-411 equivalent)': 4, 'under 6 units as-of-right': 76} = 110 of 110 district parcels; 5 parcels without a district on the layer named
PASS  XT9 larchmont: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: RC 103
PASS  XT1 mamaroneck: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (28 briefs; districts ['MMT:B-R', 'MMT:R-TA', 'MMV:RM-2', 'MMV:RM-3'])
PASS  XT2 mamaroneck: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (28/28)
PASS  XT3 mamaroneck: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mamaroneck: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 mamaroneck: one brief file per finder row and no orphan briefs (28 files, 28 rows)
PASS  XT6 mamaroneck: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 mamaroneck: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 mamaroneck: every parcel in a 6+ district is accounted for: 28 briefs + named set-asides {'public / institutional / exempt': 4, 'existing apartment buildings (class-411 equivalent)': 71, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 7, 'below the minimum lot area for every 6+ form': 186, 'under 6 units as-of-right': 463} = 759 of 759 district parcels; 18 parcels without a district on the layer named
PASS  XT9 mamaroneck: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: MMV:PB 8, MMV:RM-1/P 2, MMV:R-4F/P 12, MMV:RM-SC 1
PASS  XT1 montclair: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (80 briefs; districts ['C-1', 'C-3', 'N-C', 'OR-3', 'OR-4', 'R-3'])
PASS  XT2 montclair: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (80/80)
PASS  XT3 montclair: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 montclair: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 montclair: one brief file per finder row and no orphan briefs (80 files, 80 rows)
PASS  XT6 montclair: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 montclair: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 montclair: every parcel in a 6+ district is accounted for: 80 briefs + named set-asides {'condominium units / common elements': 625, 'existing apartment buildings (class-411 equivalent)': 27, 'public / institutional / exempt': 35, 'under 6 units as-of-right': 42, 'below the minimum lot area for every 6+ form': 944} = 1753 of 1753 district parcels; 11 parcels without a district on the layer named
PASS  XT9 montclair: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-A 174, C-2 78
PASS  XT1 mount-kisco: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (16 briefs; districts ['CN', 'RM-10', 'RM-12', 'RM-29'])
PASS  XT2 mount-kisco: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (16/16)
PASS  XT3 mount-kisco: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mount-kisco: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 mount-kisco: one brief file per finder row and no orphan briefs (16 files, 16 rows)
PASS  XT6 mount-kisco: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 mount-kisco: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 mount-kisco: every parcel in a 6+ district is accounted for: 16 briefs + named set-asides {'no parcel key on the parcel layer': 9, 'existing apartment buildings (class-411 equivalent)': 16, 'public / institutional / exempt': 2, 'below the minimum lot area for every 6+ form': 676, 'under 6 units as-of-right': 8} = 718 of 718 district parcels; 4 parcels without a district on the layer named
PASS  XT9 mount-kisco: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 mount-pleasant: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 mount-pleasant: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 mount-pleasant: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mount-pleasant: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 mount-pleasant: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 mount-pleasant: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 mount-pleasant: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 mount-pleasant: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {'no parcel key on the parcel layer': 1, 'below the minimum lot area for every 6+ form': 190} = 190 of 190 district parcels; 2 parcels without a district on the layer named
PASS  XT9 mount-pleasant: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-GC 60, PRDH-T1 57
PASS  XT1 new-canaan: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (62 briefs; districts ['BUSA', 'BUSB', 'BUSC'])
PASS  XT2 new-canaan: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (62/62)
PASS  XT3 new-canaan: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 new-canaan: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 new-canaan: one brief file per finder row and no orphan briefs (62 files, 62 rows)
PASS  XT6 new-canaan: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 new-canaan: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 new-canaan: every parcel in a 6+ district is accounted for: 62 briefs + named set-asides {'CAPPED Retail Zone: mixed-use units have no density or FAR in the code; middle housing is capped at 9 units per property (units 750 SF or less) but coverage runs on the §3.5.D sliding table, not modeled: not printable': 91, 'public / institutional / exempt': 6, 'under 6 units as-of-right': 54} = 213 of 213 district parcels; 112 parcels without a district on the layer named
PASS  XT9 new-canaan: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: 600 412, 900 432, 730 48, 500 9, 700 23, 300 8, B-RE 1, 950 2, 850 8
PASS  XT1 new-castle: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['MFR-M'])
PASS  XT2 new-castle: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 new-castle: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 new-castle: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 new-castle: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 new-castle: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 new-castle: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 new-castle: every parcel in a 6+ district is accounted for: 4 briefs + named set-asides {'B-R apartments only in buildings also used for nonresidential purposes, each unit 300 to 1,000 SF and no more than 30% of the building (H(6)(b)); no per-unit density and no coverage cap in the code, so yield turns on yards and parking not modeled here: not printable': 116, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 144, 'below the minimum lot area for every 6+ form': 38} = 302 of 302 district parcels; 2 parcels without a district on the layer named
PASS  XT9 new-castle: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B-RP 45, B-D 5, MFR-M/I-P 87
PASS  XT1 newark: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (1727 briefs; districts ['C-1', 'C-2', 'C-3', 'INST', 'MX-1', 'MX-2', 'MX-3', 'R-4', 'R-5', 'R-6'])
PASS  XT2 newark: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (1727/1727)
PASS  XT3 newark: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 newark: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 newark: one brief file per finder row and no orphan briefs (1727 files, 1727 rows)
PASS  XT6 newark: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 newark: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 newark: every parcel in a 6+ district is accounted for: 1727 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 288, 'lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)': 16, 'public / institutional / exempt': 433, 'below the minimum lot area for every 6+ form': 4161} = 6625 of 6625 district parcels; 65 parcels without a district on the layer named
PASS  XT9 newark: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-3 12329
PASS  XT1 north-castle: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (8 briefs; districts ['CB-A', 'R-MF', 'R-MF-SS'])
PASS  XT2 north-castle: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (8/8)
PASS  XT3 north-castle: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 north-castle: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 north-castle: one brief file per finder row and no orphan briefs (8 files, 8 rows)
PASS  XT6 north-castle: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 north-castle: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 north-castle: every parcel in a 6+ district is accounted for: 8 briefs + named set-asides {'public / institutional / exempt': 2, 'no parcel key on the parcel layer': 1, 'under 6 units as-of-right': 233, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 10} = 253 of 253 district parcels; 9 parcels without a district on the layer named
PASS  XT9 north-castle: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 norwalk: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (161 briefs; districts ['CD-3', 'CD-3C', 'CD-3W', 'CD-4', 'CD-4W'])
PASS  XT2 norwalk: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (161/161)
PASS  XT3 norwalk: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 norwalk: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 7 recorded-sale context lines)
PASS  XT5 norwalk: one brief file per finder row and no orphan briefs (161 files, 161 rows)
PASS  XT6 norwalk: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 norwalk: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 norwalk: every parcel in a 6+ district is accounted for: 161 briefs + named set-asides {'public / institutional / exempt': 35, 'no parcel key on the parcel layer': 2378, 'condominium units / common elements': 43, 'existing apartment buildings (class-411 equivalent)': 60, 'under 6 units as-of-right': 103} = 402 of 402 district parcels; 93 parcels without a district on the layer named
PASS  XT9 norwalk: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 ossining: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (22 briefs; districts ['OST:GB', 'OST:MF', 'OST:N-C', 'OSV:MF-2'])
PASS  XT2 ossining: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (22/22)
PASS  XT3 ossining: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ossining: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 1 recorded-sale context lines)
PASS  XT5 ossining: one brief file per finder row and no orphan briefs (22 files, 22 rows)
PASS  XT6 ossining: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 ossining: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 ossining: every parcel in a 6+ district is accounted for: 22 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 23, 'public / institutional / exempt': 2, 'below the minimum lot area for every 6+ form': 673, 'under 6 units as-of-right': 23} = 743 of 743 district parcels; 2 parcels without a district on the layer named
PASS  XT9 ossining: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: OSV:NC-2 95, OSV:NC-1 48, OSV:CDD 26, OSV:PW-a 7, OSV:PW-b 45, OSV:VC 234, OSV:SP-n 33, OSV:PW-c 30, OSV:IR 9, OSV:P-O 60, OST:O-RM 7
PASS  XT1 pelham: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (32 briefs; districts ['Bus-1', 'Bus-2', 'Res M', 'Res M-1'])
PASS  XT2 pelham: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (32/32)
PASS  XT3 pelham: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 pelham: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 pelham: one brief file per finder row and no orphan briefs (32 files, 32 rows)
PASS  XT6 pelham: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 pelham: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 pelham: every parcel in a 6+ district is accounted for: 32 briefs + named set-asides {'public / institutional / exempt': 6, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 70, 'existing apartment buildings (class-411 equivalent)': 7, 'under 6 units as-of-right': 15, 'below the minimum lot area for every 6+ form': 60} = 190 of 190 district parcels; 0 parcels without a district on the layer named
PASS  XT9 pelham: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 pleasantville: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (64 briefs; districts ['A-1'])
PASS  XT2 pleasantville: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (64/64)
PASS  XT3 pleasantville: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 pleasantville: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 pleasantville: one brief file per finder row and no orphan briefs (64 files, 64 rows)
PASS  XT6 pleasantville: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 pleasantville: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 pleasantville: every parcel in a 6+ district is accounted for: 64 briefs + named set-asides {'Schedule II / VII density and bulk cells UNREAD (G-4): multiple dwellings of 4+ units permitted, yield not printable': 115, 'no parcel key on the parcel layer': 4, 'existing apartment buildings (class-411 equivalent)': 6, 'public / institutional / exempt': 15, 'under 6 units as-of-right': 26, 'below the minimum lot area for every 6+ form': 60} = 286 of 286 district parcels; 0 parcels without a district on the layer named
PASS  XT9 pleasantville: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-O 74, R-PO 23, RO-2 32
PASS  XT1 ridgefield: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 ridgefield: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 ridgefield: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ridgefield: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 ridgefield: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 ridgefield: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 ridgefield: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 ridgefield: every parcel in a 6+ district is accounted for: 0 briefs + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 ridgefield: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 rye: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (21 briefs; districts ['B-2', 'RA-1', 'RA-2', 'RA-3', 'RA-4'])
PASS  XT2 rye: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (21/21)
PASS  XT3 rye: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 rye: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 rye: one brief file per finder row and no orphan briefs (21 files, 21 rows)
PASS  XT6 rye: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 rye: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 rye: every parcel in a 6+ district is accounted for: 21 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 55, 'public / institutional / exempt': 6, 'under 6 units as-of-right': 425} = 507 of 507 district parcels; 12 parcels without a district on the layer named
PASS  XT9 rye: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B-1 164, RA-5 2, RFWP 23
PASS  XT1 scarsdale: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (17 briefs; districts ['Business A', 'PUD-1.0', 'VCO-2.0', 'VCR-2.0'])
PASS  XT2 scarsdale: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (17/17)
PASS  XT3 scarsdale: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 scarsdale: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 scarsdale: one brief file per finder row and no orphan briefs (17 files, 17 rows)
PASS  XT6 scarsdale: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 scarsdale: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 scarsdale: every parcel in a 6+ district is accounted for: 17 briefs + named set-asides {'public / institutional / exempt': 7, 'under 6 units as-of-right': 82} = 106 of 106 district parcels; 25 parcels without a district on the layer named
PASS  XT9 scarsdale: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B-P 2, Bus C 1, Residence C 2, VCO-0.8 12
PASS  XT1 sleepy-hollow: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (94 briefs; districts ['C-2', 'R-5'])
PASS  XT2 sleepy-hollow: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (94/94)
PASS  XT3 sleepy-hollow: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 sleepy-hollow: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 sleepy-hollow: one brief file per finder row and no orphan briefs (94 files, 94 rows)
PASS  XT6 sleepy-hollow: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 sleepy-hollow: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 sleepy-hollow: every parcel in a 6+ district is accounted for: 94 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 38, 'public / institutional / exempt': 14, 'no parcel key on the parcel layer': 3, 'under 6 units as-of-right': 440, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 2} = 588 of 588 district parcels; 2 parcels without a district on the layer named
PASS  XT9 sleepy-hollow: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-1 50, UNZONED 7, W 1
PASS  XT1 somers: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (2 briefs; districts ['PH'])
PASS  XT2 somers: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (2/2)
PASS  XT3 somers: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 somers: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 somers: one brief file per finder row and no orphan briefs (2 files, 2 rows)
PASS  XT6 somers: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 somers: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 somers: every parcel in a 6+ district is accounted for: 2 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 4, 'public / institutional / exempt': 1, 'under 6 units as-of-right': 6} = 13 of 13 district parcels; 4 parcels without a district on the layer named
PASS  XT9 somers: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: NS 67, BC 10, CS 10, MFR-H 122
PASS  XT1 stamford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (353 briefs; districts ['C-B', 'C-C', 'C-I', 'C-L', 'C-N', 'NX-D', 'R-5', 'R-H', 'R-HD', 'R-MF', 'RM-1', 'TCD-D'])
PASS  XT2 stamford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (353/353)
PASS  XT3 stamford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 stamford: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 7 recorded-sale context lines)
PASS  XT5 stamford: one brief file per finder row and no orphan briefs (353 files, 353 rows)
PASS  XT6 stamford: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 stamford: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 stamford: every parcel in a 6+ district is accounted for: 353 briefs + named set-asides {'public / institutional / exempt': 84, 'condominium units / common elements': 149, 'existing apartment buildings (class-411 equivalent)': 97, 'under 6 units as-of-right': 1334, 'below the minimum lot area for every 6+ form': 2108} = 4125 of 4125 district parcels; 183 parcels without a district on the layer named
PASS  XT9 stamford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: MZN 227, CD 11, VC 199, ML 108, HTD 10, BD 5, MXD 28, PD 5, CG 55, MRD 5, MD 4, HCDD 2, CCN 1, CWD 16, SRDN 1, CL/MG 1, SRDS 11, DWD 5
PASS  XT1 tarrytown: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['M-1', 'M-2'])
PASS  XT2 tarrytown: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 tarrytown: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 tarrytown: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 tarrytown: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 tarrytown: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 tarrytown: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 tarrytown: every parcel in a 6+ district is accounted for: 4 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 368, 'public / institutional / exempt': 4, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'under 6 units as-of-right': 293} = 670 of 670 district parcels; 14 parcels without a district on the layer named
PASS  XT9 tarrytown: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: RR 159, GB 55, WGBD 246, ID 15
PASS  XT1 tuckahoe: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['AP 3'])
PASS  XT2 tuckahoe: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 tuckahoe: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 tuckahoe: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 tuckahoe: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 tuckahoe: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 tuckahoe: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 tuckahoe: every parcel in a 6+ district is accounted for: 4 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 506, 'public / institutional / exempt': 3, 'below the minimum lot area for every 6+ form': 84} = 597 of 597 district parcels; 0 parcels without a district on the layer named
PASS  XT9 tuckahoe: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: UNZONED 8
PASS  XT1 westport: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (182 briefs; districts ['BCD', 'BCD/H', 'BPD', 'CPD', 'DD2', 'DDD2', 'DDD4', 'GBD', 'GBD/S', 'HSD', 'RBD', 'RORD1', 'RORD2', 'RORD3', 'RPOD'])
PASS  XT2 westport: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (182/182)
PASS  XT3 westport: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 westport: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 westport: one brief file per finder row and no orphan briefs (182 files, 182 rows)
PASS  XT6 westport: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 westport: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 westport: every parcel in a 6+ district is accounted for: 182 briefs + named set-asides {'public / institutional / exempt': 11, 'condominium units / common elements': 9, 'existing apartment buildings (class-411 equivalent)': 6, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 4, 'under 6 units as-of-right': 165} = 377 of 377 district parcels; 553 parcels without a district on the layer named
PASS  XT9 westport: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: AAA_A 20, AA_A 74, GBD/A 51, BPD/A 11, B_A 3, PRD_AAA 1, B_AA 5, RORD2_A 3, AGBDIHZ 1, AAA_AA 8, RBD_A 4, A/GBDIHZ 2, GBD_AA 2, DDD2_A 1, GBD_RBD 2, GBD_A_B 1, HSD_A 1, CPD_AA 1
PASS  XT1 yorktown: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (10 briefs; districts ['R-3'])
PASS  XT2 yorktown: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (10/10)
PASS  XT3 yorktown: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 yorktown: offer = ceiling math (BSF x $120; $125 only with approvals in hand) on every row; active asks only, with $/BSF against the ceiling; recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 yorktown: one brief file per finder row and no orphan briefs (10 files, 10 rows)
PASS  XT6 yorktown: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input (0 defective)
PASS  XT7 yorktown: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 yorktown: every parcel in a 6+ district is accounted for: 10 briefs + named set-asides {'existing apartment buildings (class-411 equivalent)': 695, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'public / institutional / exempt': 3, 'under 6 units as-of-right': 55} = 764 of 764 district parcels; 1 parcels without a district on the layer named
PASS  XT9 yorktown: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: T 2, CR 5, RSP-1 1013, C-2R 87
== ui_test.py
FAIL  ui_test.py exited 1:     raise CalledProcessError(retcode, process.args, (no silent failures)
== finder_helper_test.py
PASS  FH1 address search: '8 First Ave', the roll form '8 FIRST AV ,S' and '8 First Ave Mount Vernon' each open the 8 First Ave lot page (3/3); '1720 boone avenue bronx' opens the Boone lot
PASS  FH2 name search is word-order tolerant ('Marsha Jackson' finds 'JACKSON, MARSHA'), and 3914 Laconia Ave returns its tracked-not-briefed Bronx finder rows
PASS  FH3 127 Downing St (listing no longer active) opens off-market with its offer at the ceiling math and no ask: an inactive ask comes off (Nikko, Dec 14); it is not among 'passing sites in Yonkers'
PASS  FH4 the not-found answer names exactly what was searched; town cards read 'sites' with the priced count beside it; no page errors (0)
PASS  FH5 an expansion-town address (15 Olean St, Norwalk) loads the town shards on demand and opens its HELD lot page
PASS  FH6 a town carried as a verified negative answers for every parcel: '92 Half Mile Road Darien' opens its parcel page with the town-wide answer, basis and verification (got #ans-1: '92 HALF MILE ROAD\n\nDarien · parcel 02-024-00\n\nAnswer\nTOWN-WIDE: zero as-of-right 6+ routes (verified negative)\nWhy\nevery')
== schema_test.py
PASS  TS1 every built finder row passes the closed town-stage schema (16012 rows, 49 towns; failing: [])
PASS  TS2 every built brief passes the text rules: ceiling line, $200-250 band, named open items, no rent / tax / NOI / debt input (16012 briefs; failing: [])
PASS  TS3 rule 1: a price basis outside LIVE ASK / BROKER-CONFIRMED / NO ACTUAL PRICE is rejected (a recorded sale is not a basis) (negative test: 4/4 seeded violations rejected)
PASS  TS4 rule 2: off-market carries no price input; a recorded sale is display-only, with no $/BSF, comparison or verdict; the offer is the ceiling (negative test: 8/8 seeded violations rejected)
PASS  TS5 rule 2: the ceiling is BSF x $120, and $125 only with approvals in hand (negative test: 3/3 seeded violations rejected)
PASS  TS6 rule 3: hard cost outside $200-250/SF cannot be emitted (negative test: 4/4 seeded violations rejected)
PASS  TS7 rule 4: no rent, tax, NOI or debt field or input at the town stage (negative test: 5/5 seeded violations rejected)
PASS  TS8 rule 5: a missing input is a named open item, never a blank, template, average or proxy (negative test: 5/5 seeded violations rejected)
PASS  TS9 rule 6: both town builds (expansion_town.py and the six towns' town_price.py) construct every price through town_schema.price_fields and validates every row and brief before writing it (one violation stops the build); the Finder build refuses to publish over any acceptance FAIL
PASS  TS10 a brief's ceiling and offer are identical with and without its recorded sale: price_fields takes no recorded-sale input (['bsf', 'ask', 'basis', 'approved']); recomputed without the sale on all 893 briefs that carry one, 0 differ []
PASS  TS11 fail-closed publishing: ui/publish_gate.py passes only a committed acceptance run with 0 FAIL and no uncommitted rule or engine change; seeded with one FAIL it blocks and names the failing check
== legit_audit.py
FAIL  legit_audit.py exited 1:     raise CalledProcessError(retcode, process.args, (no silent failures)
```

## Aggregate

TOTAL: 532 PASS / 14 FAIL (counted from the lines above; code ab58549be, clean committed tree for engine, envelope and rules at run start)
