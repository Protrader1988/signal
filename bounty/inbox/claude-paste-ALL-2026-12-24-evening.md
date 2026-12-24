# Claude paste: Nikko's rulings, audit defects, wave-2 status, Dec 24, 2026 (ONE paste; supersedes this evening's two separate pastes)

This paste replaces the audit-defects paste and the wave-2 paste sent earlier this evening. Do not file those two separately; everything in them is here, plus Nikko's rulings.

## Part 1. Nikko's rulings, in his words (Dec 24, 2026)
"D3b only on hillside, no neeed to round square feet, broker voice batch I can do on my own"

- D-3b is decided: fill works_at_120 and works_at_125 on the UNVERIFIABLE row only, 178-02 Hillside Ave, Queens (142,680 BSF: $17,121,600 at $120, $17,835,000 at $125). The five FAIL-ZONING rows (142-16 180th St, 86-02 Santiago St, 138-39 Centreville St, 744 Castleton Ave, 490 Harold St) keep blank works_at by rule. Close D-3b.
- Rounding is decided: no change. The engine keeps truncating whole square feet; 16 Cottage St stays 8,280 BSF. Close the rounding item.
- Broker voice: Nikko handles the confirmation batch himself. No action for Claude.

## Part 2. Internal-audit defect fixes
Six classes from the Dec 23, 2026 internal audit and supervisor counts. Apply in order; report per item what changed and what could not be fixed under its rule.
1. Supersede the three dead PASS rows (do not delete): 681 Tremont Ave (superseded the same day by its CLOSED-OR-STALE row; a laundromat business plus leasehold, not a land sale), 2443 Poplar St (superseded; stale pre-construction memo, site built in 2024 as a shelter), 1601 Bronxdale Ave (PASS at $120,000,000 on a "reportedly seeking" press figure). Append to each row's reason text: "SUPERSEDED: see the later row for this address; do not present as a live deal." If the engine or Finder needs a machine-readable flag, add it per the file's existing conventions and say what you did.
2. Cent fix: 3061 3rd Ave price_per_bsf 121.08 to 121.10 (the brief already prints 121.10).
3. Bare-cite sweep: 73 evaluated rows filed before Dec 23, 2026 carry a bare "ZR 23-" cite in reason text. Sweep every bare ZR cite in evaluated.csv to the section-sign form. Report the count.
4. OVER-ASK blank urls: 59 of 118 OVER-ASK rows have a blank url. Where listings.csv carries a source URL for the same address, copy it in. Where none exists anywhere in the files, leave blank and list the address in your report as source-unrecorded. Do not construct a URL.
5. Listings legacy blanks: 41 of 92 listings.csv rows carry blank screen or bsf_governing fields. Fill each from the matching evaluated.csv row for the same address where one exists. Where none exists, leave blank and list the address in your report.
6. Duplicate evaluated rows: 33 addresses carry two or more rows. Do not delete any. Append to every row except the latest, in reason text: "EARLIER ROW: superseded by the <date> row for this address." Report the address list. The 325-329 Newark Ave pair is excluded: its price conflict ($4,400,000 filed against a $4,800,000 broker flyer) is being re-read from the live offering in Muse's lane before either figure is touched.

## Part 3. Wave-2 status for the seven clerk-held towns
The Elmsford route (search-engine queries against the municipal domain aimed at the DocumentCenter, direct DocumentCenter and library reads, GIS and planning pages) was run against every town still held for want of a sheet. No town converted. Each town README carries a dated Dec 24, 2026 second-wave addendum; the updated READMEs travel with this paste. Update the held-with-cause entries to two-wave status:
- Pleasantville (64): the DocumentCenter's only zoning map item is the sheet the Village itself marks not official; the only other depiction, the 1995 Master Plan figure, is disclaimed by the plan's own text.
- Sleepy Hollow (94): no map item of any kind in the DocumentCenter; the Dover, Kohl materials are proposals only per the Village's own newsletter. Section 450-6B makes the Clerk's annotated original the final authority.
- Pelham (32): no sheet of the Village's own; its consultant's memo cites the county compilation as the zoning map. The L.L. No. 1-2025 extension parcels carry Business-1 by force of law.
- Rye City (21): no map document indexed; the site stays blocked on both routes. The one untried route is Nikko opening ryeny.gov in the live browser himself.
- New Castle (4): no map item; the Natural Resources Inventory zoning figure is an inventory depiction.
- Harrison (32): no DocumentCenter; the Town's own FAQ states the zoning information "is not online."
- Mamaroneck Town (28): the Laserfiche library enumerated document by document, no map document in it. Text-fixed item: L.L. No. 5-2013 section 8 directs the Clerk to create a revised map substituting "B-R" for "B" and "SB-R" for "SB" (relabeling only); the directed map is not in the library.
- County YEARUPDATED extraction (closes the owed item): all four county-wave towns are uniformly vintage 2011 in the county zoning layer (Mamaroneck Town 35 polygons, Elmsford 23, Harrison 51, Bedford 72). No verdict changes; recorded in each town README.
