# BOUNTY acceptance run: one vintage

## Input changes since last run (full_run)

Last run: 2026-12-27T17:29:17Z at code dcde8c38f6. Inputs watched: 859 files under bounty/inbox, bounty/snapshot/bx, bounty/snapshot/manifest.json, bounty/data/finder_candidates.csv, bounty/data/offmarket/promote.txt, bounty/data/offmarket/index.csv, bounty/data/watch_flags.json, bounty/rules.
Threshold for a resize line: more than 1% in bytes.

- ADDED bounty/inbox/records/audit-fixes-2026-12-31.md (20,910 bytes)
- RESIZED bounty/inbox/comps.csv: 7,470 bytes, 36 rows -> 8,764 bytes, 43 rows
- RESIZED bounty/inbox/evaluated.csv: 738,283 bytes, 672 rows -> 857,389 bytes, 776 rows
- RESIZED bounty/inbox/listings.csv: 63,497 bytes, 92 rows -> 65,600 bytes, 93 rows
- RESIZED bounty/inbox/offmarket.csv: 446,137 bytes, 346 rows -> 517,672 bytes, 389 rows
- RESIZED bounty/inbox/pipeline.csv: 13,726 bytes, 40 rows -> 14,089 bytes, 41 rows
- RESIZED bounty/inbox/precedents.csv: 21,326 bytes, 46 rows -> 104,583 bytes, 222 rows
- RESIZED bounty/inbox/records/wave2-rules-applied-2026-12-26.md: 38,181 bytes -> 39,980 bytes
- RESIZED bounty/inbox/rules.csv: 478,057 bytes, 228 rows -> 1,599,990 bytes, 1,089 rows
- RESIZED bounty/inbox/screen.csv: 48,653 bytes, 52 rows -> 48,047 bytes, 51 rows
- RESIZED bounty/inbox/work_queue.csv: 25,925 bytes, 25 rows -> 129,719 bytes, 227 rows
- RESIZED bounty/inbox/zoning.csv: 641,440 bytes, 122 rows -> 673,433 bytes, 130 rows
- RESIZED bounty/rules/input_reasons.json: 12,088 bytes, 2 keys -> 14,044 bytes, 2 keys

## Input-size guard (full_run)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

