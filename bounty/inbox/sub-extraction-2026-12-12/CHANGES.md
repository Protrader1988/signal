# D2 backfill — placeholder owners replaced (Dec 13, 2026)

Defect D2 (Claude legitimacy audit): extraction rows carrying a placeholder owner
("NA" / "N/A" / "NONE") inherited from the DOB source record were excluded from the
platform developer index. This pass backfills every one from source.

## Method

The placeholders came from the BIS job filing record itself: the extraction had taken
only `owner_s_business_name` from NYC Open Data dataset ic3t-wcy2 (DOB Job Application
Filings / BIS), which is "N/A"/"NA"/"NONE" on these jobs. Each affected job was
re-queried by job number against ic3t-wcy2, and the owner was filled from that same
record's own owner fields: `owner_s_business_name` where it states a real value,
otherwise `owner_s_first_name` + `owner_s_last_name`, copied exactly as the record
spells them (spellings are per-record and were not harmonized — e.g. job 200934686
states ANTORN TINAJ while job 200949073 states ANTON TINAJ). No owner was invented;
every new value below is stated verbatim in the cited source record for that job.

Corroboration check: MapPLUTO (64uk-42ks) `ownername` was sampled for 6 of the 48
jobs. PLUTO names the tax lot's current owner of record, which differs from the
filing-time owner on all 6 sampled lots — job 200874991 (1928 Holland Ave): BIS
owner PAUL LUMAJ, PLUTO ownername CORTORREAL, MINERVA; job 200916401 (1227 Morrison
Ave): PAUL LUMAJ vs ACE 1227 LLC; job 220038803 (1520 White Plains Rd): GAZ HAZHARI
vs GO 1 LLC; job 240299431 (2001 Creston Ave): ROBERT LUMAJ vs 2001 CRESTON LLC;
job 210001923 (624 Baker Ave): ANTON TINAJ vs AVA ROSE PROPERTY INC; job 220734490
(3377 Sedgwick Ave): ANTON TINAJ vs ANE 3377 LLC. The fill follows the BIS filing
record, which is the source of the extraction's owner field; PLUTO ownername is a
different fact (current lot owner) and does not override the filing's stated owner.

## Counts

- Placeholder owner cells found: 95 (projects.csv owner_entity: 47 — "NONE" 18,
  "N/A" 16, "NA" 13; team.csv owner/developer firm_or_person_name: 48 — "NONE" 18,
  "N/A" 17, "NA" 13). Strictly "NA"/"N/A" cells: 59, matching the audit count.
- Unique jobs affected: 48 (all Bronx; surname sweeps LUMAJ and TINAJ).
- Filled from source: 95 of 95 cells (48 of 48 jobs). Source split: ic3t-wcy2
  owner_s_first_name + owner_s_last_name — 47 jobs; ic3t-wcy2 owner_s_business_name
  — 1 job (220682688, 1916 LONGFELLOW LLC).
- OWNER NOT IN SOURCE (unresolved): 0.

## Every row changed

Source for every row below: NYC Open Data ic3t-wcy2 (BIS job filings), record for
the job number shown; field as noted.

