Stamford, CT — zoning map record (Muse, Dec
24, 2026)

What Stamford's adopted map legally is

Stamford Zoning Regulations §1.B.1 (May 31, 2026 edition): district boundaries are "established as
shown on a map entitled 'Zoning District Map of the City of Stamford', dated November 30, 1951,
as amended, which is hereby made part of these Regulations." The Zoning Board is the adopting
and amending body (§2.A). The legally official map is maintained by the Land Use Bureau / Zoning
Board Office, 7th Floor, Government Center, 888 Washington Blvd, Stamford.

Current combined Regulations (amendments through Dec 4, 2026):
https://www.stamfordct.gov/home/showpublisheddocument/45009/638918049538100000
Section 1 text (May 31, 2026 ed.):
https://www.stamfordct.gov/home/showpublisheddocument/45011/639159501598170000
Appendix C (text amendment index only, does NOT list map changes):
https://www.stamfordct.gov/home/showpublisheddocument/45039/639159441772230000


What the city publishes digitally (no certified adopted map
exists online)

 1. A reference "Zoning Map (PDF)" linked from the City Maps page:
    https://www.stamfordct.gov/government/operations/land-use-bureau-planning-zoning-
    housing-epb/maps — the page makes no official-status claim; a secondary guide reports the
    PDF's currency as October 24, 2024 and states the legally official map is maintained by the
    Land Use Bureau. The PDF's direct URL could not be extracted (the city site blocks automated
    reads at its Akamai layer); the Maps page is the access route.
 2. The current ArcGIS viewer, "Stamford CT Zoning Map" (Experience app
    c41b051337a3437e81fefa5f0c3574d8):
    https://experience.arcgis.com/experience/c41b051337a3437e81fefa5f0c3574d8 — its splash
    reads: "Adopted by the Zoning Board on November 30, 1951 with subsequent amendments
    through November 3, 2026. This map is prepared for general reference only, and is not an
    official zoning map." The old Web AppBuilder viewer (1ea803054a1f4d049f3bcc7035d2c20c)
    is deprecated and must not be cited as current.


The data file in this folder (downloaded and counted by Muse,
Dec 24, 2026)
stamford-zoning-polygons-hosted-featureserver.geojson — the City's own hosted zoning service,
"City of Stamford Zoning," FeatureServer layer 0 "StamfordGIS.GISADMIN.Zoning":
https://services3.arcgis.com/V28nrLFIbcYZbnPl/ArcGIS/rest/services/City_of_Stamford_Zoning/Fea
tureServer/0/query?where=1%3D1&outFields=*&f=geojson Item
4325baa2705b493b906ee8b310e6f96f; last edited Nov 5, 2026; spatial reference EPSG 6434.
Muse's count on the downloaded file: 377 polygons, 43 distinct ZoningDistrict values. Fields
include ZoningDistrict, ZoningDescription, ZONE_Type, DesignDistrict, DesignDistrictDescription.
Layer metadata saved alongside as stamford-zoning-layer0-metadata.json. Status: this is the
City's working GIS data, NOT the adopted map. It carries no certification or disclaimer text of its
own; the viewer above supplies the reference-only disclaimer.

Feature-level notes from the downloaded file:

    No B-D polygon exists in the layer, consistent with Application 226-21 (below) rezoning the
    only B-D tract to C-N effective Nov 3, 2026.
    Five polygons still carry the string "C-D"; the district was renamed CMC by Application 226-14
    (effective Nov 10, 2026). The layer string lags the rename.
    Two M-D polygons remain, correctly: Application 226-25 (M-D to M-L/R-5) is NOT adopted (see
    below).
    Code strings differ from the Regulations in places (CC = C-C, CW-D = C-WD, HCDD = HCD-D,
    MR-D = MRD-D, TCDD = TCD-D). Regulation codes control.

Parcels, if needed: City Parcel FeatureServer layer 35 (25,701 parcels, live count):
https://services3.arcgis.com/V28nrLFIbcYZbnPl/ArcGIS/rest/services/Parcel/FeatureServer/35/que
ry?where=1%3D1&outFields=*&f=geojson Statewide fallback (parcels and CAMA only, no zoning
field): CT ECO Parcels MapServer, Stamford is layer 174; statewide 2025 Parcel and CAMA dataset
https://data.ct.gov/d/rny9-6ak2.

