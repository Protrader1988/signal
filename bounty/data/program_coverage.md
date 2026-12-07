# BOUNTY program coverage (Job 11)

Generated 2026-12-07 05:24 UTC from bounty/engine/subsidy_params.json. 50 programs: 10 PRICED, 14 STRUCTURE-ONLY, 19 FLAGGED, 7 MISSING. The table is the deliverable, not a claim of completeness: a program that cannot be sourced stays here as MISSING with its reason.

Status key: PRICED = enters the stack math from sourced parameters. STRUCTURE-ONLY = sourced rules, but a needed input is MISSING or the program is not confirmed current. FLAGGED = belongs to a lane no current brief is in, or is expired / terminated / VERIFY. MISSING = the program's own terms were not sourced.

## A. Abatements / exemptions

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| 485-x (Options A/B; C small; very-large Zone A/B) | PRICED | B1 / any rental | - | RPTL §485-x (nysenate.gov) | 2026-12-07 | priced in every brief; wage premium at 100+ units is Nikko's cost figure |
| 420-c exemption (LIHTC projects) | STRUCTURE-ONLY | LIHTC lane | requires: HDFC or non-profit-controlled owner participating in federal LIHTC; NCF: 420-c needs 70%+ units funded with LIHTC | RPTL §420-c (law.justia.com 2019 text); HPD 420-c page (nyc.gov/site/hpd/services-and-information/tax-incentives-420-c.page) | 2026-12-07 | rides on LIHTC: does not price while LIHTC equity price is MISSING |
| Article XI (PHFL) exemption | STRUCTURE-ONLY | HDFC / HPD-subsidized lane | term_years_max: 40; form: complete or partial exemption; request originates from the HPD loan program; City Council resolution; HDFC owner | HPD Article XI page (nyc.gov/site/hpd/services-and-information/tax-incentives-article-xi.page) | 2026-12-07 | discretionary and tied to an HPD subsidy program, none of which prices yet |
| PILOT | STRUCTURE-ONLY | record-dependent | - | program structure only | 2026-12-07 | prices only where a PILOT is on record; none for any Bronx brief |
| 467-m (commercial-to-residential conversions) | FLAGGED | conversion lane | affordable_share: 0.25; weighted_avg_ami: 80; max_bands: 3; band_max_ami: 100; min_share_at_40: 0.05 | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 | conversion lane only: every current brief is ground-up new construction |

## B. Zoning value

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| MIH Options 1, 2, 3 (Deep Affordability), 4 (Workforce) | PRICED | MIH areas | note: ZR §27-131 (2024) names Options 1-4; 'Deep Affordability' and 'Workforce' are the pre-2024 names of the 20%@40% and 30%@115% options, which match Options 3 and 4 term for term | ZR §27-131(a)(3)-(5) | 2026-12-07 | Options 1-3 price; Option 4 needs bands above 100% AMI that rent_schedule.csv does not publish |
| UAP | PRICED | R6-R10 outside MIH | - | ZR §27-11; HPD UAP Fact Sheet 2025 | 2026-12-07 | priced |
| Legacy Inclusionary Housing designated areas (per lot) | MISSING | zoning | - | DCP Inclusionary Housing designated areas layer | 2026-12-07 | the per-lot designation layer is not in the snapshot: per-lot read not done |

