# Scarsdale Business A: parcel geometry record, Dec 24, 2026

Purpose: put on file the parcel geometry behind the Dec 24, 2026 Scarsdale Business A envelope recompute (the five held briefs repriced on yard-bounded envelopes from NYS parcel polygons). Claude's filing note said the bounding rectangles came from Muse's read and Scarsdale parcel geometry was not on file in the repo. This record is that geometry, pulled fresh from the same source and checked against the Dec 24, 2026 memo (hidden_files/unread-provisions-reads-2026-12-24.md, Item 2).

## Source and method

- Source service: NYS Tax Parcels Public FeatureServer, layer 1 (NYS_Tax_Parcels_Public), https://services6.arcgis.com/EbVsqZ18sv1kVJ3k/ArcGIS/rest/services/NYS_Tax_Parcels_Public/FeatureServer/1, the same public layer the Dec 24 memo used.
- Query date: Dec 24, 2026. Parcels selected by PRINT_KEY; all five carry SWIS 555001, MUNI_NAME Scarsdale, ROLL_YR 2025, SPATIAL_YR 2025.
- Geometry requested from the service already projected to EPSG:2263 (NAD83, New York Long Island zone, US survey feet). Areas computed from the returned polygons; ring orientation read on the Esri convention (clockwise ring is the outer ring, counterclockwise rings are holes).
- Two rectangles are recorded per lot: the axis-aligned bounding box in EPSG:2263 coordinates, and the minimum-area rotated rectangle. The Dec 24 memo's method used the minimum-area rotated rectangle (the memo calls it the minimum bounding rectangle); the memo printed its sides in whole feet. Today's computed sides agree with the memo's whole-foot figures within 0.6 ft on every side of every lot.
- The memo's lot-area figure for each lot is the service's CALC_ACRES field converted at 43,560 SF per acre. The service's rounded ACRES field and its SQ_FT, FRONT and DEPTH fields do not carry the figures used (SQ_FT, FRONT and DEPTH are 0 on all five parcels, as the memo noted).

## Lot 1: 2-20 Palmer Ave

- Parcel identifier: PRINT_KEY 18.02.59A; SBL 018002059A0000000000; PARCEL_ADDR "2-20 PALMER AVE".
- Service area fields: ACRES 1.34; CALC_ACRES 1.193853, which is 52,004 SF.
- Polygon area computed in EPSG:2263: 52,003.8 SF (single outer ring, 75 vertices).
- Lot-area figure used in the Dec 24 memo: 52,004 SF. Reproduces (0.2 SF rounding).
- Axis-aligned bounding box: 351.2 ft x 292.5 ft, area 102,746 SF.
- Minimum-area rotated rectangle: 353.9 ft x 153.4 ft, area 54,281 SF. Memo printed 354 ft x 153 ft (54,162 SF). Reproduces at the memo's whole-foot precision.
- Envelope check on the memo inputs (ratio 52,004 / 54,162 = 0.9602): ground plate 35,009 SF and residential plates 105,460 SF in total reproduce exactly; envelope recomputes to 140,468 SF against the memo's printed 140,469 SF, a 1 SF rounding difference in the printed figure only. Filed envelope: 140,469 BSF.

## Lot 2: 2-4 Weaver St (one named difference, see below)

- Parcel identifier: PRINT_KEY 18.02.88A; SBL 018002088A0000000000; PARCEL_ADDR "2-4 WEAVER ST".
- Service area fields: ACRES 0.90; CALC_ACRES 0.869860, which is 37,891 SF.
- Polygon as returned: one outer ring of 39,169.4 SF plus 13 inner rings of exactly 100.0 SF each (1,300 SF in total, each a regular 10 ft x 10 ft square; the service states no origin for them). Net polygon area in EPSG:2263: 37,869.3 SF.
- Lot-area figure used in the Dec 24 memo: 37,891 SF. That figure is the service's CALC_ACRES value, not the net area of the polygon the service returns. Named difference: 21.8 SF, 0.06 percent. Both figures are printed here; neither is substituted for the other.
- Axis-aligned bounding box: 205.3 ft x 340.5 ft, area 69,917 SF.
- Minimum-area rotated rectangle: 348.8 ft x 136.5 ft, area 47,620 SF. Memo printed 349 ft x 137 ft (47,813 SF). Reproduces at the memo's whole-foot precision.
- Envelope check: the memo's envelope of 97,628 SF reproduces (recompute 97,627 SF, 1 SF rounding) only on the CALC_ACRES lot area of 37,891 SF, giving ground plate 24,062 SF and residential plates 73,565 SF. On the net polygon area of 37,869 SF the same method gives ground plate 24,048 SF, residential plates 73,524 SF and an envelope of 97,572 SF, which is 56 SF (0.06 percent) below the filed figure. Filed envelope: 97,628 BSF, resting on the CALC_ACRES area.

