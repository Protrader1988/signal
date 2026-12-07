# BOUNTY program coverage (Job 11)

Generated 2026-12-07 03:42 UTC from bounty/engine/subsidy_params.json. 46 programs: 4 PRICED, 13 STRUCTURE-ONLY, 15 FLAGGED, 14 MISSING. The table is the deliverable, not a claim of completeness: a program that cannot be sourced stays here as MISSING with its reason.

Status key: PRICED = enters the stack math from sourced parameters. STRUCTURE-ONLY = sourced rules, but a needed input is MISSING or the program is not confirmed current. FLAGGED = belongs to a lane no current brief is in, or is expired / terminated / VERIFY. MISSING = the program's own terms were not sourced.

## A. Abatements / exemptions

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| 485-x (Options A/B; C small; very-large Zone A/B) | PRICED | B1 / any rental | RPTL §485-x (nysenate.gov) | priced in every brief; wage premium at 100+ units is Nikko's cost figure |
| 420-c exemption (LIHTC projects) | STRUCTURE-ONLY | LIHTC lane | RPTL §420-c (law.justia.com 2019 text); HPD 420-c page (nyc.gov/site/hpd/services-and-information/tax-incentives-420-c.page) | rides on LIHTC: does not price while LIHTC equity price is MISSING |
| Article XI (PHFL) exemption | STRUCTURE-ONLY | HDFC / HPD-subsidized lane | HPD Article XI page (nyc.gov/site/hpd/services-and-information/tax-incentives-article-xi.page) | discretionary and tied to an HPD subsidy program, none of which prices yet |
| PILOT | STRUCTURE-ONLY | record-dependent | program structure only | prices only where a PILOT is on record; none for any Bronx brief |
| 467-m (commercial-to-residential conversions) | FLAGGED | conversion lane | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | conversion lane only: every current brief is ground-up new construction |

## B. Zoning value

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| MIH Options 1, 2, 3 (Deep Affordability), 4 (Workforce) | PRICED | MIH areas | ZR §27-131(a)(3)-(5) | Options 1-3 price; Option 4 needs bands above 100% AMI that rent_schedule.csv does not publish |
| UAP | PRICED | R6-R10 outside MIH | ZR §27-11; HPD UAP Fact Sheet 2025 | priced |
| Legacy Inclusionary Housing designated areas (per lot) | MISSING | zoning | DCP Inclusionary Housing designated areas layer | the per-lot designation layer is not in the snapshot: per-lot read not done |

## C. Credits

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| 4% LIHTC + tax-exempt bonds | MISSING | B2 / JOHN | IRC §42; P.L. 119-21 | LIHTC equity price and HDC bond terms are market figures with no sourced observation; left MISSING, not estimated |
| 9% LIHTC (HCR / HPD rounds) | MISSING | B2 / MICHAEL | IRC §42; HCR 2025 9% term sheet; hcr.ny.gov/multifamily | 2027 round dates not published in any source pulled; equity price MISSING |
| NYS State LIHC | MISSING | 9% lane | HCR 2025 9% LIHTC term sheet (per residential unit maximum, NYC: up to $31,500) | credit pricing MISSING; awarded only through the competitive round |
| Brownfield Cleanup Program credits | MISSING | flagged lots | NYS DEC Environmental Remediation Sites (data.ny.gov c6ci-rzpg) | snapshot step added to build.py; until it lands no lot can be flagged, and credit amounts are site-specific |
| Federal historic tax credit (20%, IRC §47) | FLAGGED | landmark lane | IRC §47 | applies only to certified rehabilitation of historic structures: flags lots with a landmark or historic district; ground-up new construction does not qualify |
| NYS historic tax credit | FLAGGED | landmark lane | NYS Tax Law (state historic credit) | same lane as the federal credit |
| 48E clean electricity ITC (solar) | FLAGGED | energy | P.L. 119-21; IRS / statute summaries (construction must begin by July 4, 2026 or be placed in service before Jan 1, 2028) | EXPIRED for these deals: none began construction by July 4, 2026, and none can be placed in service before 2028 |
| Geothermal heat pump credit (IRC §48) | FLAGGED | energy | P.L. 119-21 summaries (no change to the current-law phase-out) | VERIFY: the post-2025 rate schedule was not read from the statute |
| 45L new energy-efficient home credit | FLAGGED | energy | IRS FS-2025-05 (Aug 21, 2025) | TERMINATED: not allowed for homes acquired after June 30, 2026 |
| 179D energy-efficient buildings deduction | FLAGGED | energy | IRS FS-2025-05 | TERMINATED: not allowed where construction begins after June 30, 2026 |

## D. HDC / HPD shelf

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| ELLA (HDC bonds + HPD subsidy) | STRUCTURE-ONLY | B2 | HPD ELLA term sheet (Updated 3.10.2020); HDC ELLA term sheet | 2020 sheets not on HPD's current term-sheet list; HPD NCF (July 2025) is the current new-construction sheet and governs; pricing both would double-count; needs LIHTC equity and HDC bond terms (MISSING) |
| Mix & Match (mixed income) | STRUCTURE-ONLY | B2 mixed income | HPD Mix and Match term sheet (Updated 3.10.2020) | 2020 sheet not on HPD's current list; requires an HDFC sponsor, 40%+ ELI/VLI and a homeless set-aside: a 100%-income-restricted structure the engine's rent case does not model; superseded-unverified |
| SARA (senior affordable rental) | FLAGGED | senior lane | HPD SARA term sheet (July 2025) | senior lane: all units paired with project-based rental assistance; no current brief is a senior project |
| SHLP (supportive housing loan) | FLAGGED | supportive lane | HPD SHLP term sheet (Updated 3.10.2021) | supportive lane |
| HDC New Construction second mortgage | MISSING | HDC bond lane | HDC New Construction term sheet | needs HDC first-mortgage bond terms (MISSING) |
| LAMP / PLP (preservation) | FLAGGED | preservation lane | HDC / HPD preservation term sheets | preservation lane: no current brief is a preservation deal |