## C. Credits

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| 4% LIHTC + tax-exempt bonds | PRICED | B2 / JOHN | - | IRC §42; P.L. 119-21 | 2026-12-07 | priced on HDC 2026 Series G/H sale rates (OS June 11, 2026), HDC NC sheet terms incl. 80% LTV, 1.50% COI, 50 bp MIP, reserves; 25% bond test and $525,000 / $675,000 basis caps (QAP Feb 23, 2026) |
| 9% LIHTC (HCR / HPD rounds) | PRICED | B2 / MICHAEL | hcr_slihc_per_unit_nyc: 31500 | Novogradac (published survey): https://novogradac-media.novogradac.diviocloud.net/resource-centers/affordable-housing-tax-credits/lihtc-equity-pricing-trends (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv); HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | priced as a calendar-gated SCENARIO only (if awarded): equity at the NATIONAL $0.81 (Novogradac Sept 2026); HCR NYC caps $35,000/unit and $2.8M/project annual; 2027 round dates MISSING, so never an assumed award |
| NYS State LIHC | MISSING | 9% lane | per_unit_max_nyc: 31500 | HCR 2025 9% LIHTC term sheet (per residential unit maximum, NYC: up to $31,500) | 2026-12-07 | credit pricing MISSING; awarded only through the competitive round |
| Brownfield Cleanup Program credits | MISSING | flagged lots | - | NYS DEC Environmental Remediation Sites (data.ny.gov c6ci-rzpg) | 2026-12-07 | snapshot step added to build.py; until it lands no lot can be flagged, and credit amounts are site-specific |
| Federal historic tax credit (20%, IRC §47) | FLAGGED | landmark lane | - | IRC §47 | 2026-12-07 | applies only to certified rehabilitation of historic structures: flags lots with a landmark or historic district; ground-up new construction does not qualify |
| NYS historic tax credit | FLAGGED | landmark lane | - | NYS Tax Law (state historic credit) | 2026-12-07 | same lane as the federal credit |
| 48E clean electricity ITC (solar) | FLAGGED | energy | - | P.L. 119-21; IRS / statute summaries (construction must begin by July 4, 2026 or be placed in service before Jan 1, 2028) | 2026-12-07 | EXPIRED for these deals: none began construction by July 4, 2026, and none can be placed in service before 2028 |
| Geothermal heat pump credit (IRC §48) | FLAGGED | energy | - | P.L. 119-21 summaries (no change to the current-law phase-out) | 2026-12-07 | VERIFY: the post-2025 rate schedule was not read from the statute |
| 45L new energy-efficient home credit | FLAGGED | energy | - | IRS FS-2025-05 (Aug 21, 2025) | 2026-12-07 | TERMINATED: not allowed for homes acquired after June 30, 2026 |
| 179D energy-efficient buildings deduction | FLAGGED | energy | - | IRS FS-2025-05 | 2026-12-07 | TERMINATED: not allowed where construction begins after June 30, 2026 |

## D. HDC / HPD shelf

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| ELLA (HDC bonds + HPD subsidy) | FLAGGED | B2 | hpd_subsidy_per_unit: 100% LIHTC 122500; 80% LIHTC 137500 | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ella-term-sheet-hpd.pdf | 2026-12-07 | SUPERSEDED: HPD ELLA sheet (3.10.2020) by NCF July 2025 (ELLA Options are NCF Table 2 tiers); HDC's ELLA sheet ($15M) by the HDC NC sheet (Nov 2024) |
| Mix & Match (mixed income) | FLAGGED | B2 mixed income | subsidy_per_unit_by_tier: 27% 192500; 37% 165000; 47% 137500; 57% 107500; 67% 72500; 77% 45000; 90% 137500; 100% 105000; 110% 70000; 120% 37500; dscr: 1.15; ltc_max: 0.9; loan: AFR, up to 1% paid + 0.25% servicing, 30-yr balloon | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 | SUPERSEDED: HPD Mix & Match sheet (3.10.2020) by NCF July 2025 (Mixed Income Option); HDC Mix & Match sheet (02/28/2018, $75,000/unit, $15M) by the HDC NC sheet, where the 40-60% LIHTC type is named 'Mix & Match' |
| SARA (senior affordable rental) | FLAGGED | senior lane | - | HPD SARA term sheet (July 2025) | 2026-12-07 | senior lane; term sheet July 2025: $75,000 (4%/>=120 units) / $235,000 (9%/<120 units); HPD page's single $75,000 figure contradicts the 9% column, sheet governs |
| SHLP (supportive housing loan) | FLAGGED | supportive lane | - | HPD SHLP term sheet (Updated 3.10.2021) | 2026-12-07 | supportive lane, nonprofit control; term sheet July 2025: $100,000 (4%/>=120) / $210,000 (9%/<120); HPD page's $125,000 matches neither, sheet governs |
| HDC New Construction second mortgage | PRICED | HDC bond lane | second_mortgage_per_unit_max: 65000; project_max: 20000000 | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-07 | Jan 2025 sheet: 100+ units (50-99 case-by-case), first at bond rate (latest sale: June 11, 2026, Bronx 5.875%-6.100%), 30/30, 1.15x overall; second $65,000/unit to $20M at 1% |
| LAMP / PLP (preservation) | FLAGGED | preservation lane | - | HDC / HPD preservation term sheets | 2026-12-07 | preservation lane: no current brief is a preservation deal |
| HPD Open Door (homeownership co-ops) | FLAGGED | homeownership | subsidy_per_unit_max: <=80% AMI 445000; 81-90% 430000; 91-100% 365000; 101-120% 355000 | HPD: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/open-door-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | homeownership lane (06.30.2025 sheet; an older 2018 sheet is still live: stale-sheet trap) |

