# BOUNTY Envelope Engine (Phase 1: NYC Level 0-1)

Answers, for any NYC lot or assemblage, what really fits inside the legal envelope.

- **Web view:** `site/envelope.html` (live at `/signal/site/envelope.html?bbl=2028640021`). Enter one BBL, several BBLs (assemblage) or an address. Tier table, fit verdict, understatement check, 3D massing (PNG export), floor schedule, parking line, citations.
- **Engine:** `site/envelope/engine.js` (pure, shared by browser and Node). Rule tables with ZR citations: `site/envelope/rules_nyc.js`. Data adapters: `site/envelope/data_nyc.js` (MapPLUTO 64uk-42ks, DCP ZoningDistricts, DCP Digital City Map street widths, DCP MIH).
- **Write-back:** `bounty/engine/envelope_batch.mjs` adds `fittable_sf, fit_ratio, fit_verdict, plate_units, envelope_note` to NYC rows of `bounty/inbox/zoning.csv`. Workflow `.github/workflows/envelope.yml` runs on zoning.csv changes and daily, gated on the acceptance tests, and checks the live file after commit.
- **Acceptance tests:** `node bounty/envelope/acceptance.test.mjs` (spec tests 1, 2, 3, 4, 6; test 5 is Level 2, Phase 2).

## Rules applied (ZR as amended by City of Yes, 12/5/2024)
- FAR §23-22, standard and affordable tiers kept separate; wide-street rows within 100 ft of a wide street (mapped width >= 75 ft). R6 = 2.20 / 3.90 (3.00 within 100 ft of a wide street). MapPLUTO `residfar` is never used.
- Height §23-432 (min/max base, max height, standard vs qualifying affordable), setback §23-433 (10 ft wide / 15 ft narrow).
- Coverage §23-362: 80% interior and through, 100% corner.
- Rear yard §23-342: 20 ft up to 75 ft and 30 ft above, 30 ft at every height on lots under 40 ft wide; shallow-lot reduction (pre-1961 lots under 95 ft deep); corner lots none (§23-344); through lots rear-yard equivalent (§23-343).
- Units: legal max = residential floor area / 680 (§23-52); planning count at 795 SF gross. Both shown, never mixed.
- Parking §25-211 / §25-222 / §25-232 by parking geography, as a constraint line.
- Split lots: each district's FAR on its own portion (DCP zoning polygons x lot polygon); M / C8 portions without an MX pairing contribute zero.

## Assumptions (stated in every report)
10 ft floor-to-floor; lot modelled as frontage x (area / frontage); assemblage frontages summed along one street; towers (§23-435), eligible-site alternatives (§23-434) and R1-R5 envelopes (§23-42) not modelled in Phase 1; special purpose districts are flagged, not modelled.
