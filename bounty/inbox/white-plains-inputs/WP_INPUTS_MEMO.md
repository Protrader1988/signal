# WP INPUTS MEMO — White Plains, NY (BOUNTY expansion inputs fetch)

Fetch date: December 10, 2026. Prepared for Claude's White Plains brief build.
Standard applied: every figure carries its source (publisher + document + date) and a label — PUBLISHED TERMS (agency/program documents) or LOCAL OBSERVED (actual local market/deal evidence). Anything not sourced is marked MISSING. No estimates were substituted for missing figures. No Clerk/FOIL/purchase routes were used or proposed. Nothing was committed to GitHub and no one was emailed.

Files in this folder:
- `01-rentcafe-ave-hamilton-green-rents.txt` — Item 1 source extract
- `02-westchester-county-2026-income-rent-limits.txt` — Item 2 source extract
- `03-property-tax-rates-extract.txt` — Item 3 source extract
- `03-white-plains-zoning-ordinance-full.pdf` / `.txt` — current Zoning Ordinance (City DocumentCenter View/8865, amendments through Aug 3, 2026); supports Item 7
- `04-05-land-comps-and-cost-evidence.txt` — Items 4 and 5 source extract
- `05-06-the-parker-hfa-board-book-extract.txt` — Items 5 and 6 source extract (The Parker)
- `06-hfa-term-sheet-winter-2026-extract.txt` — Item 6 source extract (HFA term sheet)
- `07-parking-fee-in-lieu-extract.txt` — Item 7 source extract
- `07-white-plains-council-agenda-2021-09-13.pdf` — Common Council agenda, Sept 13, 2021 (Item 7)
- `07-white-plains-zoning-section8-parking.pdf` — Zoning Ordinance §8, older separate publication (City DocumentCenter View/623) (Item 7)

---

## Item 1 — Market rents by bedroom, White Plains — FOUND (LOCAL OBSERVED)

Source: RentCafe, AVE Hamilton Green, 5 Cottage Place, White Plains (470 units, built 2025, lease-up; page read Dec 10, 2026, floor plans "updated 7 days ago"). Asking base rents, from:
- Studio: $3,142 (534 SF)
- 1BR: $3,463 (686 SF); $3,751 (786 SF); $4,460 (893 SF)
- 2BR: $5,642 (1,104 SF) — from a RentCafe search extract for the property, NOT on the opened property page; treat as extract-only
- 3BR: $7,595 (1,417 SF); $8,040 (1,516 SF)
- Concession noted on the page: 1 month free on available 3BR floor plans, 13+ month lease, move-in by Dec 31, 2026 — the asking rents above are gross, before that concession.

Sister building, AVE Hamilton Green, 25 Cottage Place (RentCafe search pages; prices last updated Dec 1, 2026): Studio from $2,642; 1BR from $3,797; 2BR $4,768–$4,794; no 3BR figure published.

Affordable-side observed rents for Westchester are in the Parker rent schedule (Item 5/6 file): e.g., at 60% AMI — Studio $1,650, 1BR $1,752, 2BR $2,085, 3BR $2,394 (gross rents per HFA Attachment A; SONYMA memo notes they are shown net of the tenant utility allowance).

Not used: North White Plains (BRP, 296 units) is under construction and has published no rents.

## Item 2 — Affordable rent limits — FOUND (PUBLISHED TERMS)

Source: Westchester County, "2026 Income & Rent Program Guidelines — AMI, Sales & Rent Limits" (county PDF 26inclimguide52726.pdf, homes.westchestercountyny.gov). Full tables captured in the extract file. Headlines:
- County program AMI (4-person): 100% = $169,600; 80% = $135,700; 60% = $101,800; 50% = $84,800; 30% = $50,900; 120% = $203,550. (HUD FY2026 MTSP 4-person AMI for Westchester is $164,200 — a different series; the county table and the HFA Parker memo both use $169,600. Do not mix.)
- County underwriting standard: 1.5 persons per bedroom; housing costs capped at 30% of gross income, including tenant-paid utilities.
- HOME 2026 rent limits (effective June 1, 2026; county has adopted HOME limits for all its funding programs): High HOME (≤60% AMI) — Studio $1,910 / 1BR $2,048 / 2BR $2,459 / 3BR $2,833 / 4BR $3,140 / 5BR $3,447. Low HOME (≤50% AMI) — $1,487 / $1,593 / $1,912 / $2,210 / $2,465 / $2,720. Net rent = limit minus the HCR utility allowance (county schedule effective January 2026).
- Effective dates: MTSP/Section 8/NSP income limits May 1, 2026; HOME limits June 1, 2026.

