"""Yonkers pack source: the City of Yonkers' own zoning map layer (ArcGIS Online org 'City of Yonkers', urlKey COY).
Writes bounty/snapshot/yonkers/zoning.geojson and zoning_meta.json (source, layer last-edit date, feature count, district codes).
Reference data for the UNBUILT Yonkers pack only; nothing in the Bronx engine reads it."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone
SVC = "https://services1.arcgis.com/gBhxGcfCoIWU5257/arcgis/rest/services/Yonkers_Zoning_Map/FeatureServer/0"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yonkers")
UA = {"User-Agent": "BountyEngine/1.0 (public records snapshot)"}
def get(url, params):
    for i in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=UA), timeout=90).read())
        except Exception as e:
            last = e; time.sleep(5 * (i + 1))
    raise last
def main():
    os.makedirs(OUT, exist_ok=True)
    info = get(SVC, {"f": "json"})
    feats, off = [], 0
    while True:
        r = get(SVC + "/query", {"where": "1=1", "outFields": "Zone_Type", "returnGeometry": "true", "outSR": 4326, "f": "geojson", "resultOffset": off, "resultRecordCount": 1000})
        f = r.get("features", []); feats += f; off += len(f)
        if len(f) < 1000: break
    codes = sorted({(x.get("properties") or {}).get("Zone_Type") for x in feats if (x.get("properties") or {}).get("Zone_Type")})
    led = (info.get("editingInfo") or {}).get("lastEditDate")
    meta = {"source": SVC, "publisher": "City of Yonkers (ArcGIS Online org COY, portal gBhxGcfCoIWU5257; contact spiro.korizis@yonkersny.gov)",
            "layer_last_edit_utc": datetime.fromtimestamp(led / 1000, timezone.utc).isoformat() if led else None,
            "fetched_utc": datetime.now(timezone.utc).isoformat(), "features": len(feats), "district_codes": codes,
            "note": "Per-parcel district source for the Yonkers pack. Reconcile against Ch. 43 amendments adopted after the layer's last edit before the pack passes."}
    atomic_write(os.path.join(OUT, "zoning.geojson"), json.dumps({"type": "FeatureCollection", "features": feats}))
    atomic_write(os.path.join(OUT, "zoning_meta.json"), json.dumps(meta, indent=1))
    print(f"yonkers zoning: {len(feats)} features, {len(codes)} codes, layer edited {meta['layer_last_edit_utc']}")
if __name__ == "__main__":
    try: main()
    except Exception as e:
        os.makedirs(OUT, exist_ok=True)
        atomic_write(os.path.join(OUT, "zoning_meta.json"), json.dumps({"source": SVC, "failed_utc": datetime.now(timezone.utc).isoformat(), "error": str(e)[:300]}, indent=1))
        print("yonkers zoning: FAILED", e); sys.exit(0)
