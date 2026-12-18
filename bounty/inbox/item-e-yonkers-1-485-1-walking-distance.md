# Item E — Yonkers 1.-485-1: walking distance to Yonkers Metro-North Station

Measured Dec 18, 2026. Question: Yonkers Ch. 43 Table 43-8 Note 4 tiers this lot's
permitted height by WALKING distance to the Yonkers Metro-North Railroad Station,
measured over public street sidewalks, combined with lot size. The lot is 4.82 acres,
which satisfies the size prongs; the deciding measurement is the pedestrian route
distance from the station to the lot's NEAREST EDGE.

Bands (Note 4): walk ≤1/8 mi (660 ft) → 435 ft tier; >1/8 and ≤1/3 mi (1,760 ft) →
300 ft tier; >1/3 and ≤1/2 mi (2,640 ft) → 400 ft tier; >1/2 mi → no tier (66 ft base).

## Parcel identification

- Print key **1.-485-1** (Section 1, Block 485, Lot 1), City of Yonkers.
- Street address: **20 Palisade Ave** — the Chicken Island site.
- Owner of record in the parcel layer: AMS Yonkers LLC, Chicken Island. Property class 330.
- Area: CALC_ACRES 4.819 (the 4.82 acres in the build record).
- Source: NYS Tax Parcels Public layer (Westchester County parcel geometry, 2025 roll),
  services6.arcgis.com …/NYS_Tax_Parcels_Public/FeatureServer/1, queried by PRINT_KEY.
  SWIS 551800, SBL 00100004850010000000.
- Station point (MTA Rail Stations, as supplied): 40.936833, -73.901741.
- **Nearest-edge point measured to:** 40.934160, -73.896781 — the polygon's westernmost
  point, on the lot's Palisade Ave side (northwest corner area of the parcel).
- Straight-line station → nearest edge: **1,675 ft** (computed on the county polygon;
  the build record's 1,681 ft is the same measurement within rounding). This already
  rules out the 435 ft tier (≤660 ft), as previously held.

## Pedestrian route measurements

Method, labeled exactly: **street-network pedestrian routing (OpenStreetMap network)
used as the sidewalk proxy** — the routers run on the mapped street/path network, which
is the available stand-in for "over public street sidewalks." Two public routers run;
a third (Valhalla pedestrian, valhalla1.openstreetmap.de) was attempted twice and timed
out both times — not reachable, no figure from it.

| Router | Route distance | Path (streets in order) |
|---|---|---|
| FOSSGIS routing.openstreetmap.de, routed-foot (OSRM foot profile) | **816.9 m = 2,680 ft** | Wells Ave → Bashford St → Dock St → Warburton Ave → Main St → Palisade Ave → James St → Engine Place |
| router.project-osrm.org, foot profile | **906.0 m = 2,972 ft** | Wells Ave → River St → Buena Vista Ave → Hudson St → South Broadway → Palisade Ave |

The routers take genuinely different paths: the FOSSGIS foot network carries the
Dock St / Main St links through downtown and routes the shorter northern path; the
OSRM demo foot network lacks some of those links and detours south via Buena Vista Ave,
Hudson St and South Broadway. Both endpoints snapped within ~3 m of the requested
points (station point and nearest-edge point), so the difference is network content,
not snapping.

## Band conclusion

- **300 ft tier (≤1,760 ft): ruled out by both routers, by a wide margin** —
  920 ft over the line on the shorter route, 1,212 ft over on the longer.
- **400 ft tier vs no tier turns on the 2,640 ft (1/2 mile) line, and the measurement
  is BAND-INDETERMINATE at that line.** Both routers land over it — 2,680 ft (FOSSGIS)
  and 2,972 ft (OSRM) — but the shorter figure, on the more complete foot network,
  exceeds 2,640 ft by only **40 ft**, well inside the spread between the two routers
  (292 ft) and inside any reasonable tolerance for a network-as-sidewalk-proxy
  measurement. On the numbers as measured, the nominal reading is over 1/2 mile
  (no tier, 66 ft base); the honest statement is that the route distance is
  **2,680–2,972 ft depending on the network, straddling the immediate vicinity of
  the 2,640 ft line**, so the 400 ft tier cannot be ruled in or out from routing
  alone. A field-measured sidewalk walk (or a city sidewalk-network GIS measure)
  is the resolving source if this lot's tier must be fixed.
- What is firm: the 435 ft and 300 ft tiers are out; the lot is priced correctly at
  the 66 ft base unless and until a sidewalk measurement at or under 2,640 ft is
  produced, in which case the 400 ft tier applies (lot ≥4 acres prong met at 4.82).

Routers/endpoints used: routing.openstreetmap.de/routed-foot (FOSSGIS),
router.project-osrm.org/route/v1/foot (OSRM demo). Valhalla pedestrian
(valhalla1.openstreetmap.de/route) attempted, timed out twice, no figure.