Capture note: the county host refused every direct download attempt (curl exit 52, empty reply, across user agents/TLS settings; a wget attempt hung and was terminated). The document's full text and tables were captured through the browser text-extraction route and are saved as the extract file. The PDF binary itself is NOT in the folder — do not cite it as in hand.

## Item 3 — Property tax — FOUND (PUBLISHED TERMS, with two labeled exceptions)

All rates per $1,000 of assessed value unless stated otherwise. Detail in the extract file.
- City of White Plains, FY2026-27 city rate: **$257.64** (City Proposed Budget FY2026-2027, DocumentCenter View/12169, Budget at a Glance; FY2025-26 was $250.27). The budget was adopted May 26, 2026; the adopted-budget PDF is listed on the City's Budget Documents page but its file text was not separately captured — the rate is carried from the proposed budget book, with no change reported in any source read.
- Full FY2026-27 stack, from the same budget book's Schedule of Property Tax Rates (p. 281): City $257.64 + School District $764.07 + Westchester County $110.46 + sewer district $24.20 (Bronx Valley) or $29.42 (Mamaroneck Valley) + refuse disposal $13.11 = total $1,169.48 / $1,174.70. (The book marks the city and school figures "(3) Proposed.")
- School district: White Plains City School District Adopted Budget 2026-2027 — levy $209,822,066 (+1.60%), estimated rate $764.07 (2025-26: $742.52).
- County tables (Westchester County Tax Commission, county-published PDFs): 2025 city rate for White Plains $250.270000 (SWIS 551700); 2025/2026 school rate $742.530000. The county's 2026 municipal county-levy table is listed on the Tax Commission page but its PDF text was not captured; the FY2026-27 county rate used here ($110.46) is from the City budget schedule. Latest county-printed municipal county-levy rate captured for White Plains: 2025 levy, $101.9100. Countywide county general levy on full value: $2.27 per $1,000 full value for 2026 (2025: $2.29).
- Equalization rate (NYS ORPTS): final rate year 2025 for White Plains = **2.18%** (Westchester County "2025 Westchester County Equalization Table," marked final NYS rates: assessed $276,917,401 → full value $12,702,633,073). Dataset: ORPTS "Equalization Rates," data.ny.gov e6pv-77bh. Caution: the City budget book's assessed-valuation table applies 2.09% to the March 1, 2026 roll — a different roll year; do not mix. Residential Assessment Ratio 2025 = 1.55% (ORPTS dataset data.ny.gov bsmp-6um6; the White Plains row value was read from a secondary compilation of that dataset — flagged in the extract, not overstated).
- Full-value rates (SECONDARY COMPILATION of the NYS Comptroller's 2026 tables, brendanmurphyrealestate.com, updated Dec 3, 2026): combined $24.88 per $1,000 full value; school district $16.19; county $3.16. The OSC source page was captured but its 2026 .xlsx workbooks returned no readable text through the fetch tool (see route log), so these three figures are labeled secondary. DERIVED city full-value rate: $257.64 × 2.18% = $5.62 per $1,000.

## Item 4 — Land/sale comps — PARTIAL (LOCAL OBSERVED; official bulk route blocked, logged)

Two public-record development-site sales established:
- **90-114 Westmoreland Ave** — Westchester County acquisition of approx. one acre (approx. 44,432 SF) for up to **$8,810,000** for The Sheffield (154 units), County BOL Acts 2026-400/401/402 (adopted Aug 3, 2026); County press release, Oct 20, 2026. DERIVED: approx. $198/SF of land; approx. $57,208/unit.
- **60 S Kensico Ave** — sold **Apr 3, 2025 for $1,030,000**; 0.2 acres (8,712 SF); fully approved 12-unit multifamily site. Sources: Coldwell Banker MLS history (stated as derived from county public records), Real Estate In-Depth sale announcement (Houlihan Lawrence Commercial), PropertyShark deed record (recorded Apr 8, 2025, same price). DERIVED: approx. $85,833/unit; approx. $118/SF of land.
- Excluded after checking: 150 Bloomingdale Rd ($156,383,332, Oct 31, 2025 — stabilized asset) and 25 Bank St ($19,300,000, Jan 31, 2024 — existing 257-unit building). Neither prices land.

Route log (official file): ORPTS Sales Web (NYS Tax Dept Municipal Data Portal) is the official RP-5217 source — 10 years of sales, updated weekly (portal page captured). The application itself could not be read with the fetch tooling: a direct fetch of pad.tax.ny.gov returned a network error, and secondary sources describe Sales Web as CAPTCHA-gated. A live-browser session would be needed to pull a White Plains sales pull from Sales Web; that is a browser task, not a Clerk/FOIL/purchase route. The data.ny.gov assessment dataset (7vem-aaz7) contains no sale-price fields. County Clerk publishes no price list.

## Item 5 — Construction cost evidence, Westchester — FOUND (LOCAL OBSERVED / agency board book)

- **The Parker, Yonkers** (NYS HFA Board Book, Nov 12, 2026; memos dated Nov 5, 2026): TDC **$125,359,978** for 160 units; hard costs approx. **$80,055,588 = $511.92/SF** on approx. 156,400 SF residential. SONYMA memo prints hard cost $500,347/unit, "$512+ PSF," total cost $783,500/unit. Print discrepancies recorded as printed: HFA memo's per-unit TDC print is garbled ("$783,96x"); SONYMA risk section says $782,500/unit. Use the $125,359,978 total.
- **The Sheffield, White Plains**: total project cost approx. **$114.7M** for 154 units + approx. 5,000 SF retail + 238 parking spaces (County press release, Oct 20, 2026). DERIVED approx. $744,800/unit. No hard-cost split published. (A $36,000/space parking cost figure from an Aug 31, 2026 county committee discussion was NOT re-verified in this fetch, and parking cost assumptions are disregarded as brief inputs under the Dec 10, 2026 conventions in any event.)
- **North White Plains** (Governor's release, Nov 10, 2026): **$178M / 296 units** (DERIVED approx. $601,351/unit), mixed-income, two 6-story buildings + 383-space garage.
- **60 S Kensico Ave** (Westfair Communications, Nov 21, 2024): projected TDC $6,423,965 for 12 units (DERIVED approx. $535,330/unit) — trade-press projection, labeled as such.

## Item 6 — Westchester debt terms — FOUND (PUBLISHED TERMS)

Deal-level (The Parker, HFA/SONYMA memos, Nov 5, 2026):
- Construction: up to $83,960,000 tax-exempt/taxable bonds and mortgage loan ($524,737.50/unit); JPMorgan Chase letter of credit during construction; sized to the IRC 42(h)(4)(B) 25% test.
- Permanent: **$19,890,000 at 6.90%, 40 years**, SONYMA MIF-insured; $123,906/month; DSCR 1.15:1; I/E 1.07:1; approx. 15.87% of TDC; insurance conditioned on appraisal supporting LTV ≤80%.
- HFA Subsidy Loan $25,052,317 ($156,577/unit). 4% LIHTC annual allocation $4,514,854; LIHTC equity $39,388,162 at **$0.875**/credit; SLIHC $1,000,000/yr at $0.74 (equity $7,399,260); Brownfield credit equity $19,963,752; geothermal ITC equity $4,591,558; Yonkers HOME $1,500,000; County NHLA bought the site for $5,900,000 and conveys for $1; 25-year Yonkers IDA PILOT from $188,024/yr at 3% escalations; borrower equity ≥10% of TDC.

Program-level (HFA Affordable Rental Housing Term Sheet & Financing Guide, Winter 2026 — full key terms in the extract file): permanent loan max 80% LTV; DSCR minimum 1.15 for 15 years; SONYMA I/E minimum 1.05 (year 1) / 1.00 (years 2–15); expected permanent term 30 years / 30-year amortization (longer fully-amortizing terms case-by-case — the Parker print is 40 years); rate set by HFA at market (no rate printed in the sheet); commitment fee 2% of bond loans; servicing 0.25%; SONYMA MIP 0.50% of permanent mortgage; equity ≥10% of TDC; developer fee cap 10% of acquisition + 15% of other costs; hard-cost contingency 5% new construction.

Also printed (North White Plains, Governor's release): Housing Acceleration Fund loans are repaid with **3% interest** upon project completion; project debt/equity stack $120M Merchants Capital + $10M CPC + $18M HAF + $30M equity on a $178M budget.

## Item 7 — Parking fee-in-lieu, Zoning Ordinance §8.5.1 — FIGURE FOUND (PUBLISHED TERMS, county-published); resolution text itself not captured

**Standing note:** under Nikko's December 10, 2026 conventions, parking cost/fee assumptions are disregarded as brief inputs — parking prints as the code requirement (spaces) only. This item is delivered as a sourced fact for the record.

- Ordinance §8.5.1.3 (current codified text, amendments through Aug 3, 2026; full ordinance saved in this folder): the fee amount "shall be established pursuant to a fee schedule under a separate resolution adopted by the Common Council." The ordinance prints no dollar figure. Eligibility as codified: full fee-in-lieu inside the Central Parking Area; outside it, only within 250 feet of a municipal parking structure and capped at 5% of required spaces.
- Council action: Common Council agenda, September 13, 2021 (saved in this folder) — item 14, the §8.5 fee-in-lieu ordinance amendment; item 15, "Resolution amending the schedule for the payment of Fee-In-Lieu … pursuant to Section 8.5."
- The figure: **$20,000 per parking space** — Westchester County Planning Board referral letter WHP 21-021 (Aug 6, 2021) on the same amendment package: "The fee schedule would also be revised to set the fee-in-lieu at $20,000 per parking space." The letter's description of the eligibility expansion matches the ordinance text as now codified, corroborating adoption of the package substantially as referred.
- Caveat: the resolution's own full text was not retrieved (the agenda lists the item without the schedule text; no minutes/resolution PDF was captured). A secondary meeting summary (MyTown/theboringparts) describes a tier — $20,000 new development / $10,000 existing development (spaces four and over) — that no primary document read in this fetch corroborates. If the exact tiering ever matters, the open capture item is the Sept 13, 2021 minutes/resolution text from the City AgendaCenter. The pre-2021 schedule (per a Poughkeepsie planning presentation quoting White Plains) was $10,000/space up to 10 spaces and $20,000 for 11+ (new/additional floor area) — superseded.

---

## Route log (blocked / failed routes, as required)

1. Westchester County homes site (26inclimguide52726.pdf): direct curl failed repeatedly (exit 52, empty reply) under multiple user agents and TLS settings; one wget attempt hung and was terminated. Content captured via browser text extraction instead. PDF binary not in folder.
2. HFA term sheet PDF (ar.hcr.ny.gov): direct download returned a Cloudflare challenge HTML page, not the PDF (bad file deleted). Full text captured via browser text extraction; extract saved.
3. County Planning Board referral letter WHP 21-021 (planning.westchestercountyny.gov): direct curl returned exit 52 (empty reply). Full text read via browser extraction; substance saved in the Item 7 extract. PDF binary not in folder.
4. NYS Comptroller 2026 tax-table workbooks (.xlsx): the OSC landing page was captured; the workbook fetch returned no readable text through the fetch tool. Full-value figures therefore carried from a dated secondary compilation of those tables and labeled as such.
5. ORPTS Sales Web / pad.tax.ny.gov: direct fetch returned a network error; the app is interactive and described by secondary sources as CAPTCHA-gated. A live-browser session is the remaining route for a bulk White Plains sales pull. Not retried after the failure.
6. ORPTS Municipal Profiles (pad.tax.ny.gov): direct fetch failed with a network error; equalization/RAR values were instead captured from the County's published final equalization table and the data.ny.gov dataset landing pages, with the RAR row value's secondary provenance flagged.
7. City of White Plains adopted-budget PDF: listed on the City Budget Documents page; the link target could not be resolved through the fetch tool (page carried no resolvable outlinks). Figures carried from the proposed budget book (DocumentCenter View/12169) with adoption (May 26, 2026) established from City-committee reporting; flagged wherever relied on.

## MISSING / open items (nothing estimated)

- Item 4 bulk official sales pull (ORPTS Sales Web) — blocked as logged; two public-record comps delivered instead.
- Item 7 resolution full text / any new-vs-existing tiering — not captured; headline $20,000/space sourced to the County Planning Board referral letter.
- Item 3 county 2026 municipal county-levy PDF text and the City adopted-budget PDF text — not captured; figures carried from the City budget schedule and county 2025 tables as labeled.
- Item 2 county AMI PDF binary — not captured (text and tables captured in full).
