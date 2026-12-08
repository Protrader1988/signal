# BOUNTY input register (Job 16)

Generated 2026-12-08 23:28 UTC by bounty/engine/input_register.mjs from subsidy_params.json, cost_params.json, brief_config.json, the code literals and the input tables listed in input_classes.json.

Standing rule (Nikko, 2026-12-08): every numeric input is local to what is actually priced, a published term, Nikko's own convention, or a genuinely national figure verified current. Anything unsourced, stale or survey-blended where a local actual exists is MISSING, never estimated. A number that cannot be entered here with a source does not stay in the engine; the acceptance run fails on one.

**368 numeric inputs** (357 param values + 11 code literals) and 5 input tables: 21 LOCAL OBSERVED · 270 PUBLISHED TERMS · 52 NIKKO CONVENTION · 25 NATIONAL VERIFIED · 0 MISSING. Register violations: 0.

Null params (MISSING, they do not price) are listed in each program's own record and in program_coverage.md; they carry no number, so they have no row here.

## Pulled or replaced in Job 16 (before / after)

| Input | Before | After | Effect |
|---|---|---|---|
| lihtc_equity.price_9pct | 0.81 (NATIONAL, Novogradac Sept 2026) | 0.9999 NYC OBSERVED (Melrose Concourse, Bronx 9%, closed Dec 2025) | 9% scenario capacity up 11.6%-16.0%; 9% break-evens up $20.86-$65.42/SF; no verdict moves |
| lihtc_equity.price_4pct | 0.82 (NATIONAL, Novogradac Sept 2026) | MISSING (no NYC 4% closing documents both equity and credits) | 4% LIHTC + HDC scenario and the NCF 4% routes (120+ units) print 'does not price'; four_be, four_beats_best, ncf_ella_be / ncf_mixed_be on 4% routes blank; no verdict moves |
| subsidy_params hdc_nc / lihtc_9pct credit_equity_price_per_dollar copies | 0.82 / 0.81 duplicates | pointer to lihtc_equity | none (unused duplicates) |
| fha_rate_indication.third_party_median_endorsed_rate and lender_indication | 5.68% third-party median; ~125-175 bp over the 10-yr Treasury (printed on every subsidy brief) | MISSING: insured note rate (set at rate lock) | brief text only; the FHA break-even note rates still print; no verdict moves |
| ahp.window_days_approx | 45 (approximate) | null; the published dates govern | none (unused) |

## Rulings (2026-12-08)

- Conventions confirmed as Nikko's: construction loan (8.75% + 1.25% origination, 70% LTV / 85% LTC, 14 months, 55% average draw); RUBS $600; CityFHEPS +$300 on 20% (off in briefs); 300 SF per parking space; the 20% at 50% / 80% at 60% tax-credit mix.
- NCP (2016) and ELLA / Mix & Match (2020) stay under the latest-published-sheet rule: dated, reference only, confirm availability before relying.
- 9%: every documented NYC 9% closing (equity and credit amount both on record) is added to lihtc_equity.observations_9pct and the input sits at the low end of the observed range (R16 enforces). 4%: MISSING until a real NYC pair is documented; the hunt covers syndicator and lender closing notices, not only agency documents.

## Input tables

| File | Class | Rows | Required per row | Rows missing a required field | Note |
|---|---|---|---|---|---|
| bounty/inbox/rent_schedule.csv | PUBLISHED TERMS | 904 | source, effective_date | 0 | HPD / HCR / NYCHA published rent and payment-standard schedules |
| bounty/inbox/market_rents.csv | LOCAL OBSERVED | 27 | source, pull_date | 0 | observed, dated median asking rents by ZIP (market check) |
| bounty/inbox/comps.csv | LOCAL OBSERVED | 25 | source, date | 0 | recorded land sales |
| bounty/inbox/price_updates.csv | LOCAL OBSERVED | 1 | source, date | 0 | broker-confirmed price basis |
| bounty/inbox/deal_inputs.csv | LOCAL OBSERVED | 5 | source | 0 | per-deal units, mix and price from the listing or broker |

## Code literals

| Literal | File | Value | Class | Source | Date |
|---|---|---|---|---|---|
| unit_divisor_680 | bounty/engine/brief.mjs | 680 | NIKKO CONVENTION | Nikko: units = buildable SF / 680 (qualifying affordable / standard tier unit basis) | 2026-12-06 |
| unit_divisor_795 | bounty/engine/brief.mjs, finder.mjs | 795 | NIKKO CONVENTION | Nikko: finder unit count at 795 SF/unit | 2026-12-06 |
| dscr_115_tax_credit_routes | bounty/engine/subsidy.mjs (nineRun, fourRun, sheetRun) | 1.15 | PUBLISHED TERMS | HPD NCF term sheet July 1, 2025 (1.15x on all financing); HDC NC term sheet | 2025-07-01 |
| tax_credit_income_mix_20_50_80_60 | bounty/engine/subsidy.mjs (nineRun, fourRun) | 20% at 50% AMI / 80% at 60% AMI | NIKKO CONVENTION | scenario income mix built on the IRC §142(d) 20/50 and 40/60 set-asides (modeling choice, not a program requirement) | 2026-12-06 |
| basis_boost_130 | bounty/engine/subsidy.mjs (BB) | 1.3 | NATIONAL VERIFIED | IRC §42(d)(5)(B) (QCT / DDA 130% basis boost); HUD 2026 QCT / DDA designations | 2026-01-01 |
| credit_period_10 | bounty/engine/subsidy.mjs | 10 | NATIONAL VERIFIED | IRC §42(f)(1) ten-year credit period | 2026-12-07 |
| offer_open_85 | bounty/engine/brief.mjs (offer ladder) | 0.85 | NIKKO CONVENTION | Nikko offer ladder: open = 85% of settle | 2026-12-06 |
| finder_assemblage_7500 | bounty/engine/finder.mjs | 7500 | NIKKO CONVENTION | finder screen: assemblages of 7,500 SF+ (screen criterion; never prices) | 2026-12-06 |
| finder_band_10_150 | bounty/engine/finder.mjs | 10-150 units | NIKKO CONVENTION | finder ranking band (the scale BOUNTY buys; never prices) | 2026-12-06 |
| finder_soft_site_1970_30pct | bounty/engine/finder.mjs | pre-1970 low-rise, <= 30% coverage | NIKKO CONVENTION | finder soft-site screen (never prices) | 2026-12-06 |
| hhf_07_06 | bounty/engine/subsidy.mjs | 0.7 / 0.6 | PUBLISHED TERMS | HPD AMI household factor election (2025 AMI at 0.7 until the 2027 AMI is adopted; 2026 at 0.6) | 2026-12-07 |

