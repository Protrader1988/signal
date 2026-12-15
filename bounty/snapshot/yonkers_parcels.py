"""Yonkers pack: parcel geometry for the districts the City zoning layer does not draw, from Westchester County GIS.
- County Layer 483 "Yonkers Parcels": the parcels named by code text or City record as district territory
  (A&I: Blocks 2071/2073/2179/2183 per Ch. 43 s.43-231; AASS: Block 3244 Lots 2-7; CA: Block 3515 Lot 80;
   Ord. No. 1-2026 D-MX lots: Block 621 Lots 1, 25; 622 Lot 11; 625 Lots 1, 100).
- County Layer 10 "Generalized Zoning": the CBD / DWD / GCD polygons (former CB / DW / GC districts), kept as
  reference footprints only. The layer says it is not an officially adopted map; the pack never assigns a district from it.
Writes bounty/snapshot/yonkers/override_parcels.geojson, former_districts.geojson, parcels_meta.json.
Reference data for the Yonkers pack only; nothing in the Bronx engine reads it."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone
BASE = "https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yonkers")
UA = {"User-Agent": "Mozilla/5.0 (BountyEngine public records snapshot)"}
BLOCKS = {"A&I": ["2071", "2073", "2179", "2183"]}
LOTS = {"AASS": [("3244", l) for l in ["2", "3", "4", "5", "6", "7"]], "CA": [("3515", "80")],
        "D-MX (Ord. No. 1-2026)": [("621", "1"), ("621", "25"), ("622", "11"), ("625", "1"), ("625", "100")]}
def get(url, params):
    last = None
    for i in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=UA), timeout=120).read())
        except Exception as e:
            last = e; time.sleep(5 * (i + 1))
    raise last
def q(layer, where):
    r = get(f"{BASE}/{layer}/query", {"where": where, "outFields": "*", "returnGeometry": "true", "outSR": 4326, "f": "geojson"})
    if "error" in r: raise RuntimeError(f"layer {layer}: {r['error']}")
    return r.get("features", [])
def main():
    os.makedirs(OUT, exist_ok=True)
    feats, counts = [], {}
    for d, blocks in BLOCKS.items():
        for b in blocks:
            f = q(483, f"PRINTKEY LIKE '%-{b}-%'")
            for x in f: x["properties"]["pack_district"] = d; x["properties"]["pack_basis"] = f"Block {b} (Ch. 43 s.43-231)"
            feats += f; counts[f"{d} Block {b}"] = len(f)
    for d, lots in LOTS.items():
        for b, l in lots:
            f = [x for x in q(483, f"PRINTKEY LIKE '%-{b}-{l}'") if str(x["properties"].get("PRINTKEY", "")).split("-")[-1] == l]
            for x in f: x["properties"]["pack_district"] = d; x["properties"]["pack_basis"] = f"Block {b} Lot {l}"
            feats += f; counts[f"{d} {b}-{l}"] = len(f)
    former = q(10, "MUN = 'YON' AND ZONING IN ('CBD','DWD','GCD')")
    atomic_write(os.path.join(OUT, "override_parcels.geojson"), json.dumps({"type": "FeatureCollection", "features": feats}))
    atomic_write(os.path.join(OUT, "former_districts.geojson"), json.dumps({"type": "FeatureCollection", "features": former}))
    meta = {"source": f"{BASE}/483 (Yonkers Parcels) and {BASE}/10 (Generalized Zoning)", "publisher": "Westchester County GIS",
            "fetched_utc": datetime.now(timezone.utc).isoformat(), "parcel_counts": counts, "parcels": len(feats),
            "former_district_polygons": [(x["properties"].get("ZONING"), x["properties"].get("YEARUPDATED")) for x in former],
            "empty": [k for k, v in counts.items() if v == 0],
            "note": "Layer 10 is a county compilation, 'not an officially adopted map'; former_districts.geojson is reference only."}
    atomic_write(os.path.join(OUT, "parcels_meta.json"), json.dumps(meta, indent=1))
    print(f"yonkers parcels: {len(feats)} override parcels, {len(former)} former-district polygons, empty: {meta['empty']}")
if __name__ == "__main__":
    try: main()
    except Exception as e:
        os.makedirs(OUT, exist_ok=True)
        atomic_write(os.path.join(OUT, "parcels_meta.json"), json.dumps({"source": BASE, "failed_utc": datetime.now(timezone.utc).isoformat(), "error": str(e)[:300]}, indent=1))
        print("yonkers parcels: FAILED", e); sys.exit(0)
