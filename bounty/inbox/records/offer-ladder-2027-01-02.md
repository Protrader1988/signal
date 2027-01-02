# Offer ladder replaces the ceilings (Nikko, Jan 2, 2027)

Ruling (Nikko, in chat, Jan 2, 2027): no ceiling. The $120 / $125 ceilings and the $80-$100 opening band are retired, because two ceilings read as confusing. The $150/BSF screen stays.

## What every brief prints now

- Price lines: offer range $80-$120/BSF; screen / track at $150/BSF; no ceiling.
- Offer range in dollars: lawful BSF x $80 to lawful BSF x $120.
- The ladder: each offer price from $80 to $150/BSF in $10 steps, in dollars. Where there is an ask, each step also shows the % below the ask, or the headroom where the ask is already under that step. $80-$120 is marked as the offer range, $130-$140 as above the range and under the screen, and $150 as the screen line.
- NYC briefs keep the recycle break-even and the open / settle / walk from the break-evens.

## Rules that moved with it

- Band of an ask: OFFERABLE at or under $120/BSF (was $125), IN-SCREEN $120-$150, OVER-SCREEN above $150. Two Bronx listings moved from OFFERABLE to IN-SCREEN: 1074 University Ave ($123.00/BSF) and 3061 3rd Ave ($121.10/BSF).
- Off-market NYC economics (the max-payable test) run at $120/BSF, the top of the offer range (was the $125 ceiling). The open / settle / walk ladder never goes above $120/BSF. Route 2's max viable price search also tops out at $120/BSF.
- The finder ranks listings by distance under $120/BSF (was $125).
- Data fields: ceiling_125, ceiling_120, rung_110 to rung_80, opening_low and opening_high are replaced by at_80 ... at_150 (and at_k_vs_ask in the finder). Big sites: land_per_unit_125 is now land_per_unit_120.
- The retired wording check (town_schema.RETIRED) now also refuses "ceiling (max)", "standard ceiling", "$125/BSF" and "opening offer" in any brief.

## Rebuilt

All 47 expansion towns, the six live towns, the Bronx briefs, the NYC finder and the listing intake. The NYC off-market index (12,852 parcels) is rebuilt by the bounty-offmarket workflow. It takes about 90 minutes, so it runs on GitHub, not in a session.
