# CAPTURE 08 — Per-parcel source: Westchester County MunicipalTaxParcels
# Queried 2026-12-11.

## Service
- Westchester County GIS (giswww.westchestergov.com), **MunicipalTaxParcels
  (MapServer)**: https://giswww.westchestergov.com/arcgis/rest/services/
  MunicipalTaxParcels/MapServer — "contains data for all 43 municipalities
  in Westchester County… parcel data provided by each municipality… for
  general information and planning purposes only." Data last updated
  **April 2025**.
- **Layer 380 = "Mount Kisco Parcels"** (Layer 379 = Mount Kisco
  Annotation). Query-enabled twin: MunicipalTaxParcels_Query (MapServer),
  same Layer 380.
- **Parcel count, Layer 380, where=1=1, returnCountOnly (2026-12-11):
  2,803 parcels.**
- SBL format evidenced in village documents: print keys in the 69.xx and
  80.xx series (e.g., overlay bonus parcels 69.80-6-5 and 69.73-2-20,
  §110-27.4E.5(c); swap parcels 80.64-2-15 and 80.64-2-6; 304 Lexington Ave
  = 80.39-1-1; 43 East Way print key 80.71-2-11, SBL 080071000200110000000;
  SWIS 555601 per county/APN records).

## Village's own GIS — routes checked
- Full read of the Westchester County AGOL org service directory
  (services.arcgis.com/XKEHpOulfycN9cGC): NO service named for Mount Kisco
  (find "Kisco" = 0 matches). The org's "Zoning" service is the Village of
  Buchanan's, not Mount Kisco's.
- No village-hosted parcel/zoning viewer was found on mountkiscony.gov or
  the Revize CMS; the adopted map itself was prepared by Kellard Sessions
  Consulting from Village/Westchester County GIS data (sheet credit), i.e.
  the village's GIS of record runs through the county. No public Kellard
  Sessions-hosted Mount Kisco viewer surfaced in search.
- Conclusion: parcels = county Layer 380 (above). Districts = capture 07
  county polygons corrected against the adopted map (see memo §5).
