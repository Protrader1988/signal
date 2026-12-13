# Sub / Team Extraction — First Pass (Dec 12, 2026)

Per-project developer/owner, design team, GC and trade firms with license numbers and filed costs, extracted from NYC DOB records for (A) the three repeat filers in the filings-watch corpus, (B) a surname sweep for the developers Nikko named (LUMAJ, TINAJ, RROKU), and (C) every other Bronx owner/applicant entity with 3+ New Building filings in the corpus.

**Outputs:** `projects.csv` (362 projects), `team.csv` (1,554 team rows, 318 distinct firms/persons). Every row carries a `tag` listing all of its group memberships, so a per-developer or per-tier view is a filter, not a re-pull. Nothing is double-counted: a project appears once in projects.csv no matter how many tiers claim it.

**No phone numbers appear anywhere in this pass.** None of the three datasets publishes a phone field. Phones are a second-wave public-directory pass and are flagged as a gap below, never invented.

## Sources (all NYC Open Data, pulled Dec 12, 2026)

| Dataset | ID | What it contributed |
|---|---|---|
| DOB NOW: Build — Job Application Filings | w9ak-ipjd | owner names/business, design applicant + license + professional title, filing representatives, initial_cost, proposed units, filing status |
| DOB NOW: Build — Approved Permits | rbx6-tga4 | permittee firm + business address + license, work type, estimated_job_costs |
| BIS Job Filings | ic3t-wcy2 | legacy/BIS-era jobs: applicant + license + title, owner, initial_cost, units, status |

## Method

1. **Corpus anchor.** The filings-watch log (`filings-watch-log.md`, Sep 12 – Dec 11, 2026 window) yields 93 kept Bronx NB jobs. All 93 were located in the DOB NOW filings dataset.
2. **Per-job pulls.** For every project in scope, all filings and all permits were pulled by job number and merged; BIS records were matched in by BBL (lot) and attached where the BIS job is the same project type (NB↔NB, DM↔DM).
3. **Owner attribution.** In the DOB NOW filings, `owner_s_business_name` is a placeholder — "PR" or "NOT APPLICABLE" — whenever the owner is an individual; the real identity sits in the owner first/last name fields. A project's owner is the **modal** (most frequent) owner across its filings, with placeholder values filtered out. The same modal rule is used for applicant attribution checks.
4. **Applicant attribution (repeat-player tier).** A corpus job is attributed to the applicant named on its **New Building filing of record** (earliest NB filing). Attributing by the single first-returned filing instead gives slightly different counts for two firms; both readings are reported in the tier table notes.
5. **Permit costs.** Permittee rows are grouped per (job, work type, firm, license); `estimated_job_cost` is the **sum of that group's permit estimated_job_costs as recorded**. Renewals and multiple permits for the same scope are summed, so treat these as filed-cost totals per firm per job, not contract values.
6. **Roles** are mapped from the records' own labels: filing applicant title RA → architect, PE → engineer, GC → GC, any other title → "other trade" with the title preserved in `license_type`; permit work type General Construction → GC, Plumbing → plumbing, Sprinklers → sprinkler, Mechanical Systems → mechanical, everything else → "other trade (<work type as recorded>)". Filing representatives are carried under their own role.
7. **Permit license types** are reproduced exactly as recorded (codes "GC", "F", "P"). In the pulled data, GC-coded permittees hold the general-construction-family permits (foundation, structural, general construction, demolition, earth work…), while F- and P-coded permittees hold the plumbing / sprinkler / standpipe permits.

## Tier A — the three corpus repeat filers

| Filer | Corpus count | Job numbers extracted | Note |
|---|---|---|---|
| Westorchard Management | 9 filings | **10** | The corpus's 9 are 9 addresses. 2108 Colonial Ave carries two job numbers (X01482361 and the garage filing X01488743), and 3555 3rd Ave (X01480451), named in the corpus summary prose but not a table row, was located by owner search. |
| 773 Grote LLC | 5 filings | **5** | 1489–1495 Boston Rd: four demolition filings + the 1495 Boston Rd NB (28 units). Demo and NB jobs are separate project rows. |
| Gjushi Constr Co | 5 filings | **5** | 2110 Crotona Ave (72 units) + the four Baker Ave houses. |

