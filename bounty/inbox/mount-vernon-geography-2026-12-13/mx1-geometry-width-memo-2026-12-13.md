# Mount Vernon MX-1 — geometry-measured lot width (Dec 13, 2026)

Prepared after Claude's relay (via Nikko, Dec 13, 2026) reporting MX-1's 65 parcels
unpriced because frontage is MISSING (2025 NYS roll prints front = 0 for every
Mount Vernon parcel; county parcel layer has no frontage/depth field).

## Method
- Source geometry: `mv_parcel_zoning.geojson` from Muse's Mount Vernon geography
  layer (commit 10ad73c), coordinates in NY State Plane feet.
- Lot area: polygon area. Width proxy: short side of the minimum-area rotated
  rectangle around the parcel polygon.
- Tier rule (§267-19.A, verified Dec 12, 2026 against eCode360 MO0742 capture):
  Tier 1 width ≥90 ft — 6 stories max, 90% coverage, 30,000 SF plate cap;
  Tier 2 ≥65 ft — 5 stories, 90%, 20,000 SF; Tier 3 ≥45 ft — 3 stories, 100%,
  15,000 SF. No FAR. Mixed-use only: ground floor is a qualifying nonresidential
  use, so residential GSF = plate × (stories − 1); units = floor(res GSF / 795).
  §267-19.A(10)(g) ≥50% market-rate condition rides on every brief.

## Result (65 parcels)
- Tier 1 (≥90 ft): 16 parcels
- Tier 2 (65–89 ft): 8 parcels
- Tier 3 (45–64 ft): 19 parcels
- Below 45 ft: 22 parcels — no tier on a solo lot; assembly candidates only
  (most are ~25 ft × ~98 ft East Third St house lots, ~2,400 SF)
- Envelope units across the 43 tiered parcels: 2,158 (before owner filter,
  assessment proxy, and screen; not a priced count)
- Largest: 222 E Third St (40,492 SF, Tier 1, plate-capped) 188 units;
  232 E Third St 188; 315 E Third St 158.

## Caveats — label, don't upgrade
- Width is GEOMETRY-MEASURED (min-rectangle short side), not a surveyed frontage
  and not street frontage. For rectangular lots it equals lot width; for
  irregular/corner lots it can understate the street-facing width.
- 13 parcels sit within 5 ft of a tier threshold (45/65/90) — tier call is
  sensitive there; flag them on the brief.
- 5 parcels have rect_fill < 0.70 (irregular shape vs. its min rectangle) —
  width proxy weakest there; flag them.
- Basis label to print: "WIDTH GEOMETRY-MEASURED (parcel polygon, Dec 13, 2026)
  — not surveyed frontage." Provisional until Nikko adopts the convention.

## File
mx1-geometry-widths-2026-12-13.csv — one row per MX-1 parcel: printkey, address,
lot_sf, width_ft, depth_ft, rect_fill, tier, stories, plate_sf, res_gsf,
units_795, near_threshold.

## If adopted — paste-ready note for Claude
Claude — MX-1 width convention adopted: lot width measured from the parcel
polygon in the geography layer (short side of the minimum-area rotated
rectangle), labeled "WIDTH GEOMETRY-MEASURED — not surveyed frontage" on every
brief, never upgraded. Tiers per §267-19.A (≥90 / ≥65 / ≥45 ft; below 45 ft =
assembly-only, no solo tier). Residential GSF = min(coverage × lot, plate cap)
× (stories − 1) for the qualifying ground floor; units at 795 SF. Flag parcels
within 5 ft of a tier threshold and irregular parcels (rect_fill < 0.70).
§267-19.A(10)(g) ≥50% market-rate prints on every MX-1 brief. Price the 43
tiered parcels on the same assessed-value proxy and screen as the rest of
Mount Vernon, hold for Muse's verification, report acceptance. MVW stays
unpriced pending its massing convention.