## Legacy screens (not briefs)

- bounty/engine/underwrite.py (ASSUMPTIONS, used by nyc_scan.py -> bounty/data/nyc_deals.json)
- bounty/engine/feasibility.py (-> bounty/data/feasibility.json, site/bounty.html feasibility memos)

PULLED 2026-12-08 (Job 16 follow-up, Nikko's go): underwrite.py ASSUMPTIONS emptied of every estimate; nyc_scan.py and feasibility.py exit early and publish a disabled stub (nyc_deals.json, feasibility.json); ai_briefs.py, which read nyc_deals.json, publishes 'not available'; the terminal shows the disabled notice in place of the board and the memos.

## Param values

| Input | Value | Class | Source | Source date |
|---|---|---|---|---|
| subsidy_params.485x.option_b_modest.min_units | 6 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.max_units | 99 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.affordable_share_units | 0.2 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.weighted_avg_ami_max | 80 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.max_bands | 3 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.band_max_ami | 100 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.benefit_years | 35 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_b_modest.full_exemption_years | 25 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.min_units | 100 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.affordable_share_units | 0.25 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.weighted_avg_ami_max | 80 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.max_bands | 3 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.band_max_ami | 100 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.benefit_years | 35 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_large.full_exemption_years | 35 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_a_very_large.min_units | 150 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_c_small.min_units | 6 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_c_small.max_units | 10 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_c_small.max_residential_floor_area_sf | 12500 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_c_small.share_rent_stabilized | 0.5 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.option_c_small.benefit_years | 10 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.wage.applies_min_units | 100 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.wage.base_hourly_wages_and_supplements | 40 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.wage.annual_escalation | 0.025 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.485x.wage.rate_on_2026_12_07 | 42.025 | PUBLISHED TERMS | NY Real Property Tax Law §485-x (nysenate.gov/legislation/laws/RPT/485-X, read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.weighted_avg_ami_max | 60 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.max_bands | 3 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.band_max_ami | 100 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.deep_band.applies_when_affordable_floor_area_sf_at_least | 10000 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.deep_band.share_of_affordable_floor_area | 0.2 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.uap.deep_band.band_ami | 40 | PUBLISHED TERMS | NYC Zoning Resolution §27-11 (affordable floor area, UAP sites) and HPD UAP Fact Sheet 2025 (zr.planning.nyc.gov; nyc.gov/assets/hpd/downloads/pdfs/services/UAP-FACT-SHEET-2025.pdf; read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.share_of_residential_floor_area | 0.25 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.weighted_avg_ami_max | 60 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.max_bands | 3 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.band_max_ami | 130 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.deep.share_of_residential_floor_area | 0.1 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 1.deep.band_ami | 40 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 2.share_of_residential_floor_area | 0.3 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 2.weighted_avg_ami_max | 80 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 2.max_bands | 3 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 2.band_max_ami | 130 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 3.share_of_residential_floor_area | 0.2 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 3.weighted_avg_ami_max | 40 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 3.max_bands | 3 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 3.band_max_ami | 130 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 4.share_of_residential_floor_area | 0.3 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 4.weighted_avg_ami_max | 115 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 4.max_bands | 4 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.options.Option 4.band_max_ami | 135 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.exemption.max_dwelling_units | 10 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.mih.exemption.max_residential_floor_area_sf | 12500 | PUBLISHED TERMS | NYC Zoning Resolution §27-131(a)(3)-(5) (zr.planning.nyc.gov, read 2026-12-07) | 2026-12-07 |
| subsidy_params.lihtc_4pct.credit_rate | 0.04 | NATIONAL VERIFIED | IRC §42(b)(3) fixed 4% floor (as amended; in force under P.L. 119-21) | 2026-12-07 |
| subsidy_params.lihtc_4pct.bond_test_share_of_basis | 0.25 | NATIONAL VERIFIED | IRC §42(h)(4)(B) as amended by P.L. 119-21 (25% test, buildings placed in service after 2025) | 2026-12-07 |
| subsidy_params.lihtc_4pct.min_post_2025_bond_share | 0.05 | NATIONAL VERIFIED | P.L. 119-21 (5%+ of basis from post-2025 bonds) | 2026-12-07 |
| subsidy_params.lihtc_4pct.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.100% LIHTC (avg 50% AMI) | 160000 | PUBLISHED TERMS | HPD New Construction Finance Term Sheet, July 1, 2025, Table 2 (nyc.gov/assets/hpd/downloads/pdfs/services/hpd-ncf-term-sheet.pdf, read 2026-12-07) | 2025-07-01 |
| subsidy_params.lihtc_4pct.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.80% LIHTC (avg 55%) | 185000 | PUBLISHED TERMS | HPD New Construction Finance Term Sheet, July 1, 2025, Table 2 (nyc.gov/assets/hpd/downloads/pdfs/services/hpd-ncf-term-sheet.pdf, read 2026-12-07) | 2025-07-01 |
| subsidy_params.lihtc_4pct.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.70% LIHTC (avg 57.5%) | 195000 | PUBLISHED TERMS | HPD New Construction Finance Term Sheet, July 1, 2025, Table 2 (nyc.gov/assets/hpd/downloads/pdfs/services/hpd-ncf-term-sheet.pdf, read 2026-12-07) | 2025-07-01 |
| subsidy_params.lihtc_4pct.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.60% LIHTC, mixed income (avg 60%) | 205000 | PUBLISHED TERMS | HPD New Construction Finance Term Sheet, July 1, 2025, Table 2 (nyc.gov/assets/hpd/downloads/pdfs/services/hpd-ncf-term-sheet.pdf, read 2026-12-07) | 2025-07-01 |
| subsidy_params.lihtc_4pct.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.min_units | 120 | PUBLISHED TERMS | HPD New Construction Finance Term Sheet, July 1, 2025, Table 2 (nyc.gov/assets/hpd/downloads/pdfs/services/hpd-ncf-term-sheet.pdf, read 2026-12-07) | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.eli_vli_min_share | 0.5 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.homeless_set_aside_min | 0.15 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.avg_lihtc_ami_max | 60 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.lihtc_income_max_ami | 80 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.dscr_min | 1.15 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.income_to_expense_min | 1.05 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.paid_developer_fee_per_unit.units_1_100 | 50000 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.paid_developer_fee_per_unit.units_101_250 | 20000 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_4pct.ncf_rules.paid_developer_fee_per_unit.above_250 | 10000 | PUBLISHED TERMS | HPD NCF Term Sheet July 1, 2025 | 2025-07-01 |
| subsidy_params.lihtc_9pct.credit_rate | 0.09 | NATIONAL VERIFIED | IRC §42(b)(2) 9% floor | 2026-12-07 |
| subsidy_params.lihtc_9pct.hpd_ncf_subsidy_per_unit_9pct_under_120_units.100% LIHTC (avg 50% AMI) | 380000 | PUBLISHED TERMS | IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS HCR Multifamily Finance 9% LIHTC RFP (hcr.ny.gov/multifamily, read 2026-12-07: applications twice annually; TA session required within 12 months of t | 2025-07-01 |
| subsidy_params.lihtc_9pct.hpd_ncf_subsidy_per_unit_9pct_under_120_units.80% LIHTC (avg 55%) | 400000 | PUBLISHED TERMS | IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS HCR Multifamily Finance 9% LIHTC RFP (hcr.ny.gov/multifamily, read 2026-12-07: applications twice annually; TA session required within 12 months of t | 2025-07-01 |
| subsidy_params.lihtc_9pct.hpd_ncf_subsidy_per_unit_9pct_under_120_units.70% LIHTC (avg 57.5%) | 410000 | PUBLISHED TERMS | IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS HCR Multifamily Finance 9% LIHTC RFP (hcr.ny.gov/multifamily, read 2026-12-07: applications twice annually; TA session required within 12 months of t | 2025-07-01 |
| subsidy_params.lihtc_9pct.hpd_ncf_subsidy_per_unit_9pct_under_120_units.60% LIHTC, mixed income (avg 60%) | 420000 | PUBLISHED TERMS | IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS HCR Multifamily Finance 9% LIHTC RFP (hcr.ny.gov/multifamily, read 2026-12-07: applications twice annually; TA session required within 12 months of t | 2025-07-01 |
| subsidy_params.lihtc_9pct.hpd_ncf_subsidy_per_unit_9pct_under_120_units.max_units | 119 | PUBLISHED TERMS | IRC §42(b)(2) (9% floor); HPD NCF Term Sheet July 1, 2025 Table 2; NYS HCR Multifamily Finance 9% LIHTC RFP (hcr.ny.gov/multifamily, read 2026-12-07: applications twice annually; TA session required within 12 months of t | 2025-07-01 |
| subsidy_params.pbv.davis_bacon_min_assisted_units | 9 | PUBLISHED TERMS | HPD PBV RFP page https://www.nyc.gov/site/hpd/services-and-information/project-based-vouchers-rfp.page; 24 CFR 983.56; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_ga | 2026-12-07 |
| subsidy_params.pbv.min_request_units | 8 | PUBLISHED TERMS | HPD PBV RFP page https://www.nyc.gov/site/hpd/services-and-information/project-based-vouchers-rfp.page; 24 CFR 983.56; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_ga | 2026-12-07 |
| subsidy_params.pbv.hap_term_years | 20 | PUBLISHED TERMS | HPD PBV RFP page https://www.nyc.gov/site/hpd/services-and-information/project-based-vouchers-rfp.page; 24 CFR 983.56; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_ga | 2026-12-07 |
| subsidy_params.inventory[2].params.term_years_max | 40 | PUBLISHED TERMS | HPD Article XI page (nyc.gov/site/hpd/services-and-information/tax-incentives-article-xi.page) | 2026-12-07 |
| subsidy_params.inventory[4].params.affordable_share | 0.25 | PUBLISHED TERMS | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 |
| subsidy_params.inventory[4].params.weighted_avg_ami | 80 | PUBLISHED TERMS | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 |
| subsidy_params.inventory[4].params.max_bands | 3 | PUBLISHED TERMS | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 |
| subsidy_params.inventory[4].params.band_max_ami | 100 | PUBLISHED TERMS | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 |
| subsidy_params.inventory[4].params.min_share_at_40 | 0.05 | PUBLISHED TERMS | RPTL §467-m; HPD 467-m page; HPD 485-x/467-m announcement | 2026-12-07 |
| subsidy_params.inventory[9].params.hcr_slihc_per_unit_nyc | 31500 | PUBLISHED TERMS | NYC observed: Walker & Dunlop closed-deal notice Dec 2, 2025 + HPD Credits Awarded (2024 round); HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06) | 2026-12-08 |
| subsidy_params.inventory[10].params.per_unit_max_nyc | 31500 | PUBLISHED TERMS | HCR 2025 9% LIHTC term sheet (per residential unit maximum, NYC: up to $31,500) | 2026-12-07 |
| subsidy_params.inventory[18].params.hpd_subsidy_per_unit.100% LIHTC | 122500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ella-term-sheet-hpd.pdf | 2026-12-07 |
| subsidy_params.inventory[18].params.hpd_subsidy_per_unit.80% LIHTC | 137500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ella-term-sheet-hpd.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.27% | 192500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.37% | 165000 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.47% | 137500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.57% | 107500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.67% | 72500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.77% | 45000 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.90% | 137500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.100% | 105000 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.110% | 70000 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.subsidy_per_unit_by_tier.120% | 37500 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.dscr | 1.15 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[19].params.ltc_max | 0.9 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/mixed-income-mix-match-term-sheet.pdf | 2026-12-07 |
| subsidy_params.inventory[22].params.second_mortgage_per_unit_max | 65000 | PUBLISHED TERMS | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-07 |
| subsidy_params.inventory[22].params.project_max | 20000000 | PUBLISHED TERMS | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-07 |
| subsidy_params.inventory[25].params.max_units | 30 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[25].params.subsidy_per_du_max | 100000 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[25].params.equity_min_pct_tdc_mod_middle | 0.1 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[25].params.dscr | 1.15 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[25].params.ltc_max | 0.9 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[25].params.max_ami | 165 | PUBLISHED TERMS | HPD: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/ncp-termsheet.pdf (sheet updated 06/21/2016); program page https://www.nyc.gov/site/hpd/services-and-information/neighborhood-construction-program-ncp.page | 2026-12-07 |
| subsidy_params.inventory[29].params.per_unit_max_preservation | 60000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[32].params.per_targeted_unit_max | 80000 | PUBLISHED TERMS | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[32].params.per_project_max | 2500000 | PUBLISHED TERMS | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[34].params.ltc_market | 0.87 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[34].params.dscr_market | 1.15 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[34].params.ltc_affordable | 0.9 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[34].params.dscr_affordable | 1.11 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[34].params.mip_annual | 0.0025 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[34].params.amort_years | 40 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) | 2026-12-07 |
| subsidy_params.inventory[46].params.subsidy_per_unit_max.<=80% AMI | 445000 | PUBLISHED TERMS | HPD: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/open-door-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[46].params.subsidy_per_unit_max.81-90% | 430000 | PUBLISHED TERMS | HPD: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/open-door-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[46].params.subsidy_per_unit_max.91-100% | 365000 | PUBLISHED TERMS | HPD: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/open-door-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[46].params.subsidy_per_unit_max.101-120% | 355000 | PUBLISHED TERMS | HPD: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/open-door-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[47].params.funding | 20000000 | PUBLISHED TERMS | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[48].params.per_unit | 9000 | PUBLISHED TERMS | HPD / NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[48].params.per_project | 1500000 | PUBLISHED TERMS | HPD / NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[49].params.new_construction_base_per_unit | 5500 | PUBLISHED TERMS | HCR / NYSERDA: http://hcr.ny.gov/fall-2023-hcr-clean-energy-initiative-term-sheet-new-construction (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[49].params.boost_per_unit | 7500 | PUBLISHED TERMS | HCR / NYSERDA: http://hcr.ny.gov/fall-2023-hcr-clean-energy-initiative-term-sheet-new-construction (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.inventory[50].params.pilot_capital | 10000000 | PUBLISHED TERMS | https://edc.nyc/program/emerging-developer-loan-fund (read 2026-12-07) | 2026-12-07 |
| subsidy_params.inventory[50].params.project_size_max | 30000000 | PUBLISHED TERMS | https://edc.nyc/program/emerging-developer-loan-fund (read 2026-12-07) | 2026-12-07 |
| subsidy_params.fha221d4.ltc_market | 0.87 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.fha221d4.dscr_market | 1.15 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.fha221d4.ltc_middle_affordable | 0.9 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.fha221d4.dscr_middle_affordable | 1.11 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.fha221d4.mip_annual | 0.0025 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.fha221d4.amort_years | 40 | NATIONAL VERIFIED | HUD MAP Guide 221(d)(4) terms (national program) and HUD MIP notice | 2026-12-07 |
| subsidy_params.lihtc_equity.price_9pct | 0.9999 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observations_9pct[0].equity | 12598740 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observations_9pct[0].annual_credit | 1260000 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observations_9pct[0].price_per_credit_dollar | 0.9999 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observed_range_9pct[0] | 0.9999 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observed_range_9pct[1] | 0.9999 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.lihtc_equity.observation_count_9pct | 1 | LOCAL OBSERVED | Melrose Concourse, Bronx 9% LIHTC: $12,598,740 equity (Walker & Dunlop closed-deal notice) on $1,260,000 annual credits (HPD Credits Awarded, 2024 round) | 2025-12-02 |
| subsidy_params.hcr_9pct_2026.per_project_max_annual_nyc | 2800000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hcr_9pct_2026.per_project_max_annual_nyc_wra | 3000000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hcr_9pct_2026.per_unit_max_annual_nyc | 35000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hcr_9pct_2026.per_unit_max_annual_nyc_wra | 37000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hcr_9pct_2026.allocation_fee_pct_of_annual | 0.08 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.per_unit_max_nyc | 140000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.per_project_max_nyc | 10500000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.paid_rate_via_9pct | 0.0025 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.servicing | 0.0025 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.ami_cap_nyc | 80 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.htf.senior_ami_cap | 60 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-multifamily-finance-9-rfp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.per_unit_max_new_construction | 150000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.per_project_max | 2000000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.paid_rate | 0.0025 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.servicing | 0.0025 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.min_share_units_at_or_below_90_ami | 0.7 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.cif.preservation_per_unit | 60000 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/hcr-rural-and-urban-community-investment-fund-cif-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.nys_home.rate | 0 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-hcr-home-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.nys_home.home_units_ami_max | 60 | PUBLISHED TERMS | HCR: https://hcr.ny.gov/2026-hcr-home-term-sheet (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.nys_home.per_unit_cap.0BR | 187658 | NATIONAL VERIFIED | HUD HOME maximum per-unit subsidy, 2025 limits (FR 2026-06926, published 2026-04-10; single national schedule) | 2026-04-10 |
| subsidy_params.nys_home.per_unit_cap.1BR | 215122 | NATIONAL VERIFIED | HUD HOME maximum per-unit subsidy, 2025 limits (FR 2026-06926, published 2026-04-10; single national schedule) | 2026-04-10 |
| subsidy_params.nys_home.per_unit_cap.2BR | 261595 | NATIONAL VERIFIED | HUD HOME maximum per-unit subsidy, 2025 limits (FR 2026-06926, published 2026-04-10; single national schedule) | 2026-04-10 |
| subsidy_params.nys_home.per_unit_cap.3BR | 338419 | NATIONAL VERIFIED | HUD HOME maximum per-unit subsidy, 2025 limits (FR 2026-06926, published 2026-04-10; single national schedule) | 2026-04-10 |
| subsidy_params.nys_home.per_unit_cap.4BR | 371477 | NATIONAL VERIFIED | HUD HOME maximum per-unit subsidy, 2025 limits (FR 2026-06926, published 2026-04-10; single national schedule) | 2026-04-10 |
| subsidy_params.haf.nyc_hcr_component_max | 15000000 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.nyc_total_max | 30000000 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.hfa_participation_max_share | 0.5 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.combined_ltc_max | 0.8 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.hcr_paid_rate | 0.03 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.max_term_months | 36 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.min_equity_pct_tdc | 0.2 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.haf.min_units | 50 | PUBLISHED TERMS | HCR / HFA (administered by HCR; applications through awarded lenders): https://hcr.ny.gov/system/files/documents/2025/11/housing-acceleration-fund-final-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_ | 2026-12-06 |
| subsidy_params.ahp.per_targeted_unit_max | 80000 | PUBLISHED TERMS | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ahp.per_project_max | 2500000 | PUBLISHED TERMS | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ahp.rental_test.share_units_at_or_below_50_ami | 0.2 | PUBLISHED TERMS | FHLBNY: https://www.fhlbny.com/community/housing-programs/ahp (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hdc_nc.min_units | 100 | PUBLISHED TERMS | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hdc_nc.second_mortgage_per_unit_max | 65000 | PUBLISHED TERMS | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hdc_nc.second_mortgage_project_max | 20000000 | PUBLISHED TERMS | HDC: https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.hdc_nc.first_mortgage_rate.bronx_low | 0.05875 | LOCAL OBSERVED | HDC 2026 Series G/H official statement: sale rates on Sol on Park and 1920 Turnbull (Bronx) | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.bronx_high | 0.061 | LOCAL OBSERVED | HDC 2026 Series G/H official statement: sale rates on Sol on Park and 1920 Turnbull (Bronx) | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.range_all_nyc[0] | 0.05875 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, NYC deals | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.range_all_nyc[1] | 0.061 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, NYC deals | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Sol on Park (Bronx, 229 u, LIHTC)[0] | 0.05875 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Sol on Park (Bronx, 229 u, LIHTC)[1] | 40 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.1920 Turnbull (Bronx, 228 u, LIHTC)[0] | 0.061 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.1920 Turnbull (Bronx, 228 u, LIHTC)[1] | 40 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Edgemere Commons B2 (Queens)[0] | 0.0605 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Edgemere Commons B2 (Queens)[1] | 35 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Montrose Meserole (Brooklyn)[0] | 0.061 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Montrose Meserole (Brooklyn)[1] | 40 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Grand Jennings (Brooklyn)[0] | 0.05875 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.observations.Grand Jennings (Brooklyn)[1] | 40 | LOCAL OBSERVED | HDC 2026 Series G/H official statement, per-deal rates and terms | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.amort_years | 30 | PUBLISHED TERMS | HDC Multi-Family Housing Revenue Bonds 2026 Series G/H/I Official Statement dated June 11, 2026 (delivered 6/16-6/18/2026), 'PLAN OF FINANCING' new construction mortgage loan chart: https://www.nychdc.com/sites/default/f | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.subordinate_rate | 0.01 | PUBLISHED TERMS | HDC Multi-Family Housing Revenue Bonds 2026 Series G/H/I Official Statement dated June 11, 2026 (delivered 6/16-6/18/2026), 'PLAN OF FINANCING' new construction mortgage loan chart: https://www.nychdc.com/sites/default/f | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.commitment_fee_pct | 0.01 | PUBLISHED TERMS | HDC Multi-Family Housing Revenue Bonds 2026 Series G/H/I Official Statement dated June 11, 2026 (delivered 6/16-6/18/2026), 'PLAN OF FINANCING' new construction mortgage loan chart: https://www.nychdc.com/sites/default/f | 2026-06-11 |
| subsidy_params.hdc_nc.first_mortgage_rate.servicing_fee_min | 0.0025 | PUBLISHED TERMS | HDC Multi-Family Housing Revenue Bonds 2026 Series G/H/I Official Statement dated June 11, 2026 (delivered 6/16-6/18/2026), 'PLAN OF FINANCING' new construction mortgage loan chart: https://www.nychdc.com/sites/default/f | 2026-06-11 |
| subsidy_params.hdc_nc.term_sheet.min_units_program | 100 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.case_by_case_min_units | 50 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.first_term_years | 30 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.first_amort_years | 30 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.first_ltv_max | 0.8 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.overall_ltc_max | 0.9 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.term_sheet.second_rate_perm | 0.01 | PUBLISHED TERMS | https://www.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf (read 2026-12-07) | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.costs_of_issuance | 0.015 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.mip_first_year | 0.005 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.nys_bond_issuance_charge | 0.0035 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.operating_reserve_per_unit | 1000 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.replacement_reserve_per_unit_yr | 400 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.tc_monitoring_pct | 0.0075 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.tc_monitoring_cap_150 | 12500 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.tc_monitoring_cap_over | 17500 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.tc_monitoring_per_building | 100 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.bond_test_share | 0.25 | NATIONAL VERIFIED | IRC §42(h)(4)(B) as amended by P.L. 119-21 | 2026-12-07 |
| subsidy_params.hdc_nc.audit_2026_12_07.mandatory_prepayment_months | 46 | PUBLISHED TERMS | HDC NC term sheet Nov 2024 (published Jan 2025): https://home4.nyc.gov/assets/hpd/downloads/pdfs/services/hdc-nc-term-sheet.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/ | 2026-12-07 |
| subsidy_params.nyserda_hp.max_project_sf | 50000 | PUBLISHED TERMS | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.nyserda_hp.ashp_per_unit_year1 | 6000 | PUBLISHED TERMS | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.nyserda_hp.gshp_per_unit_year1 | 15000 | PUBLISHED TERMS | NYSERDA: https://www.nyserda.ny.gov/All-Programs/New-Efficient-Homes-New-York/Heat-Pump-Incentive (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.table2.ella_100.4pct_120_plus | 160000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_100.9pct_under_120 | 380000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_100.target_avg_ami | 50 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_80.4pct_120_plus | 185000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_80.9pct_under_120 | 400000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_80.target_avg_ami | 55 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_70.4pct_120_plus | 195000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_70.9pct_under_120 | 410000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.ella_70.target_avg_ami | 57.5 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.mixed_60.4pct_120_plus | 205000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.mixed_60.9pct_under_120 | 420000 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.table2.mixed_60.target_avg_ami | 60 | PUBLISHED TERMS | HPD NCF term sheet July 2025, Table 2 p.5 (confirmed in the sheet text layer, Muse read of HPD's New Construction Financing hub 2026-12-08; earlier visual read superseded): https://www1.nyc.gov/assets/hpd/downloads/pdfs/ | 2026-12-08 |
| subsidy_params.ncf.gates.eli_vli_min | 0.5 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.homeless_min | 0.15 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.homeless_max | 0.3 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.max_tiers | 4 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.lihtc_share_min | 0.6 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.dscr_all | 1.15 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.income_to_expense_min | 1.05 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.paid_fee_per_unit.1-100 | 50000 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.paid_fee_per_unit.101-250 | 20000 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.paid_fee_per_unit.over_250 | 10000 | PUBLISHED TERMS | HPD: https://www.nyc.gov/site/hpd/services-and-information/term-sheets.page (pulled 2026-12-06; via bounty/inbox/program_params_update_2026-12-06.csv) | 2026-12-06 |
| subsidy_params.ncf.gates.sponsor_equity_rule.threshold_avg_ami | 60 | PUBLISHED TERMS | HPD NCF term sheet July 2025 (Muse read 2026-12-08) | 2026-12-08 |
| subsidy_params.ncf.gates.sponsor_equity_rule.pct_of_tdc_per_point | 0.0025 | PUBLISHED TERMS | HPD NCF term sheet July 2025 (Muse read 2026-12-08) | 2026-12-08 |
| subsidy_params.ncf.gates.sponsor_equity_rule.land_discount_credit_max | 0.5 | PUBLISHED TERMS | HPD NCF term sheet July 2025 (Muse read 2026-12-08) | 2026-12-08 |
| subsidy_params.ncp_size_check.max_units | 45 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (reference only) | 2016-06-21 |
| subsidy_params.ncp_size_check.subsidy_per_unit | 100000 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (reference only) | 2016-06-21 |
| subsidy_params.dated_sheets.ella_hpd.subsidy_per_unit.100% LIHTC | 122500 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.subsidy_per_unit.80% LIHTC | 137500 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.paid_rate | 0.01 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.min_low_income_share | 0.8 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.homeless_min | 0.15 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.eli_vli_min | 0.5 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.eli_min | 0.25 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.dscr_all | 1.15 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ella_hpd.ltc_max | 0.9 | PUBLISHED TERMS | HPD ELLA term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.27 | 192500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.37 | 165000 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.47 | 137500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.57 | 107500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.67 | 72500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.77 | 45000 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.90 | 137500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.100 | 105000 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.110 | 70000 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.120 | 37500 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.130 | 0 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.subsidy_by_tier.OurSpace | 220000 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.paid_rate | 0.01 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.low_share[0] | 0.4 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.low_share[1] | 0.6 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.moderate_max_ami | 120 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.eli_vli_min | 0.4 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.homeless_min | 0.15 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.dscr_all | 1.15 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.ltc_max | 0.9 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.mix_match_hpd.lihtc_avg_max | 60 | PUBLISHED TERMS | HPD Mix & Match term sheet, updated 3.10.2020 (superseded by NCF July 2025; confirm availability) | 2020-03-10 |
| subsidy_params.dated_sheets.ncp_hpd.max_units | 30 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.subsidy_per_unit | 100000 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.paid_rate | 0.01 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.servicing_construction | 0.0025 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.dscr_all | 1.15 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.ltc_max | 0.9 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.dated_sheets.ncp_hpd.combined_ltv_max | 0.95 | PUBLISHED TERMS | HPD NCP term sheet, updated 06/21/2016 (not on HPD's current term-sheet list; confirm availability) | 2016-06-21 |
| subsidy_params.qap_2026.bond_test | 0.25 | NATIONAL VERIFIED | IRC §42(h)(4)(B) as amended by P.L. 119-21; restated in HPD QAP Feb 23, 2026 | 2026-02-23 |
| subsidy_params.qap_2026.basis_cap_9pct | 300000 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.qap_2026.basis_cap_4pct_prevailing_wage | 675000 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.qap_2026.basis_cap_4pct_no_prevailing_wage | 525000 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.qap_2026.allocation_fee | 0.08 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.qap_2026.application_fee_4pct.for_profit | 3000 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.qap_2026.application_fee_4pct.nonprofit | 2000 | PUBLISHED TERMS | HPD QAP dated Feb 23, 2026: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/qualified-allocation-plan.pdf; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_re | 2026-02-23 |
| subsidy_params.sara.subsidy.4pct_120_plus | 75000 | PUBLISHED TERMS | HPD SARA term sheet July 2025: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/snh-sara-term-sheet.pdf (Table 1 p.3); Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/prog | 2026-12-08 |
| subsidy_params.sara.subsidy.9pct_under_120 | 235000 | PUBLISHED TERMS | HPD SARA term sheet July 2025: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/snh-sara-term-sheet.pdf (Table 1 p.3); Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/prog | 2026-12-08 |
| subsidy_params.shlp.subsidy.4pct_120_plus | 100000 | PUBLISHED TERMS | HPD SHLP term sheet July 2025: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/snh-shlp-term-sheet.pdf (Table 2 p.4); Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/prog | 2026-12-08 |
| subsidy_params.shlp.subsidy.9pct_under_120 | 210000 | PUBLISHED TERMS | HPD SHLP term sheet July 2025: https://www.nyc.gov/assets/hpd/downloads/pdfs/services/snh-shlp-term-sheet.pdf (Table 2 p.4); Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/prog | 2026-12-08 |
| subsidy_params.nycaf.vacant_max | 10000000 | PUBLISHED TERMS | NYCAF Vacant Property Loan Term Sheet updated Jan 14, 2026; HDC memo Sep 24, 2026; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-01-14 |
| subsidy_params.nycaf.occupied_max | 20000000 | PUBLISHED TERMS | NYCAF Vacant Property Loan Term Sheet updated Jan 14, 2026; HDC memo Sep 24, 2026; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-01-14 |
| subsidy_params.nycaf.ltv_max | 1.3 | PUBLISHED TERMS | NYCAF Vacant Property Loan Term Sheet updated Jan 14, 2026; HDC memo Sep 24, 2026; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-01-14 |
| subsidy_params.wage_485x.base | 40 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.wage_485x.escalation | 0.025 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.wage_485x.in_effect_from_2026_07_01 | 42.025 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.wage_485x.next_2027_07_01 | 43.08 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.wage_485x.zone_a_in_effect | 76.12 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.wage_485x.zone_b_in_effect | 66.19 | PUBLISHED TERMS | HPD 485-x page; Muse program deep-dive audit 2026-12-07 (bounty/inbox/audit.md; gaps register bounty/inbox/program_gaps_register_2026-12-07.csv) | 2026-12-07 |
| subsidy_params.developer_fee.cap_improvement | 0.15 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.cap_acquisition | 0.1 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.ncf_paid_schedule[0][0] | 100 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.ncf_paid_schedule[0][1] | 50000 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.ncf_paid_schedule[1][0] | 250 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.ncf_paid_schedule[1][1] | 20000 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.ncf_paid_schedule[2][1] | 10000 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| subsidy_params.developer_fee.deferred_years | 15 | PUBLISHED TERMS | HPD QAP Feb 23, 2026 §IX; HDC NC sheet (Nov 2024 / Jan 2025) §7; NCF July 2025 Table 4; NCP sheet; audit 2026-12-07 (program_deep_dive_2026-12-07.md) | 2026-02-23 |
| cost_params.oer_e_fees.notice_to_proceed_and_satisfaction_per_phase | 1325 | PUBLISHED TERMS | NYC Mayor's Office of Environmental Remediation, E Fees page, https://www.nyc.gov/site/oer/remediation/e-fees.page (read 2026-12-07; page states no effective date or rule citation) | 2026-12-07 |
| cost_params.oer_e_fees.additional_review_after_ntp | 475 | PUBLISHED TERMS | NYC Mayor's Office of Environmental Remediation, E Fees page, https://www.nyc.gov/site/oer/remediation/e-fees.page (read 2026-12-07; page states no effective date or rule citation) | 2026-12-07 |
| cost_params.oer_e_fees.notice_of_no_objection_minor | 475 | PUBLISHED TERMS | NYC Mayor's Office of Environmental Remediation, E Fees page, https://www.nyc.gov/site/oer/remediation/e-fees.page (read 2026-12-07; page states no effective date or rule citation) | 2026-12-07 |
| cost_params.parking_sf_per_space.value | 300 | NIKKO CONVENTION | Nikko's planning area per parking space (300 SF incl. aisle); reports parking fit, never prices | 2026-12-06 |
| cost_params.stress.perm_rate_bump | 0.01 | NIKKO CONVENTION | Job 10 Part 3 stress convention (perm +100 bp, exit cap +50 bp) | 2026-12-06 |
| cost_params.stress.exit_cap_bump | 0.005 | NIKKO CONVENTION | Job 10 Part 3 stress convention (perm +100 bp, exit cap +50 bp) | 2026-12-06 |
| brief_config.screen_line_psf | 120 | NIKKO CONVENTION | Nikko: $120/BSF screen | 2026-12-06 |
| brief_config.screen_line_with_approvals_psf | 125 | NIKKO CONVENTION | Nikko: $125/BSF with approvals | 2026-12-06 |
| brief_config.vacancy | 0.05 | NIKKO CONVENTION | Nikko convention (5% on all income; reproduces the Dec 4 benchmarks) | 2026-12-06 |
| brief_config.opex_per_unit | 6500 | NIKKO CONVENTION | Nikko convention from the Bronx record ($6,500/unit) | 2026-12-06 |
| brief_config.taxes_per_unit_base | 2400 | NIKKO CONVENTION | Nikko convention from the Bronx record ($2,400/unit unabated) | 2026-12-06 |
| brief_config.taxes_per_unit_stacked | 500 | NIKKO CONVENTION | Nikko convention ($500/unit under 485-x, Muse Dec 4 conventions) | 2026-12-06 |
| brief_config.exit_cap | 0.0625 | NIKKO CONVENTION | Nikko convention from the Bronx record (6.25% cap) | 2026-12-06 |
| brief_config.soft_pct_of_hard | 0.08 | NIKKO CONVENTION | Nikko cost convention (soft 8% of hard) | 2026-12-06 |
| brief_config.closing_pct_of_price | 0.03 | NIKKO CONVENTION | Nikko cost convention (closing 3% of price) | 2026-12-06 |
| brief_config.carry_pct_of_hard | 0.005 | NIKKO CONVENTION | Nikko cost convention (carry 0.5% of hard) | 2026-12-06 |
| brief_config.construction_loan.max_ltv_of_base_value | 0.7 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.construction_loan.max_ltc_of_total_uses | 0.85 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.construction_loan.rate | 0.0875 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.construction_loan.origination | 0.0125 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.construction_loan.build_months | 14 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.construction_loan.avg_drawn | 0.55 | NIKKO CONVENTION | Nikko's construction-loan convention (8.75% + 1.25% origination, 70% LTV of base value, 85% LTC, 14 months, 55% average draw) | 2026-12-04 |
| brief_config.refi.ltv_of_stacked_value | 0.7 | NIKKO CONVENTION | Nikko bank rule: lesser of 70% of stacked value and the 1.20x DSCR perm at 6.75% / 30 yr (Muse 2026-12-06, approved by Nikko) | 2026-12-06 |
| brief_config.refi.perm_rate | 0.0675 | NIKKO CONVENTION | Nikko bank rule: lesser of 70% of stacked value and the 1.20x DSCR perm at 6.75% / 30 yr (Muse 2026-12-06, approved by Nikko) | 2026-12-06 |
| brief_config.refi.amort_years | 30 | NIKKO CONVENTION | Nikko bank rule: lesser of 70% of stacked value and the 1.20x DSCR perm at 6.75% / 30 yr (Muse 2026-12-06, approved by Nikko) | 2026-12-06 |
| brief_config.refi.dscr | 1.2 | NIKKO CONVENTION | Nikko bank rule: lesser of 70% of stacked value and the 1.20x DSCR perm at 6.75% / 30 yr (Muse 2026-12-06, approved by Nikko) | 2026-12-06 |
| brief_config.route2.max_equity_pct_of_uses | 0.3 | NIKKO CONVENTION | Nikko Route 2 test (equity <= 30% of uses, >= 3% cash-on-cash, $5,000 steps) | 2026-12-06 |
| brief_config.route2.min_cash_on_cash | 0.03 | NIKKO CONVENTION | Nikko Route 2 test (equity <= 30% of uses, >= 3% cash-on-cash, $5,000 steps) | 2026-12-06 |
| brief_config.route2.price_step | 5000 | NIKKO CONVENTION | Nikko Route 2 test (equity <= 30% of uses, >= 3% cash-on-cash, $5,000 steps) | 2026-12-06 |
| brief_config.hard_cost_run_psf[0] | 200 | NIKKO CONVENTION | Nikko build-cost runs ($200 / $225) | 2026-12-06 |
| brief_config.hard_cost_run_psf[1] | 225 | NIKKO CONVENTION | Nikko build-cost runs ($200 / $225) | 2026-12-06 |
| brief_config.ladder_psf[0] | 200 | NIKKO CONVENTION | Nikko offer ladder, signed off 2026-12-06 | 2026-12-06 |
| brief_config.ladder_psf[1] | 225 | NIKKO CONVENTION | Nikko offer ladder, signed off 2026-12-06 | 2026-12-06 |
| brief_config.ladder_psf[2] | 250 | NIKKO CONVENTION | Nikko offer ladder, signed off 2026-12-06 | 2026-12-06 |
| brief_config.ladder_psf[3] | 300 | NIKKO CONVENTION | Nikko offer ladder, signed off 2026-12-06 | 2026-12-06 |
| brief_config.working_recycle_breakeven_psf | 200 | NIKKO CONVENTION | Nikko offer ladder (walk at $200) | 2026-12-06 |
| brief_config.strong_recycle_breakeven_psf | 225 | NIKKO CONVENTION | Nikko offer ladder (settle at $225) | 2026-12-06 |
| brief_config.cash_terms_max_price | 2000000 | NIKKO CONVENTION | Nikko: cash terms at or under $2,000,000 | 2026-12-06 |
| brief_config.lanes.oversized_loan_flag | 20000000 | NIKKO CONVENTION | Nikko lane rules, signed off 2026-12-06 | 2026-12-06 |
| brief_config.stacked.affordable_share | 0.25 | NIKKO CONVENTION | Nikko stacked case (25% of units at the affordable rent) | 2026-12-06 |
| brief_config.stacked.affordable_rent_calibration | 1600 | NIKKO CONVENTION | calibration only ($1,600; never feeds a brief) | 2026-12-06 |
| brief_config.stacked.rubs_per_unit_year | 600 | NIKKO CONVENTION | Nikko's stacked-case convention (RUBS $600/unit/yr) | 2026-12-06 |
| brief_config.stacked.cityfheps_bump_month | 300 | NIKKO CONVENTION | Nikko's stacked-case convention (CityFHEPS +$300/month) | 2026-12-06 |
| brief_config.stacked.cityfheps_share | 0.2 | NIKKO CONVENTION | Nikko's stacked-case convention (20% of units) | 2026-12-06 |
| brief_config.build_floor_psf | 200 | NIKKO CONVENTION | Nikko: $200/SF build floor | 2026-12-06 |
| brief_config.brief_rent_case.default_mix[0][1] | 0.2 | NIKKO CONVENTION | brief default bedroom mix (used where deal_inputs.csv names none) | 2026-12-06 |
| brief_config.brief_rent_case.default_mix[1][1] | 0.5 | NIKKO CONVENTION | brief default bedroom mix (used where deal_inputs.csv names none) | 2026-12-06 |
| brief_config.brief_rent_case.default_mix[2][1] | 0.3 | NIKKO CONVENTION | brief default bedroom mix (used where deal_inputs.csv names none) | 2026-12-06 |