A citywide name search on "Westorchard" returns hundreds of unrelated small jobs (271 distinct jobs on permits alone — it is a large property manager), so Tier A extraction is anchored to the corpus job numbers, not the name. The same anchoring applies to the other two filers.

## Tier B — surname sweep: LUMAJ, TINAJ, RROKU

A shared surname is not a single developer — LUMAJ and TINAJ are families with several individuals filing — so rows are tagged by surname only, exactly as matched.

**How the sweep was tightened.** Raw discovery across the filings and permits datasets returned 202 (LUMAJ), 64 (TINAJ) and 299 (RROKU) distinct jobs. Two cuts were applied, both counted here rather than silently dropped:

- **Filings-side only.** A project counts if the surname matches the owner or the filing applicant in a filings dataset. Matches that appear **only as a permittee** (a trade firm pulling permits on someone else's project) are a trade footprint, not the developer's projects: LUMAJ 28 jobs, TINAJ 19, **RROKU 232** (Gjovan Rroku's firm works as GC/permittee across the Bronx — that footprint is real and worth a second-wave pull, but it is not extracted as projects here).
- **New Building + Full Demolition jobs only.** Alteration-type filings-side matches (LUMAJ 116, TINAJ 34, RROKU 29) are predominantly small homeowner/trade jobs where a shared surname does not identify the named developers' projects. They are counted here, not extracted.

| Surname | DOB NOW NB/DM projects | BIS NB/DM records found | …of which standalone projects | …merged as twins into DOB NOW projects | Total projects in projects.csv |
|---|---|---|---|---|---|
| LUMAJ | 57 (24 NB + 33 DM) | 149 | 148 | 1 | **205** |
| TINAJ | 10 (7 NB + 3 DM) | 31 | 30 | 1 | **40** |
| RROKU | 38 (7 NB + 31 DM) | 3 | 3 | 0 | **41** |

BIS totals behind those NB/DM numbers (all job types): LUMAJ 360, TINAJ 58, RROKU 10 records.

**People the records name** (filings-side, by filing count): LUMAJ owners — Robert Lumaj (115 filings), **Paulin Lumaj (113)**, **Vilson Lumaj (64)**, Tonin (47), Prel (24), Nicky (19), Frank (17), Emiljan (10). Nikko named "Paul Lumaj"; the records' full form is **Paulin** — flagged here, not asserted to be the same person. TINAJ owners — Anton (34), Simon (17), Leonard (12), Nikoll (11), Alfons (9), Pjerin (1). RROKU — **Gjovan Rroku** is owner on 103 filings and filing applicant with professional title "GC" on 37; his permittee firm appears in team.csv as **New Line Construction LLC, license 622546** on Rroku projects.

Geography as found: filings-side matches are Bronx except one LUMAJ job in Queens.

## Tier C — main repeat players (3+ corpus NB filings)

Ranked by corpus NB count. Entities already covered by Tier A or the surname sweep are marked, and every project carries all of its tags — the tier adds no duplicate rows.

**Owner side (≥3):**

| Owner entity (as recorded) | Corpus NB | Covered by |
|---|---|---|
| Westorchard Management | 3 | Tier A |
| Yitzi Salamon | 3 | this tier (X01408506, X01430280, X01458069) |

Owner-side near-misses at 2 each: 781-783 Elsmere Pl (an address recorded in the owner field), Grun Group LLC, Continental Construction, ZLB, Paramount Homes Manage, Madison Tower LLC, Revamp NYC. Grun Group LLC is a counting-rule edge case: 3 corpus jobs under a first-filing attribution, 2 under the modal rule — all 3 of its jobs are nevertheless in this deliverable via applicant-tier tags.

**Applicant side (≥3, attributed to the NB filing of record):**

| Applicant (as recorded) | Corpus NB |
|---|---|
| Nikolai Katz Architect | 17 |
| Grid Drafting and Consulting LLC | 12 |
| NODE Arch, Engin, Consult, PC | 9 |
| Badaly Architects | 7 |
| Leandro Nils Dickson Architect, LLC | 4 |
| KMA Designs LLC | 4 |
| Becall Engineering Services Inc. | 3 |
| Fred Geremia, Architects & Planners | 3 |
| Lester Katz, R.A. | 3 |

Notes: NODE's 9 split across two name strings as recorded ("NODE ARCH, ENGIN, CONSULT, PC" on 6, "NODE ARCHITECTURE, ENGINEERING, CON…" on 3) — one firm, tagged uniformly. Gerald Caliendo Architects reaches 3 only under first-filing attribution; on the NB filing of record it has 2, so it sits below the tier threshold and is named here instead. Under a most-frequent-applicant (modal) reading, the heaviest filers on corpus jobs are discipline engineers filing subsequent filings — Vasilios Artemiou PE (modal on 8 jobs), Hazi Engineering (5), Elevated Engineering NYC (4), R & O Engineering (4) — all present in team.csv as applicants on those jobs.

## Gaps and empty fields (named, not papered over)

- **Phone numbers: none, anywhere.** Not a field in any of the three datasets. Second wave = public-directory pass against the firm names/addresses/licenses captured here.
- **`filing_initial_cost` is weak.** Blank on 250 of 362 projects, and where the DOB NOW filings carry a value it is frequently a nominal per-filing figure ($10,000–$100,000 on multi-unit buildings) — reproduced as recorded, but it is **not** a project cost. The substantive filed costs in this pass are the permit `estimated_job_costs` (479 permit-group rows carry them).
- **Units blank on 174 projects** — demolition jobs and BIS records without a proposed-unit count.
- **84 of the 181 DOB NOW projects have no permits yet** (still in filings) — their teams are filings-side only: owner, design applicant, filing representative.
- **No electrical rows.** No "Electrical" work type appears among the permits pulled for these jobs; electrical permittees are not in this extract.
- **No GC/superintendent field exists in the filings datasets.** GC rows come from permits (General Construction permittees) and from filing applicants titled GC. There is no standalone construction-superintendent field in any of the three datasets.
- **BIS-era trade permittees are not in the BIS filings dataset** — they live in the legacy Permit Issuance dataset, not pulled in this pass, so older projects' trade teams are thinner than their DOB NOW-era equivalents.
- **BIS owner fields are reproduced verbatim**, including occasional placeholder text (e.g. an owner recorded as "OWNER") and contractor names recorded in the owner business field.

## What a second wave would add

1. Phone numbers via public directories, matched on firm name + license + address from team.csv.
2. Legacy Permit Issuance pull to fill BIS-era trade teams (electrical included, where that dataset carries it).
3. The RROKU permits-side footprint (232 jobs) extracted as a trade-footprint table — where Gjovan Rroku's firm works as GC for other developers.
4. PW3 cost affidavits from the DOB NOW portal document lists for accepted jobs, to replace the nominal filings-side cost figures.
5. The counted-not-extracted alteration-type surname jobs (179) reviewed for any that are in fact the named developers' projects.

## Files

- `projects.csv` — 362 rows: filer, job_number (BIS twin numbers appended where merged), address, borough, owner_entity, filing_initial_cost, units_if_known, job_status_if_known, sources_used, tag.
- `team.csv` — 1,554 rows: job_number, address, role, firm_or_person_name, license_number, license_type, business_address, estimated_job_cost (permits only), source_dataset, tag. Role counts: owner/developer 371, architect 251, engineer 225, filing representative 172, GC 97, plumbing 59, sprinkler 53, mechanical 35, other trades 291 (foundation, structural, support of excavation, demolition, fence, earth work, standpipe, curb cut and similar, each labeled with its recorded work type).
- Working files (pull scripts, cached records, stats) are in `scratch/` alongside this folder.