## Lot 3: 15 Palmer Ave

- Parcel identifier: PRINT_KEY 18.03.52; SBL 01800300520000000000; PARCEL_ADDR "15 PALMER AVE".
- Service area fields: ACRES 0.82; CALC_ACRES 0.817681, which is 35,618 SF.
- Polygon area computed in EPSG:2263: 35,617.9 SF (single outer ring, 86 vertices).
- Lot-area figure used in the Dec 24 memo: 35,618 SF. Reproduces (0.1 SF rounding).
- Axis-aligned bounding box: 248.8 ft x 271.2 ft, area 67,463 SF.
- Minimum-area rotated rectangle: 236.1 ft x 235.6 ft, area 55,642 SF. Memo printed 236 ft x 236 ft (55,696 SF). Reproduces at the memo's whole-foot precision.
- Envelope check on the memo inputs (ratio 35,618 / 55,696 = 0.6395): ground plate 28,072 SF, residential plates 77,462 SF, envelope 105,534 SF. All reproduce exactly. Filed envelope: 105,534 BSF.

## Lot 4: 1 Palmer Ave

- Parcel identifier: PRINT_KEY 18.03.52A; SBL 018003052A0000000000; PARCEL_ADDR "1 PALMER AVE".
- Service area fields: ACRES 0.32; CALC_ACRES 0.321733, which is 14,015 SF.
- Polygon area computed in EPSG:2263: 14,014.6 SF (single outer ring, 29 vertices).
- Lot-area figure used in the Dec 24 memo: 14,015 SF. Reproduces (0.4 SF rounding).
- Axis-aligned bounding box: 151.7 ft x 156.6 ft, area 23,756 SF.
- Minimum-area rotated rectangle: 125.5 ft x 120.7 ft, area 15,146 SF. Memo printed 126 ft x 121 ft (15,246 SF). Reproduces at the memo's whole-foot precision.
- Envelope check on the memo inputs (ratio 14,015 / 15,246 = 0.9192): envelope recomputes to 29,667 SF against the memo's printed 29,668 SF, and the ground plate to 8,223 SF against the memo's 8,224 SF, both 1 SF rounding differences in the printed figures only. Filed envelope: 29,668 BSF.

## Lot 5: 1 Weaver St

- Parcel identifier: PRINT_KEY 18.05.60; SBL 01800500600000000000; PARCEL_ADDR "1 WEAVER ST".
- Service area fields: ACRES 0.44 (the rounded field understates this lot); CALC_ACRES 0.479780, which is 20,899 SF.
- Polygon area computed in EPSG:2263: 20,899.0 SF (single outer ring, 46 vertices).
- Lot-area figure used in the Dec 24 memo: 20,899 SF. Reproduces exactly.
- Axis-aligned bounding box: 202.1 ft x 219.1 ft, area 44,283 SF.
- Minimum-area rotated rectangle: 243.1 ft x 125.3 ft, area 30,463 SF. Memo printed 243 ft x 125 ft (30,375 SF). Reproduces at the memo's whole-foot precision.
- Envelope check on the memo inputs (ratio 20,899 / 30,375 = 0.6880): ground plate 12,539 SF, residential plates 37,371 SF, envelope 49,910 SF. All reproduce exactly. Filed envelope: 49,910 BSF.

## Summary

- Four of the five lots (2-20 Palmer Ave, 15 Palmer Ave, 1 Palmer Ave, 1 Weaver St) reproduce the memo's inputs in full: polygon area matches the memo's lot area to under 1 SF, the minimum-area rotated rectangle matches the memo's whole-foot dimensions, and the filed envelopes recompute exactly or within 1 SF of printed rounding.
- One named difference: 2-4 Weaver St. The memo's lot area (37,891 SF) is the service's CALC_ACRES figure; the net area of the polygon the service returns is 37,869 SF, because that polygon carries 13 inner rings of exactly 100 SF each inside a 39,169 SF outer ring. The difference is 21.8 SF of lot area and 56 SF of envelope (97,628 SF filed against 97,572 SF on the net polygon area), 0.06 percent either way. The filed figure is not changed by this record; the basis difference is now on file beside it.
- The axis-aligned bounding boxes are recorded for completeness. They are not the memo's basis: the parcels sit rotated against the State Plane axes, so the axis-aligned boxes are materially larger than the minimum-area rectangles the envelope method uses.
