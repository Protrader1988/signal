# New geography checklist

A geography goes live when its rule pack (`bounty/rules/<id>.json`) is complete, every item below is sourced and dated, and its acceptance suite passes. The engine reads paths, filters and screens from the pack through `bounty/rules/pack.mjs` (select with `BOUNTY_GEO=<id>`). A pack whose `status` is not `LIVE` refuses to load unless `BOUNTY_ALLOW_DRAFT=1` is set. The Bronx pack (`bronx.json`) is the reference. The Yonkers draft (`yonkers_draft.json`) is the worked non-NYC example.

No geography opens without Nikko's go. Nothing from a new pack feeds a letter until Muse verifies it against its test.

Status discipline: a pack's `status` line and its `acceptance` block must say the same thing, and any open `MISSING` or `UNREAD` item is carried in the status line (no unqualified "5 of 5" while items are open). The builder never writes "VERIFIED" into its own pack, scope entry or commit: the furthest a builder's status goes is "awaiting Muse verification". The verification stamp is Muse's to apply after a live check.

## 1. Parcel layer

- [ ] Official parcel source named and dated: NYC MapPLUTO, or a county tax-parcel service (Westchester County GIS for Yonkers).
- [ ] Parcel ID scheme: BBL for NYC; print key (SBL) for NYS municipalities. Set `bbl_prefix` or its equivalent filter.
- [ ] Lot area, frontage and geometry for each parcel. Frontage is measured edge by edge where no lot-width field exists.
- [ ] Address index built (`address_index`), with town match and address-suffix patterns set.
- [ ] Ownership and recording source: ACRIS in NYC; the county clerk elsewhere. If the clerk has no open bulk API, name the gap.
- [ ] Snapshot step added to `bounty/snapshot/build.py`, with a cadence and a manifest entry.

## 2. Official zoning source

- [ ] Source fetch (standing, Nikko 2026-12-08): Muse finds and delivers the town's official sources (its own zoning map or GIS layer, the code publisher's district texts and tables, amendments, municipal records) as verbatim files with provenance in bounty/inbox/<town>/ or the goal workspace, with an inventory. Claude sends the town's needs list at build start in the Job 17 acceptance shape and programs from what is delivered. A source Claude cannot reach goes on the needs list; it is never replaced by a county compilation, a third-party mirror or name-parsed rules.
- [ ] Expansion zoning rule (Nikko, 2026-12-08): the town's own adopted code, read district by district from the official municipal source. 20+ unit multifamily counts only where the code permits it as-of-right, with district and section cited. No county or regional generalizations, no assumed or typical district rules. A town whose code cannot be read from an official source stays unbuilt, with the gap named.
  - Amended (Nikko, 2026-12-08 23:26 EST, relayed by Muse): the town test is 6+ unit multifamily as-of-right; 20+ towns build first, 6+ towns queue behind them. Expansion geographies only.
- [ ] The governing code, with its amendment date (for example, Yonkers Code Ch. 43, Table 43-3 through Ord. 4-2025).
- [ ] District layer from the municipality, or a district per parcel from the county service. A parcel with no district reads MISSING.
- [ ] For each district: FAR, lot area per unit, minimum lot area and width, height and coverage. These go in a rules module like `rules_nyc.js`, with every value cited to its table.
- [ ] Inclusionary rules: the local affordable set-aside and any density bonus. NYC's UAP and MIH do not carry over.
- [ ] Parking requirement table computed from the actual bedroom mix. Never an averaged ratio: the Yonkers draft's 1.4 spaces/unit is an average and must be replaced by Table 43-4 applied per bedroom.
- [ ] Street-width or height rules that depend on the fronting street, and their data source.
- [ ] Invariant tests, like the Bronx R6 2.20 / 3.90 test, for each district the finder targets.

## 3. Rent schedule sources

