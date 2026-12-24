# Corner-strip fix: lots held out by name

Dec 24, 2026. Every lot whose figures move under the corner-strip fix was checked against its DOF tax-map polygon by three automated checks (bounty/tools/corner_strip_verify.py); 128 failed. Each of the 128 was then read by eye on a drawing of its polygon, the picked cross-street edge and the DCM street centerlines. 60 were released on the eye read (the picked edge runs along the cross street with the lot behind it); 5 (the expressway lots) were then released on Muse's live DCM read, and 61 more on Muse's live segment re-measure of Dec 24, 2026 (bounty/inbox/corner-strip-held63-remeasure-2026-12-24.md; 59 with a measured wide-street share, 2 at share 0 with the narrow basis governing). The 2 below stay held, each with its measurement reason. Their figures keep the legacy rule.

Held: 2 lots.

| BBL | Address | Cause |
|---|---|---|
| 2025390179 | MAJ WM DEEGAN BLVD | still unmeasurable on the live re-measure: the Major Deegan Expressway adjoins the lot (its live centerline passes through the polygon and its mapped width reads "Irregular, >98"), but no boundary chain lies on the expressway street line: the lot's one long curved edge diverges from the centerline at 35 to 58 degrees, the remaining edges run near-perpendicular to it as side lines, and edge offsets from the centerline range from 9 to 138 ft, so neither a boundary chain nor a centerline offset fixes the street line. |
| 2057917501 | 3536 CAMBRIDGE AVENUE | still unmeasurable on the live re-measure: the live DOF Digital Tax Map dataset (Socrata i38t-6if2) carries no polygon for this BBL; block 5791 in that dataset carries only lots 388 through 416, so no tax-map boundary exists from which to derive a street line (7501-series condo billing BBL). |