- bounty/inbox/evaluated.csv: 672 -> 776 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/precedents.csv: 46 -> 222 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/rules.csv: 228 -> 1,089 rows; append-only log (growth expected; a shrink still stops the job)
- bounty/inbox/work_queue.csv: 25 -> 227 rows; named reason (Claude, recording Nikko's Dec 31 audit fixes, 2026-12-31): work queue 2026-12-30/31: Muse's recheck, broker-sweep, audit and supervisor waves (commits 2d5e1923, bc04c4bd, caaa54a2, fc784c48, b381e5ce) took the queue from 25 to 159 rows, then the Dec 31 audit filed 68 re-check items from the integrity report (stale listings, unverified Bronx comps, the 4638 White Plains Rd alias BBL); open work added on purpose, not a runaway fetch. Matches only 227 rows; once a run succeeds the guard pins this as the new baseline
PASS: 201 inputs within the rule

Started 2027-01-01T01:32:41Z · finished 2027-01-01T01:33:45Z · code 75378d1464

coverage table: 58 programs (10 PRICED, 19 STRUCTURE-ONLY, 25 FLAGGED, 4 MISSING) -> /home/runner/work/signal/signal/bounty/data/program_coverage.md

Inputs (sha256, first 12):
- bounty/inbox/rent_schedule.csv 833b1d68599b
- bounty/inbox/market_rents.csv d1c73b620e2f
- bounty/inbox/deal_inputs.csv ae2c2ea3a38d
- bounty/inbox/status.csv 6b9acd5fc635
- bounty/inbox/letters_log.csv ab7434efdb74
- bounty/engine/brief_config.json 12a14c1546de
- bounty/engine/cost_params.json 4bac20284083
- bounty/engine/subsidy_params.json 7aacd4fde004
- bounty/snapshot/manifest.json 7d06686d64c7

Briefs coverage (finder, 13,016 candidate lot sets): 31 of 31 lot sets with a real price inside the $150 screen / track line carry a live brief. 0 lot sets pass on the DOF proxy: 0 carry a live brief + 0 an off-market brief = 0 (0 without). The off-market index holds 12,852 rows (12852 not in the current finder).
Brief count reconciliation: 164 brief files = 164 briefs.csv rows = 159 with a verdict (20 PURSUE, 7 IN-SCREEN, 14 OVER-SCREEN, 16 PASS) + 5 without (KILLED, CHURCH-HELD, SOLD, CHURCH-HELD, CHURCH-HELD). The portfolio lists 163 live briefs: all but the 1 KILLED.

Briefs generated in this run: 164 (finder top 20 + every brief key on record + the Job 9 acceptance cases), all at 2027-01-01 01:33 UTC

```
== brief_test.mjs
PASS  1. Inwood 76,430 SF std / 91,411 MIH-UAP / 96 units @795  — 76430 / 91411 / 96
PASS  1. Inwood letter: built, not mailed, $4,127,220 financed  — Letter INW-01 2026-12-05: built_not_mailed · $4,127,220 financed · diligence 45 days · to 1343 Partners LLC
PASS  1. Inwood E-442 named as a blocker covered by the 45-day diligence  — (E) designation E-442: hazmat / noise / air testing before permits (covered by the 45-day diligence period in the letter terms)
PASS  2. E 169th 30,240 SF / 38 units on the standard wide-street tier  — standard · wide-street row (ZR §23-22 fn
PASS  2. E 169th two lines: ceiling (max) $3,780,000 at $125/BSF with the standard ceiling $3,628,800; opening offer $2,419,200-$3,024,000 ($80-$100/BSF)  — $3,780,000 / $3,628,800 / $2,419,200-$3,024,000
PASS  2. E 169th: the $1,365,336 letter is Nikko's offer, printed as a reference line only; no price basis, no screen (Nikko's LA4 ruling, Dec 13)  — NO ACTUAL PRICE
PASS  3. 742 E 214th NOT SOLD / live candidate, owner Stalin Abreu, $98.00/BSF at $980,000, ~12 units  — NOT SOLD · ABREU, STALIN · $98/BSF · 12 units
PASS  4. Poplar traps $201,600 at $200 and $405,037 at $225  — $201,600 / $405,037
PASS  4. Poplar recycle +$5,302 at $175 (solver check only; restated by Muse 2026-12-06, vacancy on all income)  — clears by $5,302
PASS  4. Poplar break-even inside $173-180  — $175.61
PASS  4. Poplar Route 2 max $680,000 @200 / $480,000 @225  — $680,000 (binds (b) equity in <= 30%) / $480,000 (binds (b) equity in <= 30%)
PASS  4. Belmont Route 2 max $900,000 / $665,000 / $430,000 @175/200/225  — $900,000 / $665,000 / $430,000
PASS  4. Belmont recycle traps $435,909 @200  — $435,909
PASS  4. Morris Route 2 max $645,000 per lot @175  — $645,000 (binds (b) equity in <= 30%)
PASS  5. cold brief, finder #1 980 SOUTHERN BOULEVARD: every field populated or MISSING with its blocker  — NO ACTUAL PRICE · break-even $196.33
PASS  6. church-held short-circuit 2032710079  — buildability not verified; availability not verified (status UNDER CONTRACT: not available)
PASS  6. church-held short-circuit 2026400024+2026400027  — buildability not verified (landmark / historic district: Morris High School Historic District); availability not verified
PASS  7. dead-lot short-circuit 2023440017 (KILLED)  — KILLED
PASS  7. dead-lot short-circuit 2031640031 (SOLD)  — SOLD
JOB 8 ACCEPTANCE PASS
== job9_test.mjs
PASS  0. params 485x carries a source  — NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485
PASS  0. params uap carries a source  — NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HP
PASS  0. params mih carries a source  — NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 202
PASS  0. params lihtc_4pct carries a source  — IRC §42(b)(3) (4% floor, Consolidated Appropriations Act 2021); IRC §4
PASS  0. params lihtc_9pct carries a source  — IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS
PASS  0. params pbv carries a source  — HPD PBV RFP page https://www.nyc.gov/site/hpd/services-and-information
PASS  0. params fha221d4 carries a source  — HUD Mortgagee Letter 2026-01 (hud.gov hudclips 2026-01hsgml.pdf); HUD 
PASS  0. params lihtc_equity carries a source  — NYC observed: Walker & Dunlop closed-deal notice Dec 2, 2025 (Melrose 
PASS  0. params hcr_9pct_2026 carries a source  — HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12
PASS  0. params htf carries a source  — HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12
PASS  0. params cif carries a source  — HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-
PASS  0. params nys_home carries a source  — HCR: https://hcr.ny.gov/2026-hcr-home-term-sheet (pulled 2026-12-06; v
PASS  0. params haf carries a source  — HCR / HFA (administered by HCR; applications through awarded lenders):
PASS  0. params ahp carries a source  — FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 
PASS  0. params hdc_nc carries a source  — HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-t
PASS  0. params nyserda_hp carries a source  — NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-N
PASS  0. params fha_rate_indication carries a source  — HUD / FHA (lender-quoted): https://hudmultifamily.loan/ (pulled 2026-1
PASS  0. params ncf carries a source  — HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets
PASS  0. params ncp_size_check carries a source  — https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.p
PASS  0. params ella_2019_page carries a source  — https://shnny.org/fundingguide/extremely-low-and-low-income-affordabil
PASS  0. params dated_sheets carries a source  — HPD term sheets on nyc.gov (ELLA and Mix & Match updated 3.10.2020; NC
PASS  0. params qap_2026 carries a source  — HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/p
PASS  0. params sara carries a source  — HPD SARA term sheet July 2025: https://www.nyc.gov/assets/hpd/download
PASS  0. params shlp carries a source  — HPD SHLP term sheet July 2025: https://www.nyc.gov/assets/hpd/download
PASS  0. params nycaf carries a source  — NYCAF Vacant Property Loan Term Sheet updated Jan 14, 2026; HDC memo S
PASS  0. params wage_485x carries a source  — HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/
PASS  0. params developer_fee carries a source  — HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF J
PASS  0. params bcp_treatment carries a source  — HPD NCF / HDC NC sheets (Muse read 2026-12-08)
PASS  0. params ih_studio_rents carries a source  — https://www.nyc.gov/site/hpd/services-and-information/inclusionary-hou
PASS  0. params federal_entitlements_nyc_2026 carries a source  — NYC 2026-2030 Consolidated Plan / 2026 Annual Action Plan (June 25, 20
PASS  0. 485-x wage floor rate escalated to 2026-12-07: $40 x 1.025^2 = $42.025
PASS  1. 1720 Boone: 485-x-only and UAP+485-x stacks price; UAP applies the 20%-at-40% deep band (AFA 10,000 SF+)
PASS  1. 1720 Boone: LIHTC stacks list blockers and do not price (no 4% HPD line under 120 units; equity price MISSING)
PASS  1. 1720 Boone: route verdict names the best stack in one line  — SUBSIDY ROUTE (Job 9): BEST: UAP + 485-x (affordable tier): recycles up to $217.16/SF, trapped none at $200; it carries the most hard cost o
PASS  2. 860-870 E 147th: MIH mandatory (Options 1 and 3), no standard-tier-only stack
PASS  2. 860-870 E 147th: 108 units trips the 485-x wage floor (cost MISSING, does not price); the 99-unit variant prices and names the trade-off
PASS  2. 860-870 E 147th: verdict names the best stack and says whether it clears  — SUBSIDY ROUTE (Job 9): BEST: MIH Option 1 + 485-x (MIH tier), built to 99 units: recycles up to $208.19/SF, trapped none at $200; it carries the most hard cost 
PASS  3. 1074 University (B1 485-x case): 485-x Option B prices at 20% / avg 80% AMI from the HPD AMR table (verified lot 2,361 SF, Dec 17: 12 standard-tier units: 8,122 / 680 = 11.94, rounds up per ZR §23-52)
PASS  3. 1074 University: the verdict names the best priced stack (verified lot: UAP + 485-x on the affordable tier; none clears the $200 floor at 17 units)
JOB 9 PART B ACCEPTANCE PASS
== job10_test.mjs
PASS  1. 771 E 182: offer-letter basis retired (Nikko LA4, Dec 13); economics run at the $125/BSF ceiling (max) as a max-payable test (two lines, Dec 18): recycle break-even 181.41/SF (was $255.69 on the letter price); no verdict  — $181.41
PASS  1. 771 E 182 requirement block: 46 required on the verified tax-map lot (31,158 SF, Muse Dec 17; was 44 on the MapPLUTO lot), fit at grade and shortfall stated  — BINDS: 46 spaces required on the standard tier (+0 on affordable-tier units at 0%) · 20 fit at grade (open lot 6,232 SF 
PASS  1. 771 E 182 verdict line carries the parking qualifier in-line (46 required on the verified lot)
PASS  1. 771 E 182 no parking cost in uses (no Nikko figure)
PASS  2. 1337 Inwood: offer-letter basis retired (Nikko LA4, Dec 13); economics at the $125/BSF ceiling (max): recycle break-even 148.64/SF (was $216.04 on the letter price); no verdict  — $148.64
PASS  2. 1337 Inwood E-442 flagged with its requirements and OER fees
PASS  2. 1337 Inwood remediation range: high-end math or MISSING (no figure invented)
PASS  3. Poplar: offer-letter basis retired (Nikko LA4, Dec 13); economics at the $125/BSF ceiling (max): recycle break-even 125.18/SF (was $192.58 on the letter price); no verdict  — $125.18
PASS  3. Poplar stress band printed (a / b / c) with the floor test  — perm $102.09, cap $117.51, both $102.09
PASS  3. Poplar STRESS-FRAGILE only when the base clears $200 and (c) breaks it (base now below the floor: not fragile, BELOW BUILD FLOOR)
PASS  4. terms template reads 'cash terms at or under $2,000,000, financed above'
PASS  6. 10460 1BR cell flagged MISSING: 771 E 182 1BR rests on the payment standard
PASS  6. 10460 studio market-capped at $2,525
PASS  6. 10457 corrected medians used (studio $2,497 INVERTED-FLAGGED, 1BR $2,175, 2BR $2,808)
JOB 10 ACCEPTANCE PASS (parts 1-3 and the template fix; part 4 pack template, part 6 market check live on market_rents.csv)
== job11_test.mjs
PASS  0. family A: every program on Muse's list is on the coverage table
PASS  0. family B: every program on Muse's list is on the coverage table
PASS  0. family C: every program on Muse's list is on the coverage table
PASS  0. family D: every program on Muse's list is on the coverage table
PASS  0. family E: every program on Muse's list is on the coverage table
PASS  0. family F: every program on Muse's list is on the coverage table
PASS  0. family G: every program on Muse's list is on the coverage table
PASS  0. family H: every program on Muse's list is on the coverage table
PASS  0. family I: every program on Muse's list is on the coverage table
PASS  0. family J: every program on Muse's list is on the coverage table
PASS  0. every program has a status, a source, a read date and a reason
PASS  0. coverage table published
PASS  1. 1720 BOONE AVENUE: inventory block prints FHA 221(d)(4) deciding numbers (cash-in and trapped thresholds)  — FHA beats bank on equity in at <= 8.89%, on trapped cash at <= never
PASS  1. 1720 BOONE AVENUE: best priced stack unchanged by Job 11 (no new program prices): UAP + 485-x  — UAP + 485-x (affordable tier)
PASS  2. 860 EAST 147 STREET + 868 : inventory block prints FHA 221(d)(4) deciding numbers (cash-in and trapped thresholds)  — FHA beats bank on equity in at <= 9.21%, on trapped cash at <= never
PASS  2. 860 EAST 147 STREET + 868 : best priced stack unchanged by Job 11 (no new program prices): MIH Option 1 + 485-x  — MIH Option 1 + 485-x (MIH tier), built to 99 units
PASS  3. 1074 UNIVERSITY AVENUE: inventory block prints FHA 221(d)(4) deciding numbers (cash-in and trapped thresholds)  — FHA beats bank on equity in at <= 7.91%, on trapped cash at <= 7.65
PASS  3. 1074 UNIVERSITY AVENUE: best priced stack unchanged by Job 11 (no new program prices): UAP + 485-x  — UAP + 485-x (affordable tier)
PASS  4. 2411 POPLAR STREET: inventory block prints FHA 221(d)(4) deciding numbers (cash-in and trapped thresholds)  — FHA beats bank on equity in at <= 8.27%, on trapped cash at <= 7.62
PASS  4. 2411 POPLAR STREET: best priced stack unchanged by Job 11 (no new program prices): MIH Option 2 + 485-x  — MIH Option 2 + 485-x (MIH tier)
PASS  5. LIHTC equity is NYC observed or MISSING (Job 16): 9% at the low end of the documented NYC 9% closings, 4% MISSING, national averages removed
PASS  5. HDC NC second mortgage $65,000/unit capped at $20,000,000/project (visible on the coverage table)
PASS  5. HTF $140,000/unit, $10.5M/project; CIF $150,000/unit, $2M; HAF $15M / $30M / 80% LTC / 3% / 50+ units; AHP member agreement Jan 8, 2027
PASS  5. NCF Table 2 settled by the audit; 2027 HCR dates, FHA note rate, HDC construction rate stay MISSING; HDC perm rate carries its sale vintage
PASS  5c. every brief that prices the 4% route prints the HDC bond vintage next to the rate; with the 4% equity price MISSING (Job 16) every 4% scenario line says it does not price and names the blocker  — 159 priced lines
PASS  5d. every NCF route line names its Table 2 column and prints the other cell as NOT PUBLISHED  — 318 lines
PASS  5e. no brief prints the unpublished NYSERDA per-unit figures; PBV is out of every proforma
PASS  5f. NCF Table 2 per the audit: ELLA 100% $160,000 (4%/>=120) / $380,000 (9%/<120); Mixed Income $205,000 / $420,000
PASS  5g. HDC NC per the audit: 80% LTV, 1.50% COI, 50 bp first-year MIP, $1,000/unit operating reserve, $400/unit/yr replacement reserve
PASS  5h. QAP Feb 23, 2026: 25% bond test; basis caps $300,000 (9%), $525,000 / $675,000 (4% without / with prevailing wage)
PASS  5i. SARA / SHLP from their term sheets; NYCAF open to for-profits; NCP flagged unusable
PASS  5j. gaps register worked: all 129 rows carry a status (CLOSED, RECORDED or MISSING with its reason)  — 129 rows
PASS  5k. every priced tax-credit route prints its developer fee line: total, paid, deferred, basis effect, break-even with vs without  — 636 fee lines / 636 routes
PASS  5l. every brief prints per-route borrower gates; HDFC appears only on HPD city capital (NCF, NCP), not on HDC, 4%/9% LIHTC, HAF or the market stacks  — 159 briefs with a subsidy block (KILLED briefs carry none)
PASS  R1. readiness 1: every brief line that prices or references a dated term sheet carries the confirm-availability label  — 318 lines
PASS  R1b. readiness 1: University NCP line states its tier counts against both caps (verified lot 2,361 SF, Dec 17 unit rule: 12 standard (8,122 / 680 = 11.94, rounds up), 17 affordable, under both the 30 and 45 caps, so no conflict to resolve)  — -   NCP (terms per HPD's published sheet dated 06/21/2016; not on the agency's current index: confirm availability befor
PASS  R4. readiness 4: 1720 Boone prices on $5,900,000, broker-confirmed (Charles Wong, by phone to Nikko, 2026-12-07)
PASS  P5. portfolio view lists every live brief with verdict, break-even, cash in, trapped / cash out, lane and funding gates  — 163 rows / 163 live briefs
PASS  B10. block 10 terms line reads 'cash terms at or under $2,000,000, financed above' on every brief that prints block 10  — 159 briefs
PASS  D6. DEC remediation (BCP) and spill reads are real on every brief (no 'read not done'); spill flags carry no cost
PASS  J2a. Job 12 2a: Boone's $5,600,000 ask is a superseded note; the verdict computes on $5,900,000 (no 'record conflicts' hold)
PASS  J2b. Job 12 2b: every brief with a subsidy route labels the unit-count basis (tier and divisor) on its subsidy lines  — 159 briefs
PASS  J4. Job 12 4: every subsidy brief prints its QCT / DDA status (HUD 2026) or a named MISSING; the HDC construction rate is stated NOT PUBLISHED; NYC equity search recorded
PASS  J1b. Job 12 1b: no brief says the DEC / BCP read is not done; the routes section's BCP line matches the DEC read in block 9
PASS  5b. HOME per-unit caps are HUD's published 2025 schedule (FR 2026-06926), labeled with their vintage
PASS  6. 1720 BOONE AVENUE: HAF prices on 50+ unit stacks  — HAF best 224.59 vs bank 217.16
PASS  6. 1720 BOONE AVENUE: 9% scenario prints IF AWARDED with the NYC OBSERVED equity label (Job 16) and need vs capacity  — need $5607388 vs capacity $32114660
PASS  6. 860 EAST 147 STREET + : HAF prices on 50+ unit stacks  — HAF best 215.83 vs bank 208.19
PASS  6. 860 EAST 147 STREET + : 9% scenario prints IF AWARDED with the NYC OBSERVED equity label (Job 16) and need vs capacity  — need $7000813 vs capacity $34594572
PASS  6. 1074 UNIVERSITY AVENUE: HAF does not reach 50 units
PASS  6. 1074 UNIVERSITY AVENUE: 9% scenario prints IF AWARDED with the NYC OBSERVED equity label (Job 16) and need vs capacity  — need $949951 vs capacity $6237677
PASS  6. 2411 POPLAR STREET: HAF does not reach 50 units
PASS  6. 2411 POPLAR STREET: 9% scenario prints IF AWARDED with the NYC OBSERVED equity label (Job 16) and need vs capacity  — need $946813 vs capacity $5140194
PASS  6. 771 EAST 182 STREET: HAF prices on 50+ unit stacks  — HAF best 111.88 vs bank 103.95
PASS  6. 771 EAST 182 STREET: 9% scenario prints IF AWARDED with the NYC OBSERVED equity label (Job 16) and need vs capacity  — need $14717152 vs capacity $38497200
PASS  HDC1 Series K/L/M swap (Dec 13) moved to the final OS (Dec 9, 2026) on Dec 16: 159 of 159 briefs pricing the HDC route print the vintage change
JOB 11 ACCEPTANCE PASS
== job13_test.mjs
PASS  C1. verdict agrees with the recycle break-even and the $200 floor (PURSUE: break-even >= $200 and band OFFERABLE; PASS below floor: break-even < $200; Dec 18 two-lines bands)
PASS  C2. offer ladder ordered open <= settle <= walk <= the $125/BSF ceiling (max) (lower governs)
PASS  C3. every subsidy-route line that prints the standard- or affordable-tier unit count carries its [unit basis] label
PASS  C4. every brief prints its price basis and its status provenance (a SOLD lot prints its deed evidence; a held lot its owner of record and class)
PASS  C5. parking shortfall and (E)-designation qualifiers appear in the verdict wherever they bind
PASS  C6. no stale template language ('not modeled yet', 'read not done' where a read exists, 'not pulled' for a pulled item); superseded figures only inside superseded notes
PASS  C7. every brief prints a data-as-of line
PASS  C8. the DOF market-value proxy never prints as a price basis (finder filter only)
PASS  C9. off-market index: every row has a verdict and its $80-$100 opening band, and open <= settle <= walk <= the $125/BSF ceiling where a ladder exists
PASS  C10. committed off-market briefs run at the $125/BSF ceiling (max) as a max-payable test (no seller price) or on an ask on record, print the opening offer and data-as-of, never the DOF proxy
== job14_test.mjs
PASS  K1. NCF Table 2 confirmed in the text layer (caveat closed); 4% column >= 120 units, 9% column < 120
PASS  K2. every NCF route line prints the sponsor-equity field (0.25% of TDC per point over 60% AMI; land discount up to 50%) — 318 lines
PASS  K3. every NCF route line prints HPD's acquisition rule (lesser of price and appraisal, no rezoning uplift) with appraisal MISSING
PASS  K4. HDC second caps print where the HDC second prices ($65,000/unit, $20M, 1% paid in perm)
PASS  K5. NCF paid fee schedule tiered ($50K to 100 units, $20K to 250, $10K beyond); deferred fee capped at 15 years of net cash flow
PASS  K6. BCP treatment note carried (capitalized remediation; credits syndicated or bought at conversion; excess 50/50); flag only, no cost
PASS  K7. SHLP $100K / $210K and SARA $75K / $235K confirmed at July 2025 vintage
PASS  K8. every subsidy brief prints its IH studio-rent basis (2025 AMI at 0.7 HHF election, or 2026 at 0.6) — 159 briefs
PASS  K9. finder emits one row per lot set (no duplicate assemblage rows) — 13016 rows, 0 duplicates
PASS  K10. acceptance run prints the brief-count and off-market reconciliations
PASS  K11. every 4% route under 120 units names NCF subsidy as an unpriced case-by-case option (standing rule, Muse 2026-12-08); no brief says the NCF columns are unverified or the subsidy is excluded — 89 sub-120 4% lines
== acceptance.test.mjs
PASS  1. 1337 Inwood Ave standard ZFA = 76,430 BSF  — 76430 BSF
PASS  1. 1337 Inwood Ave ~96 units @795  — 96 units @795, 112 legal max @680
PASS  2. 121 E 169th St standard ZFA ~ 25,280 BSF  — 25284 BSF (4,200 x 6.02)
PASS  2. 121 E 169th St: lawful max 37 (25,284 / 680 = 37.18, ZR §23-52); design scenario @795 = 31.80, rounds up to 32 under the Dec 17 >= 0.75 rule  — 37 lawful / 32 design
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
PASS  0. manifest: dob  — OK · 154075 rows · release BIS updated 2026-12-25; DOB NOW updated 2026-12-25 · extracted 2026-12-26T19:57:34Z
PASS  0. manifest: acris_legals  — OK · 27285 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-26T19:57:34Z
PASS  0. manifest: acris_master  — OK · 24705 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-26T19:57:34Z
PASS  0. manifest: acris_parties  — OK · 65494 rows · release ACRIS Open Data good through 2026-11-30 (recordings after that date are not yet published) · extracted 2026-12-26T19:57:34Z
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
PASS  2. 121 E 169th St: 7.20 labeled as the STANDARD tier's wide-street row (site attribute), affordable tier labeled UAP / not MIH  — standard · wide-street row (ZR §23-22 fn 1, site attribute: whole site within 100 ft of a wide street) · FAR row: wide-street (ZR §23-22 fn 1) on 100% of the lot (union of the 100 ft strips, overlap once), base row on the remainder [front East 169 Street 80 ft mapped, DCM, wide: 100 ft strip] | affordable · UAP (lot not in an MIH area) · FAR row: wide-street (ZR §23-22 fn 1) on 100% of the lot (union of the 100 ft strips, overlap once), base row on the remainder [front East 169 Street 80 ft mapped, DCM, wide: 100 ft strip]
PASS  2. 121 E 169th St narrow-street arithmetic still 25,284  — fixture (front street set to a verified 60 ft)
PASS  3. R6 2.20 / 3.90 on all 7924 single-district R6 lots with no verified-wide frontage (front, corner cross or through rear)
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
PASS  ZL8 live briefs with an (E): 42; with per-component lines and OER cross-check: 42; undetermined or ACRIS-based: 0
== livemap_test.mjs
PASS  LM1 read log: 1 worked session(s) logged, every schema field present (date, reader, method, zola_url, zoning_seen, lot_lines, layers_seen, owner_as_displayed, context, notes)
PASS  LM2 1720 Boone: gate PASSED on the logged session; owner and layers agree; the R7A/R7X line seen across the lot prints as a disagreement with MapPLUTO's single R7A
PASS  LM3 every decision-stage brief carries the gate: 60 decision-stage briefs (PURSUE / IN-SCREEN / OVER-SCREEN / PASS / UNVERIFIABLE); 1 read live, 59 flagged DECISION GATE (not read)
PASS  LM4 no gate block on 104 non-decision briefs (PASS, dead, church-held)
PASS  LM5 assembly 2030150017+18+19: gate NOT PASSED until every lot in it is read (17 and 18 not read)
== expansion zoning rule
PASS  X1. expansion zoning rule: every town counted 6+ or 20+ unit capable cites its own code's district, section and official source — 5 towns counted
== input_register.mjs (Job 16)
PASS  R16. input register: every numeric input carries a class, a source and a date; MISSING carries no number; national figures current; LIHTC equity is NYC observed or MISSING — 472 inputs, 0 violations
REGISTER: 51 LOCAL OBSERVED · 341 PUBLISHED TERMS · 55 NIKKO CONVENTION · 25 NATIONAL VERIFIED · 0 MISSING
evaluated_live: 776 rows, 753 live, 23 superseded
big sites: 84 at >=150 lawful units (12 resurrected)
| 1240 Edward L Grant Highway | std | 566 → 662 | 450,388 SF → **662** |  | REPRODUCES |
| 1058 Union Avenue | std | 236 → 311 | 211,514 SF → **311** |  | REPRODUCES |
| 1058 Union Avenue | aff | 419 → 490 | 333,590 SF → **490** |  | REPRODUCES |
| 1597 Unionport Road + 1603 Unionport Road | std | 312 → 436 | 296,345 SF → **436** |  | REPRODUCES |
| 1439 Unionport Road | std | 147 → 215 | 146,047 SF → **215** |  | REPRODUCES |
| 1603 Unionport Road | std | 141 → 198 | 134,568 SF → **198** |  | REPRODUCES |
| 771 East 182 Street | std | 149 → 182 | 123,984 SF → **182** |  | REPRODUCES |
== letter_gate_test.py
PASS  planted post-letter deed caught (2301 Grand Concourse)  — new deed 2026-06-10 (doc 2026060800646001) GRAND CONCOURSE GROUP LLC → 2301-15 GC OWNER LLC; BERLINER, ERIC; CONCOURSE HEIGHTS HOLDINGS LLC; new DOB filing 2026-09-02: DOB NOW Construction Fence X0144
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
PASS  re-finds >= 90% of open offmarket.csv Bronx targets  — 296/309 = 95.8% (43 in the finder's R4A/R5 screen file); not re-found: 5235 Broadway 1022150593 (PERMANENT MISS, Nikko Dec 17: borough 1 lot (Marble Hill), outside the Bronx snapshot; stays in the denominator, no coverage extension); 380 East 201 Street 2032800028 R5A A1 (not in either finder file); 2967 Perry Avenue 2032920112 R5B A7 (not in either finder file); 3740 Willett Avenue 2046510022 R5A B1 (not in either finder file); 3301 Olinville Avenue 2046230060 R5A A1 (not in either finder file); 2032 St Paul Avenue 2042480013 R5A A1 (not in either finder file); 3045 Roberts Avenue 2041750028 R5A B1 (not in either finder file); 2462 Frisby Avenue 2039760019 R5A A1 (not in either finder file); 4343 Matilda Avenue 2050370005 R5A B2 (not in either finder file); 1531 Benson Street 2039870035 R5A B3 (not in either finder file); 1428 Doris Street 2039650007 R5A A1 (not in either finder file); 1608 Glover Street 2039900004 R5A A1 (not in either finder file); 1466 Burke Avenue 2047610036 R4-1 A1 (not in either finder file); excluded as closed/church: 2301 Grand Concourse (SOLD); 716-722 East 181 Street (KILLED); 2116 Crotona Avenue (KILLED); 288 Walton Avenue (KILLED)
PASS  the R4A/R5 screen file holds only R4A-R5D lots (so a re-find there is a low-density re-find, not a stray)
PASS  no private lot is excluded as public: MapPLUTO OwnerType P is private (DCP data dictionary); F2 excludes C, M, O only (D-6)  — 0 type-P lots excluded as public
PASS  every Bronx listing carries an envelope at intake  — 42 of 42 listings evaluated (26 in qualifying districts); unresolvable rows are named in finder.md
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
PASS  SC1 SC-2026-12-16-1074-university-lot: 1 listings row(s), 1 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2028710002: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2026790001: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2039520017: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2039520023: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2039320182: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2031120018: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2031120021: 0 listings row(s), 0 site record(s) carry the correction
PASS  SC1 SC-2026-12-17-geom-2047050060: 1 listings row(s), 1 site record(s) carry the correction
PASS  SC1 SC-2026-12-24-geom-2031490153: 1 listings row(s), 1 site record(s) carry the correction
== lowdensity_test.py
PASS  LD1 3914 Laconia Ave R5D: lawful max 27 / QRS none (ZR §23-52); design @795 standard 23 (want 23), QRS none (want none); n/a (R5D)
PASS  LD2 4231 Byron Ave R5: lawful max 27 / QRS 36 (ZR §23-52); design @795 standard 23 (want 23), QRS 31 (want 31); conditional (GTZ met; frontage unverified)
PASS  LD3 845 E 219th St R5: lawful max 17 / QRS 22 (ZR §23-52); design @795 standard 14 (want 14), QRS 19 (want 19); conditional (GTZ met; frontage unverified)
PASS  LD4 X01497503 (R4A): filed FAR 1.48 vs cap 1.5: within cap; printed as claimed, not verified
PASS  LD4 X01446133 (R5): filed FAR 1.92 vs cap 2: within cap; printed as claimed, not verified
PASS  LD4 X01493821 (R5): filed FAR 1.86 vs cap 2: within cap; printed as claimed, not verified
PASS  LD5 no R5D row carries a QRS uplift (0 found)
PASS  LD6 no assembly-flagged row is letter-ready; 31149 rows print 'assembly-flagged — zoning lot not assembled'
== town_price_test.py
PASS  TP1 Mount Vernon: 121 briefs, all in the firm set, each printing its district basis
PASS  TP2 basis labels as delivered (COUNTY DEPICTION flagged on base districts; ADOPTED LAW on TOD-1/DTOAD/MX-1), none upgraded
PASS  TP3 Mount Vernon: parking in spaces only, no parking dollars (242 parking lines); no inclusionary; in-lieu window printed as a fact
PASS  TP4 MX-1 width convention: 65 parcels carry §267-19.A(10)(g) and a GEOMETRY-MEASURED width; 43 tiered and priced (2158 envelope units), 22 under 45 ft assembly-scale unpriced; 13 near a threshold, 5 irregular
PASS  TP5 residuals as delivered: 6 unassigned edge parcels, DTOAD 40 of 41 (165.70-3123-11 not in the 2021 county data)
PASS  TP6 RMF-SC overlay prints flagged wherever carried (10 briefs)
PASS  TP7 pricing on Nikko's doctrine (Dec 14): two lines on every brief (ceiling (max) $125 with the standard ceiling $120 alongside and the opening offer $80-$100, recomputed; screen / track $150); active asks print their $/BSF at ask and band (0); recorded sales display-only (38); no PASS/FAIL, TDC or all-in lines; no equalization proxy
PASS  TP7b hard cost $200-250/SF with the $200 floor on every brief; no TDC at the town stage
PASS  TP8 owner filter and condominium set-aside applied (WP 361 briefs)
PASS  TP9 schema conversion released (Nikko, Dec 15; basis 702/0 at 2130cbc22 and Muse's 32-brief sample): White Plains and Mount Vernon briefs and finder rows LIVE (482 briefs)
PASS  TP10 MX-1 release recorded (32 briefs, 32 rows; released with the schema conversion)
PASS  TP11 MVW on the §267-19B code text: only permitted forms per district, both caps printed, tower 15 st / 85% / 130 SF open space (11 tower-governed), MFA 6 st, mixed-use 5 st; 42 briefs
== town_build_test.py
PASS  TB1 every brief sits in a district the town's verified ledger reads and cites (new-rochelle 576, peekskill 12, port-chester 568, yonkers 3099)
PASS  TB2 every envelope line is section-cited to the town's own code
PASS  TB3 Nikko's two lines (Dec 18, as clarified): ceiling (max) $125 with the standard ceiling $120 and the opening offer $80-$100 on every brief, recomputed; active asks only (1), recorded sales display-only (282); no PASS/FAIL, TDC or all-in; no equalization
PASS  TB7 existing apartment buildings (class 411) excluded from every town universe (Nikko, Dec 13); excluded count per town: white-plains 169, mount-vernon 79, new-rochelle 915, peekskill 18, port-chester 73, yonkers 2036
PASS  TB4 schema conversion released (Nikko, Dec 15): every New Rochelle, Yonkers, Peekskill and Port Chester brief and finder row LIVE, except the form-based rows of Dec 17 (Yonkers D-MX / UR-HD / L-MX, Port Chester CD), which are HELD for Muse's verification of the massing convention: new-rochelle 0 held, peekskill 0 held, port-chester 0 held, yonkers 0 held
PASS  TB5 parking in spaces only (no dollars); inclusionary rule (or its MISSING) printed
PASS  TB6 parcels with no computable envelope are named, not priced: new-rochelle 204, peekskill 137, port-chester 57, yonkers 1896 (form-based districts await a massing convention)
== yimby_test.py
PASS  YB1 every YIMBY item carries a verification state (64 items)
PASS  YB2 every VERIFIED item shows its DOB NOW / ZAP evidence (20 verified)
PASS  YB3 leads stay leads: no YIMBY item appears in a brief or finder file (0 found)
== expansion_town_test.py
PASS  XT1 ardsley: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 ardsley: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 ardsley: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ardsley: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 ardsley: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 ardsley: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 ardsley: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 ardsley: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 ardsley: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-4 23, RO 6
PASS  XT1 bedford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (87 briefs; districts ['CB', 'NB', 'PB-O', 'PB-R', 'VA'])
PASS  XT2 bedford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (87/87)
PASS  XT3 bedford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bedford: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 bedford: one brief file per finder row and no orphan briefs (87 files, 87 rows)
PASS  XT6 bedford: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 bedford: release state matches town_release.json (released)
PASS  XT8 bedford: every parcel in a 6+ district is accounted for: 87 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 16, 'existing apartment buildings (class-411 equivalent)': 13, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 371, 'below the minimum lot area for every 6+ form': 13, 'under 6 units as-of-right': 88} = 588 of 588 district parcels; 0 parcels without a district on the layer named
PASS  XT9 bedford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 briarcliff-manor: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 briarcliff-manor: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 briarcliff-manor: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 briarcliff-manor: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 briarcliff-manor: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 briarcliff-manor: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 briarcliff-manor: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 briarcliff-manor: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 5, 'under 6 units as-of-right': 131} = 136 of 136 district parcels; 0 parcels without a district on the layer named
PASS  XT9 briarcliff-manor: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B 5, RT4B 196, BT 1, EC 1, B1A 23
PASS  XT1 bridgeport: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (7649 briefs; districts ['DX1', 'DX2', 'MX1', 'MX2', 'MXN', 'NX2', 'NX3', 'NX4', 'RX1', 'RX2'])
PASS  XT2 bridgeport: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (7649/7649)
PASS  XT3 bridgeport: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bridgeport: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 542 recorded-sale context lines)
PASS  XT5 bridgeport: one brief file per finder row and no orphan briefs (7649 files, 7649 rows)
PASS  XT6 bridgeport: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 bridgeport: release state matches town_release.json (released)
PASS  XT8 bridgeport: every parcel in a 6+ district is accounted for: 7649 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 567, 'condominium units / common elements': 166, 'existing apartment buildings (class-411 equivalent)': 685, 'NX1 Row route: street frontage not measured (units MISSING)': 5339, 'no parcel key on the parcel layer': 30, 'under 6 units as-of-right': 316} = 14722 of 14722 district parcels; 13 parcels without a district on the layer named
PASS  XT9 bridgeport: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 bronxville: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (45 briefs; districts ['Business A', 'Business B', 'Residence B', 'Residence C', 'Residence D'])
PASS  XT2 bronxville: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (45/45)
PASS  XT3 bronxville: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 bronxville: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 bronxville: one brief file per finder row and no orphan briefs (45 files, 45 rows)
PASS  XT6 bronxville: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 bronxville: release state matches town_release.json (released)
PASS  XT8 bronxville: every parcel in a 6+ district is accounted for: 45 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 170, 'public / institutional / exempt': 21, 'under 6 units as-of-right': 32, 'below the minimum lot area for every 6+ form': 370, 'no parcel key on the parcel layer': 2} = 638 of 638 district parcels; 0 parcels without a district on the layer named
PASS  XT9 bronxville: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 clifton: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (3 briefs; districts ['R-B2', 'R-B3'])
PASS  XT2 clifton: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (3/3)
PASS  XT3 clifton: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 clifton: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 clifton: one brief file per finder row and no orphan briefs (3 files, 3 rows)
PASS  XT6 clifton: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 clifton: release state matches town_release.json (released)
PASS  XT8 clifton: every parcel in a 6+ district is accounted for: 3 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 9, 'public / institutional / exempt': 4, 'below the minimum lot area for every 6+ form': 2511, 'under 6 units as-of-right': 6} = 2533 of 2533 district parcels; 2295 parcels without a district on the layer named
PASS  XT9 clifton: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: PD-3 168, B-A1 330, PRC 428, PSRC 47, PD-2 55, ASCH 8, PCRD 132
PASS  XT1 cortlandt: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (33 briefs; districts ['DNO', 'MOD'])
PASS  XT2 cortlandt: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (33/33)
PASS  XT3 cortlandt: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 cortlandt: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 cortlandt: one brief file per finder row and no orphan briefs (33 files, 33 rows)
PASS  XT6 cortlandt: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 cortlandt: release state matches town_release.json (released)
PASS  XT8 cortlandt: every parcel in a 6+ district is accounted for: 33 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 3, 'below the minimum lot area for every 6+ form': 20} = 56 of 56 district parcels; 8 parcels without a district on the layer named
PASS  XT9 cortlandt: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: PVD 59, COND M-1 1
PASS  XT1 croton-on-hudson: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 croton-on-hudson: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 croton-on-hudson: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 croton-on-hudson: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 croton-on-hudson: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 croton-on-hudson: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 croton-on-hudson: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 croton-on-hudson: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 1, 'existing apartment buildings (class-411 equivalent)': 1, 'below the minimum lot area for every 6+ form': 101, 'no parcel key on the parcel layer': 2} = 103 of 103 district parcels; 1 parcels without a district on the layer named
PASS  XT9 croton-on-hudson: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: WDD 455
PASS  XT1 danbury: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (997 briefs; districts ['D-TOD', 'MU-TOD', 'RH-3', 'RH3', 'RMF-10', 'RMF-4', 'RMF-6', 'RMF4', 'RR10'])
PASS  XT2 danbury: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (997/997)
PASS  XT3 danbury: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 danbury: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (1 active asks, 38 recorded-sale context lines)
PASS  XT5 danbury: one brief file per finder row and no orphan briefs (997 files, 997 rows)
PASS  XT6 danbury: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 danbury: release state matches town_release.json (released)
PASS  XT8 danbury: every parcel in a 6+ district is accounted for: 997 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 61, 'public / institutional / exempt': 113, 'under 6 units as-of-right': 4374, 'condominium units / common elements': 14} = 5559 of 5559 district parcels; 424 parcels without a district on the layer named
PASS  XT9 danbury: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: LCI4 4, LCI-40 36, CG20 340, MURM 5, RA2 1, RMF46 14, CG-20 38, RM12 161, CA80 89, CA-80 42, CN5 45, CL10 76, RMF1 440, RMF-1 30, CN-5 2, CRP 1, RM8 60, CL-10 2, CN20 20
PASS  XT1 darien: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 darien: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 darien: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 darien: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 darien: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 darien: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 darien: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 darien: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 darien: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 dobbs-ferry: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (163 briefs; districts ['B', 'CP', 'DB', 'DG', 'DT', 'MDR-H', 'MF-1', 'MF-2'])
PASS  XT2 dobbs-ferry: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (163/163)
PASS  XT3 dobbs-ferry: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 dobbs-ferry: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 15 recorded-sale context lines)
PASS  XT5 dobbs-ferry: one brief file per finder row and no orphan briefs (163 files, 163 rows)
PASS  XT6 dobbs-ferry: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 dobbs-ferry: release state matches town_release.json (released)
PASS  XT8 dobbs-ferry: every parcel in a 6+ district is accounted for: 163 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 23, 'existing apartment buildings (class-411 equivalent)': 185, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 26, 'below the minimum lot area for every 6+ form': 128, 'under 6 units as-of-right': 28} = 553 of 553 district parcels; 1 parcels without a district on the layer named
PASS  XT9 dobbs-ferry: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 eastchester: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (23 briefs; districts ['M1500', 'M350', 'M700', 'ORB', 'RTD'])
PASS  XT2 eastchester: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (23/23)
PASS  XT3 eastchester: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 eastchester: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 eastchester: one brief file per finder row and no orphan briefs (23 files, 23 rows)
PASS  XT6 eastchester: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 eastchester: release state matches town_release.json (released)
PASS  XT8 eastchester: every parcel in a 6+ district is accounted for: 23 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 248, 'public / institutional / exempt': 3, 'under 6 units as-of-right': 31} = 305 of 305 district parcels; 12 parcels without a district on the layer named
PASS  XT9 eastchester: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 edgewater: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (25 briefs; districts ['B-2', 'CBD', 'MXD-1', 'MXD-2', 'MXD-3', 'R-3', 'R-4', 'R-5'])
PASS  XT2 edgewater: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (25/25)
PASS  XT3 edgewater: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 edgewater: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 edgewater: one brief file per finder row and no orphan briefs (25 files, 25 rows)
PASS  XT6 edgewater: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 edgewater: release state matches town_release.json (released)
PASS  XT8 edgewater: every parcel in a 6+ district is accounted for: 25 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 4, 'existing apartment buildings (class-411 equivalent)': 12, 'condominium units / common elements': 792, 'riparian grant parcel (tidelands, land under the Hudson): not a buildable site without an NJDEP tidelands instrument; not priced': 4, 'below the minimum lot area for every 6+ form': 1979, 'under 6 units as-of-right': 16} = 2832 of 2832 district parcels; 304 parcels without a district on the layer named
PASS  XT9 edgewater: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: SRH 2, SWR 239
PASS  XT1 elmsford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (28 briefs; districts ['B', 'CBD', 'R-3'])
PASS  XT2 elmsford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (28/28)
PASS  XT3 elmsford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 elmsford: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 elmsford: one brief file per finder row and no orphan briefs (28 files, 28 rows)
PASS  XT6 elmsford: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 elmsford: release state matches town_release.json (released)
PASS  XT8 elmsford: every parcel in a 6+ district is accounted for: 28 briefs + 6 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 2, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 4, 'below the minimum lot area for every 6+ form': 165, 'public / institutional / exempt': 4} = 209 of 209 district parcels; 0 parcels without a district on the layer named
PASS  XT9 elmsford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: UNZONED 18
PASS  XT1 fairfield: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 fairfield: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 fairfield: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 fairfield: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 fairfield: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 fairfield: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 fairfield: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 fairfield: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {"CAPPED §6.3.2 conversion: residential by conversion of an existing commercial building that was vacant or under 50% occupied for the prior year; yield is capped by the existing building's floor area, which is not in the parcel record: not printable": 421} = 421 of 421 district parcels; 54 parcels without a district on the layer named
PASS  XT9 fairfield: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: CDBD/A 1, DCD/C 1, C/DCD 1
PASS  XT1 fort-lee: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (9 briefs; districts ['C-1B', 'R-5A', 'R-6'])
PASS  XT2 fort-lee: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (9/9)
PASS  XT3 fort-lee: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 fort-lee: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 fort-lee: one brief file per finder row and no orphan briefs (9 files, 9 rows)
PASS  XT6 fort-lee: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 fort-lee: release state matches town_release.json (released)
PASS  XT8 fort-lee: every parcel in a 6+ district is accounted for: 9 briefs + 0 yield-only + named set-asides {'condominium units / common elements': 2453, 'existing apartment buildings (class-411 equivalent)': 18, 'public / institutional / exempt': 2, 'below the minimum lot area for every 6+ form': 472} = 2954 of 2954 district parcels; 1581 parcels without a district on the layer named
PASS  XT9 fort-lee: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: CHAIN-AREA HOLD 51, R-7A 24, D-5 10, D-3 7, C-3 65, R-12 439, C-3/D-1 157, R-7B 7, R-8 3, C-1A 12
PASS  XT1 greenburgh: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (29 briefs; districts ['CA', 'M-14', 'M-174', 'M-6'])
PASS  XT2 greenburgh: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (29/29)
PASS  XT3 greenburgh: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 greenburgh: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 1 recorded-sale context lines)
PASS  XT5 greenburgh: one brief file per finder row and no orphan briefs (29 files, 29 rows)
PASS  XT6 greenburgh: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 greenburgh: release state matches town_release.json (released)
PASS  XT8 greenburgh: every parcel in a 6+ district is accounted for: 29 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 2091, 'public / institutional / exempt': 12, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 7, 'below the minimum lot area for every 6+ form': 191, 'under 6 units as-of-right': 6} = 2336 of 2336 district parcels; 12 parcels without a district on the layer named
PASS  XT9 greenburgh: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 greenwich: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (285 briefs; districts ['CGB', 'CGBR', 'GB', 'GBO', 'LB', 'LBR-2'])
PASS  XT2 greenwich: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (285/285)
PASS  XT3 greenwich: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 greenwich: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 greenwich: one brief file per finder row and no orphan briefs (285 files, 285 rows)
PASS  XT6 greenwich: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 greenwich: release state matches town_release.json (released)
PASS  XT8 greenwich: every parcel in a 6+ district is accounted for: 285 briefs + 0 yield-only + named set-asides {'nursing-home conversion route only: an existing, vacant nursing home converted by Summary Review; no new-construction yield; site-specific (no nursing home identified on this parcel record)': 11876, 'condominium units / common elements': 6, 'public / institutional / exempt': 30, 'under 6 units as-of-right': 559} = 12756 of 12756 district parcels; 22 parcels without a district on the layer named
PASS  XT9 greenwich: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-PHD-E 9, RA-C4 147, R-C12 6, RA-C2 71, BEX-50 1, RA-CC4 1, RA-CC4-HO 33, RA-C1 26, R-C7 11, R-PHD-SU 8, zz 3, RC-12-HO 3, P 6, RC-7-HO 2, GB-IND-RE 2, R-PR 17, H-1 2, H-2 2, R-C20 6, LBR 1, W 1, RC-20-HO 1
PASS  XT1 harrison: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (32 briefs; districts ['GA', 'MF', 'MFR'])
PASS  XT2 harrison: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (32/32)
PASS  XT3 harrison: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 harrison: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 harrison: one brief file per finder row and no orphan briefs (32 files, 32 rows)
PASS  XT6 harrison: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 harrison: release state matches town_release.json (released)
PASS  XT8 harrison: every parcel in a 6+ district is accounted for: 32 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 105, 'public / institutional / exempt': 3, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'under 6 units as-of-right': 4, 'below the minimum lot area for every 6+ form': 13} = 158 of 158 district parcels; 2 parcels without a district on the layer named
PASS  XT9 harrison: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 hastings-on-hudson: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (82 briefs; districts ['CC', 'MR-1.5', 'MR-2.5', 'MR-C', 'MR-O'])
PASS  XT2 hastings-on-hudson: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (82/82)
PASS  XT3 hastings-on-hudson: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 hastings-on-hudson: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 6 recorded-sale context lines)
PASS  XT5 hastings-on-hudson: one brief file per finder row and no orphan briefs (82 files, 82 rows)
PASS  XT6 hastings-on-hudson: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 hastings-on-hudson: release state matches town_release.json (released)
PASS  XT8 hastings-on-hudson: every parcel in a 6+ district is accounted for: 82 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 15, 'existing apartment buildings (class-411 equivalent)': 223, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 12, 'under 6 units as-of-right': 60, 'below the minimum lot area for every 6+ form': 69} = 461 of 461 district parcels; 3 parcels without a district on the layer named
PASS  XT9 hastings-on-hudson: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 hoboken: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (86 briefs; districts ['C-2', 'C-3', 'R-1', 'R-2', 'R-3'])
PASS  XT2 hoboken: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (86/86)
PASS  XT3 hoboken: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 hoboken: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 hoboken: one brief file per finder row and no orphan briefs (86 files, 86 rows)
PASS  XT6 hoboken: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 hoboken: release state matches town_release.json (released)
PASS  XT8 hoboken: every parcel in a 6+ district is accounted for: 86 briefs + 0 yield-only + named set-asides {'condominium units / common elements': 650, 'public / institutional / exempt': 96, 'existing apartment buildings (class-411 equivalent)': 103, 'under 6 units as-of-right': 2138, 'below the minimum lot area for every 6+ form': 10461} = 13534 of 13534 district parcels; 85 parcels without a district on the layer named
PASS  XT9 hoboken: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: RPA 1587, C-4 1, UD 12
PASS  XT1 irvington: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 irvington: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 irvington: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 irvington: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 irvington: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 irvington: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 irvington: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 irvington: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 4, 'below the minimum lot area for every 6+ form': 69} = 73 of 73 district parcels; 1 parcels without a district on the layer named
PASS  XT9 irvington: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B 110, I 8
PASS  XT1 jersey-city: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (874 briefs; districts ['NC-1', 'NC-2', 'R-2', 'R-3', 'RC-1', 'RC-2', 'RC-3', 'WPD'])
PASS  XT2 jersey-city: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (874/874)
PASS  XT3 jersey-city: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 jersey-city: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 jersey-city: one brief file per finder row and no orphan briefs (874 files, 874 rows)
PASS  XT6 jersey-city: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 jersey-city: release state matches town_release.json (released)
PASS  XT8 jersey-city: every parcel in a 6+ district is accounted for: 874 briefs + 0 yield-only + named set-asides {'lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)': 4, 'existing apartment buildings (class-411 equivalent)': 288, 'public / institutional / exempt': 143, 'condominium units / common elements': 1680, 'below the minimum lot area for every 6+ form': 3550, 'under 6 units as-of-right': 1300} = 7839 of 7839 district parcels; 66 parcels without a district on the layer named
PASS  XT9 jersey-city: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: N.J.S.E.A. 252, Summit Avenue 48, Tonnele Avenue Light Industrial 1, Cambridge North 29, Central Avenue Block 2901 24, 325 Palisade 59, Scatter Site RDP 4, Beacon Avenue 17, Hopkins and Central 3, Hoboken Avenue 6, Jersey Avenue Park 53, Jersey Avenue Light Rail 427, Journal Square 2060 1368, St. John's 843, Jersey Avenue Tenth Street 90, Enos Jones 156, Holland Tunnel 10, Newport 1413, Hackensack River Edge RDP 26, Ninth Street II 62, Ninth Street 132, Hamilton Square 131, Betz Brewery 2, Fayette-Broadway 10, Sixth Street Embankment 13, Grove Street N.D.P. 137, Luis Munoz Marin 16, Block 10102 2, Sip Avenue Gateway 61, Merseles Street 56, Village 209, School #2 32, 8 Erie 32, Henderson Street South 7, 174 Newark Avenue 1, Newark Ave RDP 42, 244 Bay Street 1, Powerhouse 1392, Morgan Grove Marin 25, Laurel Saddlewood 39, Paulus Hook 2, Exchange Place 7, Exchange Place North 477, Harsimus Cove Station 1110, Block 11606 1, Montgomery Street 167, Montgomery Gateway 128, Dixon Crucible 503, Wayne Street 7, Grove and Mercer 29, Majestic Theater 54, Grove Street Station 1, Columbus Corner 5, Block 239 Lot 47 1, Grove Street II 70, Gregory Park 6, Block 13102 3, McGinley Square 42, Armory 1, The Beacon 340, Bates Street 50, Bright and Varick 1, Bright Street RDP 72, Liberty Harbor North 1100, Grand Jersey 45, Majestic Theater II 4, Grand Street 26, Tidewater 413, Colgate 1507, 1 Exchange Place 1, Boland Street RDP 45, Jackson Hill 595, Summit and Fairmount 3, Morris Canal 1394, Lafayette Park 148, Liberty Harbor 110, Marine Industrial 3, Boyd McGuiness Park 7, 23-25 Duncan RDP 25, Western Gateway 5, Communipaw West Community Center 2, Jackson Avenue 87, Green Villa 134, 826 Ocean 1, Canal Crossing 109, Water Street 206, Route 440 - Culver 50, West Side Ave 102, NJCU West Campus 22, Bayfront I 18, Ocean/Bayview 203, Garfield Ave 17, Caven Point 921, Claremont Industrial 21, Turnkey 191, Droyers Point 1420, Chapel Avenue Industrial Park 11, Greenville Industrial 66, Ocean Avenue South 103, Republic Container 118
PASS  XT1 larchmont: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (68 briefs; districts ['MF', 'RB', 'RC'])
PASS  XT2 larchmont: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (68/68)
PASS  XT3 larchmont: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 larchmont: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 larchmont: one brief file per finder row and no orphan briefs (68 files, 68 rows)
PASS  XT6 larchmont: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 larchmont: release state matches town_release.json (released)
PASS  XT8 larchmont: every parcel in a 6+ district is accounted for: 68 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 11, 'existing apartment buildings (class-411 equivalent)': 6, 'under 6 units as-of-right': 128} = 213 of 213 district parcels; 5 parcels without a district on the layer named
PASS  XT9 larchmont: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 mamaroneck: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (134 briefs; districts ['MMT:B-R', 'MMT:R-TA', 'MMV:C-1', 'MMV:C-2', 'MMV:RM-2', 'MMV:RM-3'])
PASS  XT2 mamaroneck: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (134/134)
PASS  XT3 mamaroneck: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mamaroneck: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 mamaroneck: one brief file per finder row and no orphan briefs (134 files, 134 rows)
PASS  XT6 mamaroneck: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 mamaroneck: release state matches town_release.json (released)
PASS  XT8 mamaroneck: every parcel in a 6+ district is accounted for: 134 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 25, 'existing apartment buildings (class-411 equivalent)': 99, 'no 6+ route on this lot (district rule)': 20, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 8, 'Village C-1 on Mamaroneck Avenue: the §342-50A carve-out (north of Nostrand Avenue) is not resolved per parcel, so these are set aside, not priced': 22, 'Village C-1 on Boston Post Road: residence only as an accessory use (§342-50D, 1 residential story, 25 ft), no 6+ principal route': 69, 'below the minimum lot area for every 6+ form': 186, 'Village C-2 fronting Mamaroneck Avenue: ground-floor space may not be residential (§342-50F) and C-2 states no coverage, so the residential floor area cannot be computed: set aside, not priced': 56, 'Village C-1 on Old White Plains Road: the §342-50A carve-out (southwest side northwest of Center Avenue) is not resolved per parcel, so these are set aside, not priced': 5, 'under 6 units as-of-right': 944, 'no parcel key on the parcel layer': 2} = 1568 of 1568 district parcels; 18 parcels without a district on the layer named
PASS  XT9 mamaroneck: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: MMV:RM-1/P 2, MMV:R-4F/P 12, MMV:RM-SC 1
PASS  XT1 montclair: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (80 briefs; districts ['C-1', 'C-3', 'N-C', 'OR-3', 'OR-4', 'R-3'])
PASS  XT2 montclair: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (80/80)
PASS  XT3 montclair: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 montclair: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 montclair: one brief file per finder row and no orphan briefs (80 files, 80 rows)
PASS  XT6 montclair: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 montclair: release state matches town_release.json (released)
PASS  XT8 montclair: every parcel in a 6+ district is accounted for: 80 briefs + 0 yield-only + named set-asides {'condominium units / common elements': 625, 'existing apartment buildings (class-411 equivalent)': 27, 'public / institutional / exempt': 35, 'under 6 units as-of-right': 42, 'below the minimum lot area for every 6+ form': 944} = 1753 of 1753 district parcels; 11 parcels without a district on the layer named
PASS  XT9 montclair: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-A 174, C-2 78
PASS  XT1 mount-kisco: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (16 briefs; districts ['CN', 'RM-10', 'RM-12', 'RM-29'])
PASS  XT2 mount-kisco: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (16/16)
PASS  XT3 mount-kisco: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mount-kisco: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 3 recorded-sale context lines)
PASS  XT5 mount-kisco: one brief file per finder row and no orphan briefs (16 files, 16 rows)
PASS  XT6 mount-kisco: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 mount-kisco: release state matches town_release.json (released)
PASS  XT8 mount-kisco: every parcel in a 6+ district is accounted for: 16 briefs + 0 yield-only + named set-asides {'no parcel key on the parcel layer': 9, 'existing apartment buildings (class-411 equivalent)': 16, 'public / institutional / exempt': 1, 'below the minimum lot area for every 6+ form': 676, 'under 6 units as-of-right': 8} = 717 of 717 district parcels; 4 parcels without a district on the layer named
PASS  XT9 mount-kisco: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: PRD 177
PASS  XT1 mount-pleasant: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 mount-pleasant: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 mount-pleasant: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 mount-pleasant: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 mount-pleasant: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 mount-pleasant: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 mount-pleasant: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 mount-pleasant: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {'no parcel key on the parcel layer': 1, 'below the minimum lot area for every 6+ form': 190} = 190 of 190 district parcels; 2 parcels without a district on the layer named
PASS  XT9 mount-pleasant: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-GC 60, PRDH-T1 57
PASS  XT1 new-canaan: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (64 briefs; districts ['BUSA', 'BUSB', 'BUSC'])
PASS  XT2 new-canaan: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (64/64)
PASS  XT3 new-canaan: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 new-canaan: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 new-canaan: one brief file per finder row and no orphan briefs (64 files, 64 rows)
PASS  XT6 new-canaan: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 new-canaan: release state matches town_release.json (released)
PASS  XT8 new-canaan: every parcel in a 6+ district is accounted for: 64 briefs + 0 yield-only + named set-asides {'Retail Zone (Village District), regulations as amended effective July 1, 2026: mixed-use dwelling units by Summary Review (§4.2.C.13), no unit on the first floor, and the code states no FAR (§4.4.A: None), no density and no coverage for the Retail Zone; transit community middle housing is capped at 9 units per property with coverage set by the §3.5.D residence table (§4.2.C.14; §4.4.A), not modeled: no lawful envelope is printable': 91, 'public / institutional / exempt': 6, 'under 6 units as-of-right': 26, 'below the minimum lot area for every 6+ form': 28} = 215 of 215 district parcels; 112 parcels without a district on the layer named
PASS  XT9 new-canaan: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: 600 412, 900 432, 730 48, 500 9, 700 23, 300 8, B-RE 1, 950 2, 850 8
PASS  XT1 new-castle: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['MFR-M'])
PASS  XT2 new-castle: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 new-castle: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 new-castle: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 new-castle: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 new-castle: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 new-castle: release state matches town_release.json (released)
PASS  XT8 new-castle: every parcel in a 6+ district is accounted for: 4 briefs + 0 yield-only + named set-asides {'B-R apartments only in buildings also used for nonresidential purposes, each unit 300 to 1,000 SF and no more than 30% of the building (H(6)(b)); no per-unit density and no coverage cap in the code, so yield turns on yards and parking not modeled here: not printable': 116, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 144, 'below the minimum lot area for every 6+ form': 38} = 302 of 302 district parcels; 2 parcels without a district on the layer named
PASS  XT9 new-castle: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: MFPD 315, B-RP 45, B-D 5, MFR-M/I-P 87
PASS  XT1 newark: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (1716 briefs; districts ['C-1', 'C-2', 'C-3', 'INST', 'MX-1', 'MX-2', 'MX-3', 'R-4', 'R-5', 'R-6', 'RDV-CO', 'RDV-FM-B', 'RDV-GEK', 'RDV-JF', 'RDV-JF-VB'])
PASS  XT2 newark: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (1716/1716)
PASS  XT3 newark: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 newark: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 newark: one brief file per finder row and no orphan briefs (1716 files, 1716 rows)
PASS  XT6 newark: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 newark: release state matches town_release.json (released)
PASS  XT8 newark: every parcel in a 6+ district is accounted for: 1716 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 288, 'lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)': 16, 'public / institutional / exempt': 433, 'below the minimum lot area for every 6+ form': 4174} = 6627 of 6627 district parcels; 65 parcels without a district on the layer named
PASS  XT9 newark: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-3 12329
PASS  XT1 north-castle: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (9 briefs; districts ['CB-A', 'R-MF', 'R-MF-A', 'R-MF-SS'])
PASS  XT2 north-castle: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (9/9)
PASS  XT3 north-castle: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 north-castle: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 north-castle: one brief file per finder row and no orphan briefs (9 files, 9 rows)
PASS  XT6 north-castle: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 north-castle: release state matches town_release.json (released)
PASS  XT8 north-castle: every parcel in a 6+ district is accounted for: 9 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 2, 'no parcel key on the parcel layer': 1, 'under 6 units as-of-right': 233, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 10} = 254 of 254 district parcels; 9 parcels without a district on the layer named
PASS  XT9 north-castle: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-MF-SCH 16
PASS  XT1 norwalk: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (161 briefs; districts ['CD-3', 'CD-3C', 'CD-3W', 'CD-4', 'CD-4W'])
PASS  XT2 norwalk: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (161/161)
PASS  XT3 norwalk: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 norwalk: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 7 recorded-sale context lines)
PASS  XT5 norwalk: one brief file per finder row and no orphan briefs (161 files, 161 rows)
PASS  XT6 norwalk: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 norwalk: release state matches town_release.json (released)
PASS  XT8 norwalk: every parcel in a 6+ district is accounted for: 161 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 35, 'no parcel key on the parcel layer': 2378, 'condominium units / common elements': 43, 'existing apartment buildings (class-411 equivalent)': 60, 'under 6 units as-of-right': 103} = 402 of 402 district parcels; 93 parcels without a district on the layer named
PASS  XT9 norwalk: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 ossining: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (21 briefs; districts ['OST:GB', 'OST:MF', 'OST:NC'])
PASS  XT2 ossining: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (21/21)
PASS  XT3 ossining: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ossining: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 1 recorded-sale context lines)
PASS  XT5 ossining: one brief file per finder row and no orphan briefs (21 files, 21 rows)
PASS  XT6 ossining: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 ossining: release state matches town_release.json (released)
PASS  XT8 ossining: every parcel in a 6+ district is accounted for: 21 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 23, 'public / institutional / exempt': 3, 'below the minimum lot area for every 6+ form': 686, 'under 6 units as-of-right': 12} = 745 of 745 district parcels; 2 parcels without a district on the layer named
PASS  XT9 ossining: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: OSV:NC-2 95, OSV:NC-1 48, OSV:CDD 26, OSV:PW-a 7, OSV:PW-b 45, OSV:VC 234, OSV:SP-n 33, OSV:PW-c 30, OSV:IR 9, OSV:P-O 60, OST:O-RM 7
PASS  XT1 pelham: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (32 briefs; districts ['Bus-1', 'Bus-2', 'Res M', 'Res M-1'])
PASS  XT2 pelham: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (32/32)
PASS  XT3 pelham: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 pelham: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 pelham: one brief file per finder row and no orphan briefs (32 files, 32 rows)
PASS  XT6 pelham: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 pelham: release state matches town_release.json (released)
PASS  XT8 pelham: every parcel in a 6+ district is accounted for: 32 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 6, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 70, 'existing apartment buildings (class-411 equivalent)': 7, 'under 6 units as-of-right': 15, 'below the minimum lot area for every 6+ form': 60} = 190 of 190 district parcels; 0 parcels without a district on the layer named
PASS  XT9 pelham: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 pleasantville: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (64 briefs; districts ['A-1'])
PASS  XT2 pleasantville: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (64/64)
PASS  XT3 pleasantville: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 pleasantville: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 4 recorded-sale context lines)
PASS  XT5 pleasantville: one brief file per finder row and no orphan briefs (64 files, 64 rows)
PASS  XT6 pleasantville: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 pleasantville: release state matches town_release.json (released)
PASS  XT8 pleasantville: every parcel in a 6+ district is accounted for: 64 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 10, 'no parcel key on the parcel layer': 4, 'public / institutional / exempt': 16, 'below the minimum lot area for every 6+ form': 170, 'under 6 units as-of-right': 26} = 286 of 286 district parcels; 0 parcels without a district on the layer named
PASS  XT9 pleasantville: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-O 74, R-PO 23, RO-2 32
PASS  XT1 ridgefield: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (0 briefs; districts [])
PASS  XT2 ridgefield: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (0/0)
PASS  XT3 ridgefield: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 ridgefield: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 ridgefield: one brief file per finder row and no orphan briefs (0 files, 0 rows)
PASS  XT6 ridgefield: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 ridgefield: release state matches town_release.json (HELD: not live until Muse verifies and Nikko releases)
PASS  XT8 ridgefield: every parcel in a 6+ district is accounted for: 0 briefs + 0 yield-only + named set-asides {} = 0 of 0 district parcels; 0 parcels without a district on the layer named
PASS  XT9 ridgefield: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: none
PASS  XT1 rye: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (82 briefs; districts ['B-2', 'RA-1', 'RA-2', 'RA-3', 'RA-4'])
PASS  XT2 rye: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (82/82)
PASS  XT3 rye: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 rye: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 rye: one brief file per finder row and no orphan briefs (82 files, 82 rows)
PASS  XT6 rye: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 rye: release state matches town_release.json (released)
PASS  XT8 rye: every parcel in a 6+ district is accounted for: 82 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 56, 'public / institutional / exempt': 17, 'under 6 units as-of-right': 352} = 507 of 507 district parcels; 12 parcels without a district on the layer named
PASS  XT9 rye: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B-1 164, RA-5 2, RFWP 23
PASS  XT1 scarsdale: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (26 briefs; districts ['Business A', 'PUD-1.0', 'VCO-0.8', 'VCO-2.0', 'VCR-2.0'])
PASS  XT2 scarsdale: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (26/26)
PASS  XT3 scarsdale: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 scarsdale: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 scarsdale: one brief file per finder row and no orphan briefs (26 files, 26 rows)
PASS  XT6 scarsdale: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 scarsdale: release state matches town_release.json (released)
PASS  XT8 scarsdale: every parcel in a 6+ district is accounted for: 26 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 7, 'under 6 units as-of-right': 85} = 118 of 118 district parcels; 25 parcels without a district on the layer named
PASS  XT9 scarsdale: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: B-P 2, Bus C 1, Residence C 2
PASS  XT1 sleepy-hollow: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (93 briefs; districts ['C-2', 'R-5'])
PASS  XT2 sleepy-hollow: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (93/93)
PASS  XT3 sleepy-hollow: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 sleepy-hollow: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 sleepy-hollow: one brief file per finder row and no orphan briefs (93 files, 93 rows)
PASS  XT6 sleepy-hollow: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 sleepy-hollow: release state matches town_release.json (released)
PASS  XT8 sleepy-hollow: every parcel in a 6+ district is accounted for: 93 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 38, 'public / institutional / exempt': 14, 'no parcel key on the parcel layer': 3, 'under 6 units as-of-right': 440, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 2} = 587 of 587 district parcels; 2 parcels without a district on the layer named
PASS  XT9 sleepy-hollow: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: C-1 50, UNZONED 7, W 1, SPR 1
PASS  XT1 somers: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (2 briefs; districts ['PH'])
PASS  XT2 somers: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (2/2)
PASS  XT3 somers: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 somers: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 somers: one brief file per finder row and no orphan briefs (2 files, 2 rows)
PASS  XT6 somers: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 somers: release state matches town_release.json (released)
PASS  XT8 somers: every parcel in a 6+ district is accounted for: 2 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 4, 'public / institutional / exempt': 1, 'under 6 units as-of-right': 6} = 13 of 13 district parcels; 4 parcels without a district on the layer named
PASS  XT9 somers: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: MFR-BP 6, NS 68, BC 10, CS 10, MFR-H 122
PASS  XT1 stamford: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (553 briefs; districts ['C-B', 'C-C', 'C-G1', 'C-G2', 'C-I', 'C-L', 'C-N', 'NX-D', 'R-5', 'R-H', 'R-HD', 'R-MF', 'RM-1', 'TCD-D', 'V-C1', 'V-C2'])
PASS  XT2 stamford: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (553/553)
PASS  XT3 stamford: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 stamford: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 18 recorded-sale context lines)
PASS  XT5 stamford: one brief file per finder row and no orphan briefs (553 files, 553 rows)
PASS  XT6 stamford: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 stamford: release state matches town_release.json (released)
PASS  XT8 stamford: every parcel in a 6+ district is accounted for: 553 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 105, 'condominium units / common elements': 164, 'existing apartment buildings (class-411 equivalent)': 127, 'under 6 units as-of-right': 1377, 'below the minimum lot area for every 6+ form': 2168} = 4494 of 4494 district parcels; 24 parcels without a district on the layer named
PASS  XT9 stamford: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: NO-RECORD 64, CMC 15, M-L 130, HT-D 11, MX-D 29, P-D 6, MRD-D 8, HCD-D 6, M-D 5, C-WD 15, SRD-N 1, SRD-S 13, DW-D 5
PASS  XT1 tarrytown: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['M-1', 'M-2'])
PASS  XT2 tarrytown: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 tarrytown: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 tarrytown: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 tarrytown: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 tarrytown: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 tarrytown: release state matches town_release.json (released)
PASS  XT8 tarrytown: every parcel in a 6+ district is accounted for: 4 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 368, 'public / institutional / exempt': 4, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'under 6 units as-of-right': 293} = 670 of 670 district parcels; 14 parcels without a district on the layer named
PASS  XT9 tarrytown: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: RR 159, GB 55, WGBD 246, ID 15
PASS  XT1 tuckahoe: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (4 briefs; districts ['AP 3'])
PASS  XT2 tuckahoe: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (4/4)
PASS  XT3 tuckahoe: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 tuckahoe: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 tuckahoe: one brief file per finder row and no orphan briefs (4 files, 4 rows)
PASS  XT6 tuckahoe: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 tuckahoe: release state matches town_release.json (released)
PASS  XT8 tuckahoe: every parcel in a 6+ district is accounted for: 4 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 506, 'public / institutional / exempt': 3, 'below the minimum lot area for every 6+ form': 84} = 597 of 597 district parcels; 0 parcels without a district on the layer named
PASS  XT9 tuckahoe: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: UNZONED 8
PASS  XT1 weehawken: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (11 briefs; districts ['R/B-1', 'R/B-2'])
PASS  XT2 weehawken: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (11/11)
PASS  XT3 weehawken: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 weehawken: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 0 recorded-sale context lines)
PASS  XT5 weehawken: one brief file per finder row and no orphan briefs (11 files, 11 rows)
PASS  XT6 weehawken: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 weehawken: release state matches town_release.json (released)
PASS  XT8 weehawken: every parcel in a 6+ district is accounted for: 11 briefs + 0 yield-only + named set-asides {'lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)': 11, 'existing apartment buildings (class-411 equivalent)': 18, 'public / institutional / exempt': 7, 'under 6 units as-of-right': 19, 'below the minimum lot area for every 6+ form': 126} = 192 of 192 district parcels; 1603 parcels without a district on the layer named
PASS  XT9 weehawken: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: R-5 19
PASS  XT1 westport: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (182 briefs; districts ['BCD', 'BCD/H', 'BPD', 'CPD', 'DDD2', 'DDD3', 'DDD4', 'GBD', 'GBD/S', 'HSD', 'RBD', 'RORD1', 'RORD2', 'RORD3', 'RPOD'])
PASS  XT2 westport: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (182/182)
PASS  XT3 westport: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 westport: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 5 recorded-sale context lines)
PASS  XT5 westport: one brief file per finder row and no orphan briefs (182 files, 182 rows)
PASS  XT6 westport: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 westport: release state matches town_release.json (released)
PASS  XT8 westport: every parcel in a 6+ district is accounted for: 182 briefs + 0 yield-only + named set-asides {'public / institutional / exempt': 11, 'condominium units / common elements': 9, 'existing apartment buildings (class-411 equivalent)': 6, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 4, 'under 6 units as-of-right': 165} = 377 of 377 district parcels; 553 parcels without a district on the layer named
PASS  XT9 westport: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: AAA_A 20, AA_A 74, GBD/A 51, BPD/A 11, B_A 3, PRD_AAA 1, B_AA 5, RORD2_A 3, AGBDIHZ 1, AAA_AA 8, RBD_A 4, A/GBDIHZ 2, GBD_AA 2, DDD2_A 1, GBD_RBD 2, GBD_A_B 1, HSD_A 1, CPD_AA 1
PASS  XT1 yorktown: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot (15 briefs; districts ['R-3'])
PASS  XT2 yorktown: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied (15/15)
PASS  XT3 yorktown: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed
PASS  XT4 yorktown: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only (0 active asks, 2 recorded-sale context lines)
PASS  XT5 yorktown: one brief file per finder row and no orphan briefs (15 files, 15 rows)
PASS  XT6 yorktown: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input (0 defective)
PASS  XT7 yorktown: release state matches town_release.json (released)
PASS  XT8 yorktown: every parcel in a 6+ district is accounted for: 15 briefs + 0 yield-only + named set-asides {'existing apartment buildings (class-411 equivalent)': 695, 'units on a shared common lot (one polygon, several parcel keys: condo / association)': 1, 'public / institutional / exempt': 3, 'under 6 units as-of-right': 55} = 769 of 769 district parcels; 1 parcels without a district on the layer named
PASS  XT9 yorktown: every district code on the parcel join is ledgered (firm, excluded or held with a reason); held: T 2, CR 5, RSP-1 1013, C-2R 87
PASS  XT-TR clifton: 21307 traced districts, none under the 80% share rule (0 found), every code classified (unknown: []), basis labeled; a seeded 61% assignment is caught
PASS  XT-TR edgewater: 4291 traced districts, none under the 80% share rule (0 found), every code classified (unknown: []), basis labeled; a seeded 61% assignment is caught
PASS  XT-TR fort-lee: 8105 traced districts, none under the 80% share rule (0 found), every code classified (unknown: []), basis labeled; a seeded 61% assignment is caught
PASS  XT10 town unit counts (Muse, Dec 18): every town brief either cites the town's lawful count rule or labels the count 'design scenario @795 SF avg gross (not an as-of-right count)' with the lawful count named open (18528 briefs; 0 bad); 3531 lot-per-unit counts recomputed from the printed lot (0 off by more than 1); a seeded bare count is refused by the schema: True
PASS  XT-CAP unit caps cap units only: 0 cap-bound briefs carry the lawful envelope BSF
PASS  XT-DENS density rules limit units only: 3606 density-count briefs carry the lawful envelope BSF or a labeled design figure
PASS  XT-Y yield-only form: 6 yield-only briefs recompute their lawful count, carry no price math and stay out of the priced finder; seeded ceiling line refused
== ui_test.py
PASS  UI1 every finder row is reachable from search by its print key (18528 town rows + 159 Bronx briefs; print keys unique across towns)
PASS  UI2 every lot page carries its finder row's units, BSF and status unchanged
PASS  UI3 Decide excludes HELD sites and NYC lots without a live map read (rule in the page's Decide filter)
PASS  UI4 the helper answers only from data.json and the owner / developer index files (the platform's own outputs) and says 'Not in the platform' otherwise; no outside data source
PASS  UI5 owner / developer index: 192,412 names, 324,543 records from 38 sources; the best-known names return records: LUMAJ 391, TINAJ 129, RROKU 432, WESTORCHARD 36
PASS  UI6 address normalization: the fixed cases pass, and the page's JS gives the same result as the builder on 756 addresses (MV ',E' style, ordinals, SO/SOUTH, AV/AVENUE)
PASS  UI7 address and name matching: 7 address cases ('8 First Ave' finds the roll's '8 FIRST AV ,S'; a wrong house number does not) and 4 name cases ('Marsha Jackson' finds 'JACKSON, MARSHA') give the expected result in the builder and identically in the page's JS
== finder_helper_test.py
PASS  FH1 address search: '8 First Ave', the roll form '8 FIRST AV ,S' and '8 First Ave Mount Vernon' each open the 8 First Ave lot page (3/3); '1720 boone avenue bronx' opens the Boone lot
PASS  FH2 name search is word-order tolerant ('Marsha Jackson' finds 'JACKSON, MARSHA'), and 3914 Laconia Ave returns its tracked-not-briefed Bronx finder rows
PASS  FH3 127 Downing St (listing no longer active) opens off-market with its opening offer ($80-$100) and ceilings ($125 max, $120 standard) and no ask: an inactive ask comes off (Nikko, Dec 14); it is not among 'passing sites in Yonkers'
PASS  FH4 the not-found answer names exactly what was searched; town cards read 'sites' with the priced count beside it; no page errors (0)
PASS  FH5 an expansion-town address (15 Olean St, Norwalk) loads the town shards on demand and opens its HELD lot page
PASS  FH6 a town carried as a verified negative answers for every parcel: '92 Half Mile Road Darien' opens its parcel page with the town-wide answer, basis and verification (got #ans-1: '92 HALF MILE ROAD\n\nDarien · parcel 02-024-00\n\nAnswer\nTOWN-WIDE: zero as-of-right 6+ routes (verified negative)\nWhy\nevery')
== schema_test.py
PASS  TS1 every built finder row passes the closed town-stage schema (18528 rows, 53 towns; failing: [])
PASS  TS2 every built brief passes the text rules: two-lines, ceiling (max) and opening-offer lines, no retired wording ($125-approvals tier; $120 / $125 as an offer), $200-250 band, named open items, no rent / tax / NOI / debt input (18528 briefs; failing: [])
PASS  TS3 rule 1: a price basis outside LIVE ASK / BROKER-CONFIRMED / NO ACTUAL PRICE is rejected (a recorded sale is not a basis) (negative test: 4/4 seeded violations rejected)
PASS  TS4 rule 2: off-market carries no price input; a recorded sale is display-only, with no $/BSF, band or verdict; ceiling and opening offer are the two-lines math (negative test: 8/8 seeded violations rejected)
PASS  TS5 rule 2: two lines (Dec 18, as clarified): the ceiling (max) is BSF x $125 with the standard ceiling BSF x $120 alongside and the opening offer BSF x $80-$100; the $125-approvals tier and $120 / $125 as an offer cannot be written (negative test: 10/10 seeded violations rejected)
PASS  TS6 rule 3: hard cost outside $200-250/SF cannot be emitted (negative test: 4/4 seeded violations rejected)
PASS  TS7 rule 4: no rent, tax, NOI or debt field or input at the town stage (negative test: 5/5 seeded violations rejected)
PASS  TS8 rule 5: a missing input is a named open item, never a blank, template, average or proxy (negative test: 5/5 seeded violations rejected)
PASS  TS9 rule 6: both town builds (expansion_town.py and the six towns' town_price.py) construct every price through town_schema.price_fields and validates every row and brief before writing it (one violation stops the build); the Finder build refuses to publish over any acceptance FAIL
PASS  TS10 a brief's ceilings and opening offer are identical with and without its recorded sale: price_fields takes no recorded-sale input (['bsf', 'ask', 'basis']); recomputed without the sale on all 990 briefs that carry one, 0 differ []
PASS  TS11 fail-closed publishing: ui/publish_gate.py passes only a committed acceptance run with 0 FAIL and no uncommitted rule or engine change; seeded with one FAIL it blocks and names the failing check
== guard_test.py
PASS  G1a no platform script truncates an output before its replacement exists: 49 Python and 16 JavaScript files scanned; every write goes through guard.atomic_open / atomic_write / writeAtomic (none found)
PASS  G1b every delete in a platform script is a reviewed staging / scratch / stale-marker removal (12 reviewed); unreviewed: none
PASS  G1c full_run.sh no longer deletes the briefs before regenerating them; regen_briefs.sh builds in staging and swaps
PASS  G2 every BOUNTY engine / snapshot step in 13 workflows runs under guard.py run <job> (32 jobs in jobs.json); every commit step asks commit-ok first; full_run wraps itself (bare [], unknown [], commits [])
PASS  G3a seeded balloon (board.csv 1,000 -> 31,805 rows): the job stopped before doing work (exit 3, command never ran), outputs byte-identical, the report names the input, both sizes and the likely cause, the run record says STOPPED, commit-ok refuses
PASS  G3b the same growth with a named reason in input_reasons.json runs, and the reason prints in the run's report
PASS  G3c an input change inside the 25% rule (31,805 -> 30,000 rows) does not stop the job
PASS  G3d derived lists trip the same way: the snapshot board at 1,072 lots, then a seeded 31,805, stops the snapshot (the 5,000 cap is the first instance; town universes use the same call)
PASS  G3e build.py keeps the 5,000-lot cap and adds the 25% board guard, both checked before any dataset is fetched
PASS  G4a seeded regeneration crash: the real brief engine run out of memory (Node heap limited to 24 MB, exit 134) leaves all 164 prior briefs, index.json and briefs.csv byte-identical; staging dropped
PASS  G4b a job that empties its output file, deletes its output folder's files and then aborts is rolled back: every output byte-identical, the run fails
PASS  G4c a job that exits 0 but leaves a required output empty fails and is rolled back
PASS  G4d an empty staging build and a 60% collapse are refused by guard.commit_dir (Python: town briefs, Finder, tiles) and commitDir (JavaScript: off-market top); the live folder stays byte-identical
PASS  G5 seeded changes to shared inputs (a file resized 50 -> 60 rows, a file added, a file removed) appear in the next run's input-diff section, the first section of its stdout and of its committed record bounty/data/guard/runs/<job>.md, with sizes
PASS  G5b the acceptance record opens with the full run's input diff and size check (this run's section is in place)
GUARD TESTS: PASS
== scope_test.py
PASS  SC1/SC3 all 53 scope entries agree with the repo (state, rules path, briefs, release; no stale 'UNBUILT'; gaps carry routes): none
PASS  SC2 every town with rules or briefs in the repo (53) has a scope entry; missing: none
PASS  SC4 negative: a seeded stale entry (Montclair marked UNBUILT, as the Dec 15 watch found it) is caught
SCOPE TESTS: PASS
== doctrine_test.py
PASS  DR1 no recorded sale is a verdict input: Bronx brief price kinds ['ask', 'broker-confirmed']; Bronx finder price = the ask alone, no deed amount and (Dec 17) no DOF proxy; town price_fields(bsf, ask, basis) takes no sale
PASS  DR1 negative: a seeded recorded-sale price in the Bronx brief and a seeded deed-amount reference in the finder are both caught
PASS  DR2 no listed site is discarded on price: every priceable resolved Bronx listing, on its full lot set (48 resolved, 16 with an ask above the $125 ceiling) is in the finder with its ceilings ($125 max, $120 standard) and $80-$100 opening offer; all 2 town rows with an ask carry both ceilings, the opening band and a band (gaps: none)
PASS  DR2 negative: a seeded finder that drops one over-screen listing (2049020075) is caught
PASS  DR3 two-lines labels (Dec 18): no Bronx brief or listing carries HOLD, FAIL, PASS or OVER-ASK as its screen; bands are OFFERABLE / IN-SCREEN / OVER-SCREEN (21 briefs above $125, 44 banded listings) (bad: none)
PASS  DR3 negative: a seeded OVER-ASK verdict / PASS screen is caught
PASS  DR4 retired wording (Dec 18, as clarified): no Bronx brief, brief field or listing states the $125-approvals tier or presents $120 / $125 as an offer (164 briefs read) (bad: none)
PASS  DR4 negative: a seeded $125-approvals figure and '$125 as an offer' text are caught
PASS  DR5 DOF assessed value is not a price input: no off-market finder row carries a price, $/BSF or under-line figure (12,970 rows); the R4A/R5 screen is ranked by units, not assessed value; the off-market batch neither filters nor ranks on it (bad: none)
PASS  DR6 F3 admits filed teardown targets: no open offmarket.csv target is excluded for its built ratio; 4 enter as teardowns with the ratio printed (26 Bruckner: uilt FAR 3.02 of standard 6.02 = 50% built; counted full-lot; 250 Willis: built FAR 1.58 of standard 2.2 = 72% built; counted full-lot) (excluded: none)
PASS  DR7 the ladder (Dec 22): every Bronx brief with a ceiling prints the ask, the ceiling at $125 / $120 and the $110, $100, $90 and $80/BSF rungs, each against the ask (discount, headroom, or none off-market), and the ZR §23-52 units, recomputed from its own BSF (159 briefs; bad: none)
DOCTRINE TESTS: PASS
== append_test.py
PASS  AP1 a complete 2-part batch appends exactly its 3 rows (CRLF kept), records the growth as a named reason (to 5 rows), writes the ledger and removes the batch
PASS  AP2 every seeded defect is refused with the target byte-identical and the batch kept: missing part ✓, header differs ✓, wrong column count ✓, row count differs ✓, duplicate key ✓, target outside the allowed list ✓
PASS  AP3 the inbox-append workflow runs the route under the guard (byte-identical rollback on failure) and commits only after commit-ok
APPEND TESTS: PASS
== units_test.py
PASS  UV1 finder_candidates.csv lawful max and design @795 per lot set: 13015 figures checked, 0 wrong
PASS  UV2 finder_lowdensity.csv standard and QRS tiers: 62365 figures checked, 0 wrong
PASS  UV3 Bronx briefs (164) unit-basis lines, tier lines and 795 labels: 2359 figures checked, 0 wrong
FAIL  UV4 offmarket.csv + evaluated.csv NYC computed_units (lawful, labeled; FAIL-ZONING exemption guarded): 733 figures checked, 4 wrong; first: evaluated.csv 2026-12-28 4210 Edson Ave: 4,567 SF -> 7 (want 6)
PASS  UV5 listings.csv intake notes (lawful max on governing BSF): 41 figures checked, 0 wrong
PASS  UV6 zoning.csv envelope notes: 53 figures checked, 0 wrong
PASS  UV7 big_sites_lawful.csv (standard and affordable tiers, ceiling, land $/unit): 168 figures checked, 0 wrong
PASS  UV8 deal_inputs.csv modeled design counts labeled: 1 figures checked, 0 wrong
PASS  UV9 §12-10 special density areas print 'no §23-52 cap' (Manhattan CD 1-8, Special Downtown Brooklyn District; a Bronx lot is not one)
PASS  UV10a engine seeds: wide strips on every verified-wide frontage (front, corner cross street, through-lot rear), overlap once, no strip for an unverified width; every tier names each frontage: 12 figures checked, 0 wrong
PASS  UV10b every Bronx brief, zoning.csv envelope note and Bronx intake note names the FAR row that governed; no wide-street FAR as upside: 253 figures checked, 0 wrong
PASS  UV11 evaluated.csv + offmarket.csv: no design-scenario or route-cap figure sits in computed_units (Dec 26 ruling): 1165 figures checked, 0 wrong
units_test: FAILED (1 failing)
FAIL  units_test.py exited 1:  (no silent failures)
== legit_audit.py
PASS  LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (White Plains 361, Mount Vernon 121, New Rochelle 576, Yonkers 3099, Peekskill 12, Port Chester 568)
PASS  LA2 developers: the best-known names return their real records, sampled records re-found in the source files: LUMAJ: 44 names, 391 records (DOB filing (Bronx) 187; RROKU trade footprint (wave 2, DOB NOW Approved Permits (rbx6-tga4)): owner who used Gjovan Rroku's firm 46; Sub / team extraction wave 2 (DOB Permit Issuance ipu4-2q9a, Dec 18): permittee 46; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 40; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 39; Owner of record (NYS 2025 roll, Yonkers) 12; Owner of record (MapPLUTO, Bronx) 11; RROKU trade footprint (wave 2, DOB Permit Issuance (ipu4-2q9a)): owner who used Gjovan Rroku's firm 4; Sub / team extraction (Muse, DOB records, Dec 12): GC 3; Sub / team extraction (Muse, DOB records, Dec 12): other trade 2; Owner of record (NYS 2025 roll, White Plains) 1); 6 of 6 sampled records re-found in source | TINAJ: 26 names, 129 records (DOB filing (Bronx) 30; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 21; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 20; Sub / team extraction wave 2 (DOB Permit Issuance ipu4-2q9a, Dec 18): permittee 19; RROKU trade footprint (wave 2, DOB NOW Approved Permits (rbx6-tga4)): owner who used Gjovan Rroku's firm 18; Owner of record (NYS 2025 roll, Yonkers) 8; Owner of record (MapPLUTO, Bronx) 5; Sub / team extraction (Muse, DOB records, Dec 12): other trade 5; RROKU trade footprint (wave 2, DOB Permit Issuance (ipu4-2q9a)): owner who used Gjovan Rroku's firm 2; Owner of record (NYS 2025 roll, New Rochelle) 1); 6 of 6 sampled records re-found in source | RROKU: 7 names, 432 records (RROKU trade footprint (wave 2, DOB NOW Approved Permits (rbx6-tga4)) 386; RROKU trade footprint (wave 2, DOB Permit Issuance (ipu4-2q9a)) 25; Sub / team extraction wave 2 (DOB Permit Issuance ipu4-2q9a, Dec 18): permittee 10; Owner of record (MapPLUTO, Bronx) 5; Owner of record (NYS 2025 roll, Yonkers) 3; DOB filing (Bronx) 3); 6 of 6 sampled records re-found in source | WESTORCHARD: 1 names, 36 records (DOB filing (Bronx) 16; Sub / team extraction (Muse, DOB records, Dec 12): owner / developer 10; Sub / team extraction (Muse, DOB records, Dec 12): owner/developer 10); 6 of 6 sampled records re-found in source
PASS  LA3 prices: all 1 town acquisitions trace to their market source, a recorded arm's-length whole-parcel sale row or a listing ask (same price and date: 0 asks), and their $/BSF recomputes
PASS  LA4 Bronx verdicts rest only on market prices (Nikko's ruling, Dec 13): price bases {'NO': 99, 'ask': 58, 'broker-confirmed': 2}; verdicts on the lot's own ceiling 0, on an offer letter 0; 99 lots NO ACTUAL PRICE with ceiling and opening-offer math only, no band, no price
PASS  LA5 gates: 1 READ labels each point at a logged session in live_map_reads.json; 59 NOT READ have none
PASS  LA6 towns: every lot sits in a district its town's own code ledger reads and cites
PASS  LB sample traced end to end: 72 lots (White Plains 12, Mount Vernon 12, New Rochelle 12, Yonkers 12, Peekskill 12, Port Chester 12); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on 72 (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)
PASS  LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)
PASS  LM-1 White Plains Envelope tab: governing rule and district basis present on 361 of 361 lots (was empty on all 361: the builder read the wrong column)
PASS  LM-2 Bronx records: lot size missing 0, class missing 0, district not a real zoning district 0 of 159 (now read from MapPLUTO per BBL, summed or joined for assemblies)
PASS  LM-3 lots with no address or owner: 3009 flagged 'searchable by print key only' with the reason (Bridgeport, Bronxville, Clifton, Edgewater, Fort Lee, Greenwich, Hoboken, Jersey City, Larchmont, Mamaroneck, Montclair, Mount Kisco, Mount Vernon, Newark, North Castle, Norwalk, Ossining, Rye, Scarsdale, Stamford, Weehawken, Yorktown); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged
PASS  LM-4 build stamp reads the committed acceptance aggregate: "TOTAL: 829 PASS / 0 FAIL (counted from the lines above; code" (was '== ui_test.py': it read the last line of a file still being written)
PASS  LM-5 Decide says plainly: "Bronx: 0 of 20 PURSUE lots can be decided today. All of them still need a live map read. The only lot read live so far (1720 BOONE AVENUE) is PASS."
PASS  LN no-blanks gate: every field of all 18693 lots is populated from its source, or is a named open item with its route (3128 MISSING items, each with a route); blanks or placeholders: 0
PASS  LD developer extraction wired into the index: 2 files (inbox/sub-extraction-2026-12-12/team.csv, inbox/sub-extraction-2026-12-12/projects.csv); 2,850 index records from it; 313 of 313 named firms / persons in the team file searchable
== evaluated_live_test.py
PASS  EL known pairs retired (681 Tremont Ave, 2443 Poplar St: dead WORKS rows behind their DOES NOT WORK corrections): 23 rows superseded of 776
PASS  EL every superseded row has a later superseding row for the same property
PASS  EL nothing removed: live + superseded = rows in the file: 753 + 23 = 776
PASS  EL seeded: an unmarked repeat retires nothing; a correction dated before its predecessor retires nothing; a dated correction retires its predecessor: got {5: 6}
== map_test.py
PASS  search '1337 Inwood Ave' resolves  — 1337 INWOOD AVENUE BBL 2028640021
PASS  1337 Inwood Ave panel descriptor matches MapPLUTO (district R8A, 12,696 SF)  — panel: 'R8A 12,696 SF' / 12,696 SF
PASS  1337 Inwood Ave standard ZFA 76,430  — 76,430
PASS  1337 Inwood Ave verdict shown
PASS  1337 Inwood Ave pipeline sources match the CSVs  — page ['letters_log.csv', 'offmarket.csv'] vs CSV ['letters_log.csv', 'offmarket.csv']
PASS  search '121 E 169th St' resolves  — 121 EAST 169 STREET BBL 2028390081
PASS  121 E 169th St panel descriptor matches MapPLUTO (district R8, 4,200 SF)  — panel: 'R8 4,200 SF' / 4,200 SF
PASS  121 E 169th St standard ZFA 30,240  — 30,240
PASS  121 E 169th St verdict shown
PASS  121 E 169th St pipeline sources match the CSVs  — page ['letters_log.csv', 'offmarket.csv'] vs CSV ['letters_log.csv', 'offmarket.csv']
PASS  search '458 Southern Blvd' resolves  — 458 SOUTHERN BOULEVARD BBL 2026000030
PASS  458 Southern Blvd panel descriptor matches MapPLUTO (district R7X, 16,746 SF)  — panel: 'R7X 8,438 SF + M1-2 8,308 SF' / 16,746 SF
PASS  458 Southern Blvd verdict shown
PASS  458 Southern Blvd pipeline sources match the CSVs  — page ['listings.csv', 'screen.csv', 'zoning.csv'] vs CSV ['listings.csv', 'screen.csv', 'zoning.csv']
PASS  search '745 E 180th St' resolves  — 745 EAST 180 STREET BBL 2030960009
PASS  745 E 180th St panel descriptor matches MapPLUTO (district R7-1, 2,713 SF)  — panel: 'R7-1 2,713 SF' / 2,713 SF
PASS  745 E 180th St verdict shown
PASS  745 E 180th St pipeline sources match the CSVs  — page ['listings.csv', 'screen.csv', 'zoning.csv'] vs CSV ['listings.csv', 'screen.csv', 'zoning.csv']
PASS  E 180th assemblage renders one merged envelope  — lots ['2030960009', '2030960008', '2030960006']
PASS  E 180th assemblage combined ZFA 31,358  — 31,358
PASS  combined ceiling and opening offer shown
PASS  no city-server calls (snapshot only)
PASS  no page errors
```

## Aggregate

TOTAL: 828 PASS / 2 FAIL (counted from the lines above; code 75378d1464, clean committed tree for engine, envelope and rules at run start)