## E. HPD capital

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| HPD New Construction Finance (NCF) | PRICED | B2 | subsidy_4pct_120plus: 160,000-205,000/unit; subsidy_9pct_under120: 380,000-420,000/unit | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-07 | Table 2 settled (audit, visual read p.5): 4%/>=120 units $160,000-$205,000; 9%/<120 units $380,000-$420,000; 4%/<120 and 9%/>=120 NOT PUBLISHED. Priced as ELLA Option and Mixed Income Option routes; HDFC + track record or JV |
| HPD Neighborhood Construction Program (NCP) | FLAGGED | small infill (<=30 units per HPD NCP page; sheet says 45) | max_units: 30; subsidy_per_du_max: 100000; loan: 1% + 0.25% servicing during construction, 30-yr, balloon allowed up to 100%; lihtc: not required; equity_min_pct_tdc_mod_middle: 0.1; dscr: 1.15; ltc_max: 0.9; max_ami: 165 | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 | UNUSABLE as documented: unit cap conflict (sheet 06/21/2016 says 45; HPD page says 30; neither supersedes) and a pure-NCP deal earns no developer fee; reference line only for <=30-unit deals |
| NCF vs NCP reconciliation | STRUCTURE-ONLY | rule | - | HPD NCF (July 2025) and NCP (2016) sheets | 2026-12-07 | never stacked together: NCP is the <=30-unit infill program, NCF the 100%-affordable LIHTC program (4% at 120+ units, 9% under 120); a deal takes one HPD capital source |

## F. HCR / NYS / FHLB

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| NYS HOME | STRUCTURE-ONLY | local rounds | - | HCR: https://hcr.ny.gov/2026-hcr-home-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | 0% / 30-50 yr permanent, HOME units at or below 60% AMI; the dollar cap is the HUD HOME per-unit limit by area and bedroom, not pulled per deal: MISSING |
| NYS Housing Trust Fund (HCR) | PRICED | 9% lane | - | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | inside the 9% scenario: $140,000/unit, $10.5M/project NYC (June 2026 sheet supersedes $125,000), 0.25% paid; NYC AMI cap 80% |
| Rural and Urban Community Investment Fund | STRUCTURE-ONLY | non-residential / preservation | per_unit_max_preservation: 60000 | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | $150,000/unit new construction, $2M/project, 70%+ units at or below 90% AMI, 0.25% paid; needs a 1/3 applicant match: not added to the 9% scenario (the match would be another assumed source) |
| NY Main Street | FLAGGED | downtown revitalization | - | HCR | 2026-12-07 | downtown / Main Street revitalization grants: not a fit for Bronx ground-up multifamily |
| ESSHI / HHAP | FLAGGED | supportive lane | - | NYS OTDA / HCR | 2026-12-07 | supportive lane |
| FHLBNY Affordable Housing Program | PRICED | calendar-gated grant | round_opens: 2027-02-08; per_targeted_unit_max: 80000; per_project_max: 2500000; funding: reimbursement; member-bank application | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | priced as a calendar-gated SCENARIO only inside the 9% scenario (rental test: 20%+ of units at or below 50% AMI); member participation agreement due Jan 8, 2027; round opens Feb 8, 2027; never an assumed award |
| NYS Housing Acceleration Fund (mixed-income construction loans) | PRICED | B1 construction debt | - | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | B1 construction layer for 50+ unit non-LIHTC stacks: HCR share at 3% (up to $15M, 50% of the loan), $30M total, 80% LTC, 20% min equity, 36 months; co-lender share at the planning-band construction convention because lender pricing is not published |

