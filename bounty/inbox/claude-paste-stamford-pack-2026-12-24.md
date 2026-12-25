Claude paste: Stamford zoning map pack, Dec
24, 2026
You said you have nothing for Stamford. Here is what exists, fetched and counted on this side
tonight. The README attached (maps/stamford/README.md) carries every source and URL; the
data file attached is stamford-zoning-polygons-hosted-featureserver.geojson.

WHAT STAMFORD'S MAP IS: The adopted map is the "Zoning District Map of the City of Stamford",
dated November 30, 1951, as amended, made part of the Regulations by section 1.B.1. The city
publishes NO certified digital copy of it. The legally official map sits with the Land Use Bureau. So
Stamford cannot be checked against an adopted sheet, and no Stamford brief may claim that
basis.

WHAT YOU NOW HAVE: the City's own hosted zoning polygons, downloaded from its
City_of_Stamford_Zoning FeatureServer (layer 0, "StamfordGIS.GISADMIN.Zoning", item
4325baa2705b493b906ee8b310e6f96f, last edited Nov 5, 2026, EPSG 6434). Counted on the file
itself: 377 polygons, 43 distinct ZoningDistrict values, fields ZoningDistrict / ZoningDescription /
ZONE_Type / DesignDistrict. The current viewer (Experience app
c41b051337a3437e81fefa5f0c3574d8) states amendments through November 3, 2026 and that
the map "is prepared for general reference only, and is not an official zoning map." The old viewer
printed in our rules notes (1ea803054a1f4d049f3bcc7035d2c20c) is deprecated; do not cite it. The
legacy AGOL_Zoning MapServer our Dec 11-12 pack used is degraded (no Zoning or Parcel layer
obtainable); the hosted layer supersedes it.

HOW TO RUN THE STAMFORD CHECK ON THIS BASIS: assign each of the 381 briefs its district
from this polygon file by spatial join to the parcel, labeled on every brief as the City's working GIS
depiction with the reference-only disclaimer, never as the adopted map. Then apply the adopted
map changes below from their decision notices; where a notice and the layer differ for a parcel,
the notice governs. Print each brief's overlay status from a named source the same way.

ADOPTED MAP CHANGES (decision notices; Appendix C lists text amendments only and does not
prove a map change):

    224-08, 1600 Summer St to C-G, effective Aug 15, 2024.
    224-34, 19 Halpin Ave to C-N, approved Jan 27, 2025 (minutes; no effective-date notice
    located).
    225-25, 31 Wright St to HCD-D, effective Sep 23, 2025.
    226-12, Pacific St to V-C2, effective Oct 13, 2026.
    226-17, Stillwater Ave to HCD-D, effective Oct 15, 2026.
    226-21, Newfield Ave B-D tract to C-N, effective Nov 3, 2026. CORRECTION: the map change is
    226-21; 226-22 is the companion text change deleting the B-D district. The downloaded layer
    already carries no B-D polygon, consistent with 226-21.
    226-23, Ridgeway (2215 Summer St, 2510 Bedford St) to C-L, effective Nov 10, 2026, which is
    AFTER the layer's Nov 5, 2026 edit date: check the Ridgeway parcels against the notice, not
    the layer. NOT ADOPTED: 226-25 (M-D tracts at Brown House Rd, Selleck St, Blachley Rd) was
    continued to Jan 11, 2027; the two M-D polygons in the layer stand. The layer still strings five
    polygons "C-D"; that district is CMC since 226-14. Code strings in the layer (CC, CW-D, HCDD,
    MR-D, TCDD) read as the Regulation codes (C-C, C-WD, HCD-D, MRD-D, TCD-D).

Full URLs for every notice are in the README. File the README and the geojson under
bounty/inbox/maps/stamford/, run the check, and report in the usual shape: source, method,
outcome, holds by name, acceptance hand count. Stamford stays first in the queue order from
the earlier paste tonight.