| File | Job number | Address | Old value | New owner | Source field |
|---|---|---|---|---|---|
| projects.csv | 200916401 | 1227 MORRISON AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200949215 | 1559 ZEREGA AVENUE | N/A | TONY LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220052939 | 156 MORTON PLACE | NA | VILSON LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200949199 | 1561 ZEREGA AVENUE | N/A | TONY LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201128216 | 1728 MELVILLE STREET | NA | Tonin Lumaj | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200936853 | 1732 VAN BUREN STREET | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200970262 | 1732 VAN BUREN STREET | N/A | POORAN DULICHAND | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220682688 | 1916 LONGFELLOW AVE | N/A | 1916 LONGFELLOW LLC | ic3t-wcy2: owner_s_business_name |
| projects.csv | 200874991 | 1928 HOLLAND AVENUE | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201037608 | 1991 ARTHUR AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220734276 | 2040 MCGRAW AVENUE | N/A | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220550936 | 2234 BLACKROCK AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220550829 | 2234GAR BLACKROCK AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200991819 | 2355 POWELL AVENUE | N/A | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200907947 | 2468 GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200907956 | 2470 GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200907965 | 2470A GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200949162 | 2552 MATTHEWS AVENUE | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201104893 | 2735 MORGAN AVENUE | NA | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220588148 | 3136 BUHRE AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220588139 | 3136GAR BUHRE AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201073140 | 505 TAYLOR AVENUE | NA | ALBANA LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 240292795 | 637 EAST 223 STREET | N/A | ROBERT LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220641937 | 722 E 216 ST | NONE | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201098819 | 780 WARING AVENUE | NA | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220038803 | 1520 WHITE PLAINS ROAD | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220038812 | 1520 WHITE PLAINS ROAD | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 201050904 | 1815 PAULDING AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200949082 | 1938 FOWLER AVENUE | N/A | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200949073 | 1940 FOWLER AVENUE | N/A | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 200934686 | 1942 FOWLER AVENUE | N/A | ANTORN TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220614985 | 1950 HOBART AVENUE | NONE | PJERIN TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220098285 | 2019 MULINER AVENUE | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220022696 | 2344 QUIMBY AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220402026 | 2760 DECATUR AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220734490 | 3377 SEDGWICK AVENUE | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220173336 | 3527 BRUCKNER BLVD | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220168146 | 3529 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220173345 | 3529 BRUCKNER BLVD | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220220623 | 3529 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220679086 | 3531 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220691277 | 3531REAR BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220679077 | 3533 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 220679068 | 3533GAR BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 210075988 | 618 MEAD STREET | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 210075979 | 620 MEAD STREET | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| projects.csv | 210001923 | 624 BAKER AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200874991 | 1928 HOLLAND AVENUE | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200907947 | 2468 GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200907956 | 2470 GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200907965 | 2470A GLEBE AVENUE | N/A | PAULIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200916401 | 1227 MORRISON AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200934686 | 1942 FOWLER AVENUE | N/A | ANTORN TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200936853 | 1732 VAN BUREN STREET | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200949073 | 1940 FOWLER AVENUE | N/A | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200949082 | 1938 FOWLER AVENUE | N/A | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200949162 | 2552 MATTHEWS AVENUE | N/A | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200949199 | 1561 ZEREGA AVENUE | N/A | TONY LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200949215 | 1559 ZEREGA AVENUE | N/A | TONY LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200970262 | 1732 VAN BUREN STREET | N/A | POORAN DULICHAND | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 200991819 | 2355 POWELL AVENUE | N/A | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201037608 | 1991 ARTHUR AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201050904 | 1815 PAULDING AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201073140 | 505 TAYLOR AVENUE | NA | ALBANA LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201098819 | 780 WARING AVENUE | NA | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201104893 | 2735 MORGAN AVENUE | NA | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 201128216 | 1728 MELVILLE STREET | NA | Tonin Lumaj | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 210001923 | 624 BAKER AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 210075979 | 620 MEAD STREET | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 210075988 | 618 MEAD STREET | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220022696 | 2344 QUIMBY AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220038803 | 1520 WHITE PLAINS ROAD | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220038812 | 1520 WHITE PLAINS ROAD | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220052939 | 156 MORTON PLACE | NA | VILSON LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220098285 | 2019 MULINER AVENUE | NONE | GAZ HAZHARI | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220168146 | 3529 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220173336 | 3527 BRUCKNER BLVD | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220173345 | 3529 BRUCKNER BLVD | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220220623 | 3529 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220402026 | 2760 DECATUR AVENUE | NA | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220550829 | 2234GAR BLACKROCK AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220550936 | 2234 BLACKROCK AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220588139 | 3136GAR BUHRE AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220588148 | 3136 BUHRE AVENUE | NONE | PAUL LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220614985 | 1950 HOBART AVENUE | NONE | PJERIN TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220641937 | 722 E 216 ST | NONE | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220679068 | 3533GAR BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220679077 | 3533 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220679086 | 3531 BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220682688 | 1916 LONGFELLOW AVE | N/A | 1916 LONGFELLOW LLC | ic3t-wcy2: owner_s_business_name |
| team.csv | 220691277 | 3531REAR BRUCKNER BLVD | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220734276 | 2040 MCGRAW AVENUE | N/A | TONIN LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 220734490 | 3377 SEDGWICK AVENUE | NONE | ANTON TINAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | 240292795 | 637 EAST 223 STREET | N/A | ROBERT LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |
| team.csv | X00481378 + BIS 240299431 | 2001 CRESTON AVENUE | N/A | ROBERT LUMAJ | ic3t-wcy2: owner_s_first_name + owner_s_last_name |

## Unresolved

None. Every placeholder job's own BIS record states a real owner in its owner
fields, so no row is left as OWNER NOT IN SOURCE.