- [ ] Market leg: the voucher payment standard of the local PHA, sourced and dated. For Yonkers that is MHACY or the Westchester County PHA, not HPD.
- [ ] HUD area: the Westchester County HUD Metro FMR Area, not the New York HMFA.
- [ ] Affordable leg: the program rent tables that apply locally (HCR / HUD income and rent limits for the county).
- [ ] An observed, dated market check (Muse's market_rents.csv rows for the local ZIPs).
- [ ] Every cell missing for a ZIP reads MISSING. Nothing is interpolated from a neighbouring area.

## 4. Program differences

- [ ] Program layer: start from the Job 15 inventory for the geography (`bounty/rules/expansion/westchester_programs.json`, `nj_programs.json`, `ct_programs.json`, rendered by `node bounty/engine/expansion_coverage.mjs` to `bounty/data/expansion_program_coverage.md`). Town sequence: `bounty/rules/expansion/town_scope_draft.json`.
- [ ] City programs drop out. 485-x, HPD (NCF, NCP), HDC and NYCAF are NYC only.
- [ ] Local tax exemptions sourced: RPTL 421-series as adopted locally, a PILOT through the local IDA, and any local abatement.
- [ ] State programs that carry over: HCR 9% / 4% (bonds through HFA), HTF, HAF, CIF, NYS HOME, NYSERDA, DEC BCP. Re-check each for geographic set-asides.
- [ ] Federal programs that carry over: LIHTC, QCT / DDA (Westchester tracts), HOME, FHA 221(d)(4), FHLBNY AHP.
- [ ] Wage rules: no 485-x wage floor. Prevailing wage under NYS Labor Law §224-a and Davis-Bacon still bind where their triggers are met.
- [ ] Borrower gates and developer-fee caps per program, from the governing documents.

## 5. Flood and environmental

- [ ] FEMA NFHL zones and panels for the county.
- [ ] NYS DEC remediation sites and spill incidents (statewide datasets: change the county filter).
- [ ] The local equivalent of NYC (E) designations, if any. Yonkers has none on an open dataset; name the gap.

## 6. Screen and lanes

- [ ] $/BSF screen, build floor and unit divisors confirmed by Nikko for the geography. The Bronx values do not carry over by default.
- [ ] Partner-lane rules restated for the geography. JOHN covers B2 outside the Bronx under the current rule.

## 7. Go-live gate

- [ ] Pack `status` set to `LIVE` by Nikko's decision.
- [ ] Acceptance suites pass on the new geography's briefs: the envelope invariants, the Job 13 consistency audit, and a cold brief.
- [ ] The portfolio view shows the geography's briefs separately, with their own data-as-of date.

## Gaps and needs lists: digital routes only (Nikko standing rule, 2026-12-09, via Muse)
- No needs list, gap note or report proposes buying a document, a City Clerk certified copy, or a FOIL request. Not as a finish route, not as a fallback.
- A source that blocks Claude goes on the needs list as a FETCH PROBLEM for Muse, with the exact URL or portal named.
- No gap is written as unobtainable until an online exhaustion log is attached: publisher portal, DocumentCenter, the municipality's full ArcGIS org, DOS local-law filings, agenda packets, archive copies (Wayback). A tool that fails to render a page is a tool limit: name the tool and how it failed.
- "Not found" is written only after a second wave with different angles also comes back empty.

## Scope (Nikko, 2026-12-08; relayed by Muse 2026-12-09). Towns not listed are out: no pack.
- NYC: Bronx live; Brooklyn IN for DUMBO and Williamsburg only; Queens IN for Astoria and Whitestone only. Staten Island, LIC, the rest of Brooklyn and Queens, and Long Island OUT.
- Westchester: Yonkers, New Rochelle, White Plains, Mount Vernon, Peekskill, Rye, Port Chester, Ossining, Tarrytown, Sleepy Hollow, Mamaroneck, Harrison, Greenburgh, Elmsford, Dobbs Ferry, Hastings-on-Hudson, Irvington, Mount Kisco, Briarcliff Manor, Pleasantville, Croton-on-Hudson, Cortlandt, Yorktown, Mount Pleasant, New Castle, Bedford, Somers, North Castle, Eastchester, Scarsdale, Bronxville, Tuckahoe, Pelham, Larchmont, Ardsley. Removed: Buchanan.
- Fairfield County (final 10): Bridgeport, Stamford, Norwalk, Danbury, Greenwich, Fairfield, Westport, Darien, New Canaan, Ridgefield.
- North Jersey (final 8): Newark, Jersey City, Fort Lee, Edgewater, Hoboken, Weehawken, Montclair, Clifton.
- Derived district basis (Nikko, 2026-12-09): where a town has no digital official map, a per-parcel layer may be derived from the town's own adopted or official map depiction plus its filed amendments, labeled DERIVED, with method, accuracy checks and person-check parcels stated; the adopted map stays the legal record (New Rochelle, Peekskill).