## E. HPD capital

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| HPD New Construction Finance (NCF) | STRUCTURE-ONLY | B2 | HPD NCF term sheet (July 1, 2025) | 100% affordable with LIHTC: does not price while LIHTC inputs are MISSING |
| HPD Neighborhood Construction Program (NCP) | STRUCTURE-ONLY | small infill (<=45 units) | HPD NCP term sheet (Updated 06/21/2016) | the only HPD capital program that needs no LIHTC, but the 2016 sheet states no required affordability mix and NCP is not on HPD's current term-sheet list: priced as nothing until HPD confirms the program and its mix |
| NCF vs NCP reconciliation | STRUCTURE-ONLY | rule | HPD NCF (July 2025) and NCP (2016) sheets | never stacked together: NCP is the <=45-unit infill program, NCF the 100%-affordable LIHTC program (4% at 120+ units, 9% under 120); a deal takes one HPD capital source |

## F. HCR / NYS / FHLB

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| NYS HOME | FLAGGED | local rounds | hcr.ny.gov/nys-home-program | NYS HOME runs local funding rounds through municipalities and not-for-profits; the 2025 round is closed |
| Federal Housing Trust Fund (via HCR) | MISSING | 9% lane | HCR 2025 9% RFP presentation | HCR stated federal HTF and PBVs were not available through HCR in 2025; 2027 availability not published |
| Rural and Urban Community Investment Fund | FLAGGED | non-residential / preservation | HCR CIF term sheet (July 2025) | supports non-residential components and residential preservation or rehab; not a ground-up residential source |
| NY Main Street | FLAGGED | downtown revitalization | HCR | downtown / Main Street revitalization grants: not a fit for Bronx ground-up multifamily |
| ESSHI / HHAP | FLAGGED | supportive lane | NYS OTDA / HCR | supportive lane |
| FHLBNY Affordable Housing Program | STRUCTURE-ONLY | calendar-gated grant | FHLBNY AHP page and 2027 training (round opens Feb 8, 2027; $80,000 per AHP-targeted unit; $2.5M per project) | the 2027 deadline and the rental income-targeting test (2027 Implementation Plan) were not pulled: never priced as an assumed award |
| NYS Housing Acceleration Fund (mixed-income construction loans) | MISSING | B1 construction debt | HCR HAF page and July 2025 NOFA ($215M; lenders CPC, Merchants Bank, Enterprise, LISC) | not on Muse's list but in scope; the Appendix A term sheet (rate, leverage, affordability) was not pulled |

## G. Federal financing

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| FHA 221(d)(4) (insured construction-to-perm) | STRUCTURE-ONLY | financing route | HUD ML 2026-01 (market 87% LTC / 1.15 DSCR; middle income 90% / 1.11 / 7% vacancy); HUD final MIP notice (0.25% annual, statutory minimum); 40-yr amortization after construction (lender sheets citing the MAP Guide) | the insured note rate is a market rate set at rate lock: MISSING; each brief prints the note rate at which 221(d)(4) would beat the bank route |
| FHA 223(f) (acquisition / refi) | STRUCTURE-ONLY | refi / takeout lane | HUD ML 2025-03 / MAP Guide (market 87% LTV / 1.15 DSCR) | perm takeout for stabilized properties; note rate MISSING |
| HOME (federal, via HPD) | STRUCTURE-ONLY | HPD subsidy layering | 24 CFR part 92 | enters only inside an HPD subsidy program; no standalone term sheet |
| Project-based vouchers (slice) | PRICED | any | 24 CFR part 983 | modeled: adds no NOI on this rent case; Davis-Bacon premium at 9+ units is Nikko's figure |

## H. Operating

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| NYC 15/15 rental assistance + services | FLAGGED | supportive lane | HCR advisory (NYC 15/15 submission requirement, revised Aug 20, 2025) | supportive lane |

## I. Acquisition capital

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| NYC Acquisition Fund | MISSING | acquisition / predevelopment | NYCAF term sheets (latest pulled: 2017) | pricing set by the originating lender; current terms not pulled |
| CPC construction / perm | MISSING | construction debt | communityp.com | rates and leverage are lender quotes: MISSING |
| Enterprise / LISC loan funds | MISSING | acquisition / predevelopment | program pages | terms not pulled |
| NYCEEC (incl. Multifamily Express Green Loan) | MISSING | energy / construction debt | NYCEEC | terms not pulled |

## J. Energy

| Program | Status | Lane | Source (read 2026-12-07) | Reason |
|---|---|---|---|---|
| NYSERDA multifamily new construction incentives | MISSING | energy | nyserda.ny.gov multifamily programs (rolling proposals) | per-unit incentive amounts not pulled |
| NYC PACE (C-PACE) | STRUCTURE-ONLY | energy financing layer | NYC PACE Program Guidelines v4.0 (rev. June 26, 2026; NYCEEC administrator); accelerator.nyc (new construction now eligible) | private-lender rate MISSING; the leverage limit under the 2026 guidelines was read only from trade press: VERIFY in the guidelines |
| Utility (Con Edison) incentives | MISSING | energy | Con Edison program pages | not pulled |