The legacy AGOL_Zoning MapServer on stamfordgis.org is degraded at read time (root lists only
an "Address" group; every layer request errored). The hosted services above are the working path.
Our Dec 11-12 Stamford pack's per-parcel reads came from that older service; the hosted layer is
the current source and supersedes it for district assignment.


Adopted map changes, 2024-2026 (decision notices are the
proof; Appendix C does not list map changes)

    224-08: 1600 Summer St, portions C-L and R-MF to C-G; approved Jul 29, 2024; effective Aug
    15, 2024.
    https://www.stamfordct.gov/home/showpublisheddocument/36874/638714220185970000
    224-34: 19 Halpin Ave, portions R-7½ to C-N; approved Jan 27, 2025 per the official minutes;
    effective-date notice not located. Minutes:
    https://www.stamfordct.gov/home/showpublisheddocument/40267/638742571544470000
    225-25: 31 Wright St, R-5 to HCD-D; approved Sep 8, 2025; effective Sep 23, 2025.
    https://www.stamfordct.gov/home/showpublisheddocument/45423/638931967509970000
    226-12: Pacific St, R-MF and C-B to V-C2; approved Sep 28, 2026; effective Oct 13, 2026.
    https://www.stamfordct.gov/home/showpublisheddocument/55627
    226-17: 171 Stillwater Ave / 17 & 0 Stillwater Place, V-C to HCD-D; approved Sep 28, 2026;
    effective Oct 15, 2026. https://www.stamfordct.gov/home/showpublisheddocument/55631
    226-21: 0, 543, 555, 559, 565 Newfield Ave, B-D to C-N (the city's only B-D tract); approved Oct
    19, 2026; effective Nov 3, 2026.
    https://www.stamfordct.gov/home/showpublisheddocument/56279 — CORRECTION to our
    earlier record: the map change is 226-21; 226-22 is the companion TEXT change deleting the
    B-D district
    (https://www.stamfordct.gov/home/showpublisheddocument/56281/639283376989670000).
    The Oct 19 minutes mislabel the motion as 226-22; the decision notices govern.
    226-23: Ridgeway Shopping Center, 2215 Summer St and 2510 Bedford St, CSC-D and C-N to
    C-L; approved Oct 26, 2026; effective Nov 10, 2026.
    https://www.stamfordct.gov/home/showpublisheddocument/56489/639289454885100000

NOT adopted: Application 226-25 (80 Brown House Rd, 328 Selleck St, 1 & 202 Blachley Rd, M-D to
M-L and R-5) was continued repeatedly and on Dec 21, 2026 continued to Jan 11, 2027. No
decision notice exists; the M-D tracts are not rezoned. Companion text change 226-26 (would
delete M-D) is likewise pending. Negative controls: 224-18 denied Jan 5, 2026; 226-09/226-10 and
226-29 withdrawn.


Gaps (named, with routes tried)

    No certified or signed digital copy of the adopted map is published anywhere found; the
    official map is an office-maintained instrument (Land Use Bureau, 203-977-4160; Zoning
    Enforcement 203-977-4711; GIS Division 203-977-5349).
    The reference PDF's direct URL, title block and page count are unverified first-hand (city site
    blocks automated reads; the Maps page is the route).
    224-34's effective-date notice was not located; approval rests on the official minutes.
    Whether every polygon in the hosted layer reflects 226-23 (effective Nov 10, 2026, after the
    layer's Nov 5, 2026 edit date) is NOT established; the Ridgeway parcels must be checked
    against the 226-23 notice, not the layer alone.


What this means for the Stamford check

Stamford cannot be checked against an adopted sheet, because none is published. The strongest
digital basis available is: the hosted City zoning polygons (this file) for district assignment, labeled
as the City's working GIS depiction, with the viewer's reference-only disclaimer printed; PLUS the
decision notices above applied on top for every map change after the layer's currency; PLUS the
Regulations for the envelope. Any brief whose parcel is touched by 224-08, 224-34, 225-25, 226-
12, 226-17, 226-21 or 226-23 takes its district from the notice, not the layer, where they differ.
