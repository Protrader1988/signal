# Sweep: route caps presented as a lot's units, BSF or ceiling (Dec 24, 2026)
Rule (Nikko, platform-wide): envelope first (law, code, zoning, massing, FAR), then the units that envelope holds; routes after, each cap labeled as the route's cap.

## Searched
- All 53 town rule files (bounty/rules/expansion/towns/*_rules.json) for every unit or floor-area cap field (cap_units, bsf_cap, density_sets_count) and the engine paths that apply them (bounty/engine/expansion_town.py: forms, simple, density_only).
- All town briefs (bounty/data/town_briefs/*) through the rebuild of every town with a cap.
- bounty/inbox evaluated.csv (639 rows), offmarket.csv (329), underwriting.csv (90), listings.csv, zoning.csv; bounty/data ct_deals.json and feasibility_sites.json; the approval-basis sets (the Darien PA 25-1 set; the PA 25-1 ruling run).

## Instances found and conformed
- ENGINE (the class): `cap_units` set the lot's printed unit count to the route or form cap (BSF and ceiling were already kept on the envelope by the Dec 20 ruling, so no ceiling was wrong). Now the unit line is what the envelope holds under the district's own density rule (or the labeled 795 SF figure), and the cap prints as "ROUTE CAP: ... a cap of that route, not the lot's count (the envelope holds N)". The density_only path, which also shrank BSF to the capped units, is conformed the same way (no district used it with a cap).
  - Westport: 109 briefs, unit line changed (Transit Community Middle Housing Development, 2 to 9 by Summary Review, §43-5.2A).
  - Greenwich: 196 of 285 briefs (TCMH route, §6-205(b), PLPZ 2026 00190).
  - Norwalk: 7 briefs (CD-3 as-of-right ceiling 29 DU per development, Site Plan; over 29 Special Permit, §8.4.8; CD-3C 149).
  - Montclair: 1 brief (R-3 / OR-3, 24 families per building).
  - Bridgeport: the form text in all 7,649 briefs now reads "route cap N units ... = N units the envelope holds"; unit counts are unchanged except where a form cap bound (MXN 8 and 6, RX1 6, NX2 6 per building form).
  - Ceiling lines changed in none of them.
- DANBURY inbox rows:
  - offmarket.csv, 66 Lake Ave Ext: 9 units / 9,450 SF / $1,134,000 were the CG-20 middle-housing route figures written as the lot's. Withdrawn as lot figures by an appended conform note. The row was already FAILS (the adopted layer maps the lot RA-40).
  - listings.csv, 92 North St: "capped at 9 units = ~7650 SF" and $92.16/BSF were route figures. Withdrawn as lot figures by an appended conform note. Its envelope needs a lot area the row does not carry (named open item).
- DARIEN PA 25-1 set: 33 BSF figures restored to the envelope (see the Darien conforming note).

## Judged NOT a leak (with reason)
- Ossining OST:NC bsf_cap 12,000 SF: a code aggregate floor-area cap per lot (Town Ch. 200 §200-23), a rule of the lot under zoning, not a route.
- Yorktown density_sets_count: the district's own density rule sets the count (Dec 21 ruling); that is the envelope's unit basis.
- 8-30g everywhere: printed as an appeals route or context, never priced (rule lines in Bridgeport, Norwalk, Westport, Stamford, Greenwich; ct_programs.json). No brief uses an 8-30g program size as a lot figure.
- Danbury engine briefs: the CG-20 and CA-80 middle-housing districts are held and not priced, so they carry no route figure as a lot figure.
- evaluated.csv and underwriting.csv FAIL-NOT-ASOFRIGHT rows: they state no route yield as the lot's units. Underwriting 92 North St carries units 9 in a FAILS affordable-route row, where it is the route's figure in a route analysis: not a lot description, left as filed.
- Darien DB note e (6/7) and NH 12 DU/acre: district density rules, the envelope's own unit basis.