## G. Federal financing

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| FHA 221(d)(4) (insured construction-to-perm) | STRUCTURE-ONLY | financing route | ltc_market: 0.87; dscr_market: 1.15; ltc_affordable: 0.9; dscr_affordable: 1.11; mip_annual: 0.0025; amort_years: 40; note_rate: MISSING | HUD ML 2026-01 (market 87% LTC / 1.15 DSCR; middle income 90% / 1.11 / 7% vacancy); HUD final MIP notice (0.25% annual, statutory minimum); 40-yr amortization after construction (lender sheets citing the MAP Guide) | 2026-12-06 | the insured note rate is a market rate set at rate lock: MISSING; each brief prints the note rate at which 221(d)(4) would beat the bank route; lender indication ~125-175 bp over the 10-year Treasury and a 5.68% third-party median endorsed rate are recorded as indications only |
| FHA 223(f) (acquisition / refi) | STRUCTURE-ONLY | refi / takeout lane | - | HUD ML 2025-03 / MAP Guide (market 87% LTV / 1.15 DSCR) | 2026-12-07 | perm takeout for stabilized properties; note rate MISSING |
| HOME (federal, via HPD) | STRUCTURE-ONLY | HPD subsidy layering | - | 24 CFR part 92 | 2026-12-07 | enters only inside an HPD subsidy program; no standalone term sheet |
| Project-based vouchers (slice) | FLAGGED | any | - | 24 CFR part 983 | 2026-12-07 | no open HPD PBV window (2025 cycles cancelled; 2026 TBD): out of standard proformas unless an award is on record; cap greater of 25 units or 25% (983.56), up to 40% in <=20% poverty tracts |

## H. Operating

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| NYC 15/15 rental assistance + services | FLAGGED | supportive lane | - | HCR advisory (NYC 15/15 submission requirement, revised Aug 20, 2025) | 2026-12-07 | supportive lane |

## I. Acquisition capital

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| NYC Acquisition Fund | STRUCTURE-ONLY | acquisition / predevelopment | - | NYCAF (Enterprise / LISC co-owned; managed by Forsyth Street Advisors; originating lenders CSH / Enterprise Community Loan Fund / LIIF / LISC NY): https://static1.squarespace.com/static/5159fb77e4b07a98c9124d93/t/660afd062f4aac65c9c037b5/1711996211498/NYCAF+Loan+Product+Occupied+Property+and+Moderate+Rehab+Term+Sheets+Updated+4.1.24-2.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-07 | for-profit eligibility OPEN (HDC memo Sep 24, 2026; vacant sheet Jan 14, 2026): gate is a strong NYC affordable track record or an approved JV; up to 130% LTV, SOFR-indexed, 5.5% floor, $10M vacant; acquisition bridge only, not priced in the stack |
| CPC construction / perm | MISSING | construction debt | - | CPC / CPC Mortgage Company: https://communityp.com/news-cpc/housing-acceleration-fund/ (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | product sheets published (Freddie TEL: 1.15x DCR, 85% LTV); note rates not published: MISSING |
| Enterprise / LISC loan funds | MISSING | acquisition / predevelopment | - | program pages | 2026-12-07 | terms not pulled |
| NYCEEC (incl. Multifamily Express Green Loan) | MISSING | energy / construction debt | - | NYCEEC | 2026-12-07 | terms not pulled |

## J. Energy

| Program | Status | Lane | Key parameters | Source | Read | Reason |
|---|---|---|---|---|---|---|
| NYSERDA New Efficient Homes NY (heat pump incentive, design support) | STRUCTURE-ONLY | energy | - | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | projects under 50,000 SF only: $6,000/unit cold-climate ASHP, $15,000/unit GSHP (Year 1), enrollment through Dec 15, 2029; design-dependent, so shown as a deal line, not in the verdict; per-unit amounts NOT PUBLISHED on the program page: removed |
| NYC PACE (C-PACE) | STRUCTURE-ONLY | energy financing layer | rate: MISSING | NYC PACE Program Guidelines v4.0 (rev. June 26, 2026; NYCEEC administrator); accelerator.nyc (new construction now eligible) | 2026-12-07 | private-lender rate MISSING; the leverage limit under the 2026 guidelines was read only from trade press: VERIFY in the guidelines |
| Utility (Con Edison) incentives | MISSING | energy | - | Con Edison program pages | 2026-12-07 | not pulled |
| NYSERDA Buildings of Excellence (Round 7) | STRUCTURE-ONLY | competitive energy award | round7_due: 2027-01-20; funding: 20000000 | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | competitive demonstration award: calendar-gated (due Jan 20, 2027), never an assumed award |
| HPD / NYSERDA Future Housing Initiative | FLAGGED | HPD pipeline only | per_unit: 9000; per_project: 1500000 | HPD / NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | only for projects already in HPD's pipeline closing by Dec 31, 2026 |
| HCR / NYSERDA Clean Energy Initiative | STRUCTURE-ONLY | HCR-financed | new_construction_base_per_unit: 5500; boost_per_unit: 7500 | HCR / NYSERDA: http://hcr.ny.gov/fall-2023-hcr-clean-energy-initiative-term-sheet-new-construction (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 | governing new-construction sheet dated Sept 2023: confirm currency with HCR before pricing |
