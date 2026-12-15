"""Yonkers pack: citywide parcel snapshot and address index.
Source: Westchester County GIS Layer 483 "Yonkers Parcels" (all parcels, MUN = 'YON').
Each parcel gets its district from the City zoning layer (bounty/snapshot/yonkers/zoning.geojson, point-in-polygon on a
representative point) and then the pack's block/lot overrides (bounty/rules/yonkers_draft.json layer_reconciliation.overrides).
Writes bounty/snapshot/yonkers/parcels.csv, address_index.json, parcels_city_meta.json.
Reference data for the Yonkers pack only; nothing in the Bronx engine reads it."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, json, os, re, sys, time, urllib.parse, urllib.request
from collections import Counter
from datetime import datetime, timezone
from shapely.geometry import shape
from shapely.strtree import STRtree
L483 = "https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer/483"
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "yonkers"); ROOT = os.path.dirname(os.path.dirname(HERE))
UA = {"User-Agent": "Mozilla/5.0 (BountyEngine public records snapshot)"}
FIELDS = "PRINTKEY,SBL,PROPADDRESS,PROPZIP,PROPERTYCLASS,OWNERNAME,SHAPE.AREA"
def get(params):
    last = None
    for i in range(5):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(L483 + "/query?" + urllib.parse.urlencode(params), headers=UA), timeout=180).read())
            if "error" in r: raise RuntimeError(r["error"])
            return r
        except Exception as e:
            last = e; time.sleep(5 * (i + 1))
    raise last
def norm(a):
    a = (a or "").upper().strip()
    a = re.sub(r"\s+", " ", re.sub(r"[.,#]", " ", a))
    for k, v in {" STREET": " ST", " AVENUE": " AVE", " ROAD": " RD", " PLACE": " PL", " BOULEVARD": " BLVD", " DRIVE": " DR", " TERRACE": " TER", " LANE": " LN", " PARKWAY": " PKWY", " COURT": " CT"}.items():
        a = re.sub(k + r"\b", v, a)
    return a.strip()
def main():
    ids = get({"where": "MUN = 'YON'", "returnIdsOnly": "true", "f": "json"})["objectIds"]; ids.sort()
    feats = []
    for i in range(0, len(ids), 500):
        r = get({"objectIds": ",".join(map(str, ids[i:i + 500])), "outFields": FIELDS, "returnGeometry": "true", "outSR": 4326, "geometryPrecision": 6, "f": "geojson"})
        feats += r.get("features", [])
    Z = [(shape(f["geometry"]), f["properties"]["Zone_Type"]) for f in json.load(open(os.path.join(OUT, "zoning.geojson")))["features"] if f.get("geometry")]
    tree = STRtree([g for g, _ in Z])
    pack = json.load(open(os.path.join(ROOT, "bounty/rules/yonkers_draft.json")))
    ov = pack["layer_reconciliation"]["overrides"]
    rows, idx, cnt = [], {}, Counter()
    for f in feats:
        p = f["properties"]; pk = p.get("PRINTKEY") or ""
        try:
            pt = shape(f["geometry"]).representative_point()
        except Exception:
            pt = None
        z = ""
        if pt is not None:
            for j in tree.query(pt):
                if Z[j][0].contains(pt): z = Z[j][1]; break
        parts = pk.split("-"); blk = parts[1] if len(parts) > 2 else ""; lot = parts[2] if len(parts) > 2 else ""
        src = "City layer" if z else "no City polygon"
        for o in ov:
            if str(o["block"]) == blk and (o["lot"] == "*" or str(o["lot"]) == lot):
                z, src = o["district"], "pack override (" + o.get("basis", "Ord. No. 1-2026") + ")"
        cnt[z or "NONE"] += 1
        a = norm(p.get("PROPADDRESS"))
        rows.append({"printkey": pk, "sbl": p.get("SBL"), "address": p.get("PROPADDRESS"), "zip": p.get("PROPZIP"), "class": p.get("PROPERTYCLASS"), "owner": p.get("OWNERNAME"),
                     "lot_sf": round(p.get("SHAPE.AREA") or 0), "lon": round(pt.x, 6) if pt else "", "lat": round(pt.y, 6) if pt else "", "district": z, "district_source": src})
        if a: idx.setdefault(a, []).append(pk)
    with atomic_open(os.path.join(OUT, "parcels.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    atomic_write(os.path.join(OUT, "address_index.json"), json.dumps(idx))
    meta = {"source": L483 + " (Yonkers Parcels, MUN = 'YON')", "publisher": "Westchester County GIS", "fetched_utc": datetime.now(timezone.utc).isoformat(),
            "object_ids": len(ids), "parcels": len(rows), "addresses_indexed": len(idx), "district_counts": dict(cnt.most_common()),
            "note": "District = City Yonkers_Zoning_Map at a representative point, then the pack's block/lot overrides. 'NONE' = no City polygon at the point (rights-of-way, slivers, edges): such parcels never reach a brief without a person check."}
    atomic_write(os.path.join(OUT, "parcels_city_meta.json"), json.dumps(meta, indent=1))
    print(f"yonkers citywide: {len(rows)} of {len(ids)} parcels, {len(idx)} addresses, NONE {cnt.get('NONE', 0)}")
if __name__ == "__main__":
    try: main()
    except Exception as e:
        os.makedirs(OUT, exist_ok=True)
        atomic_write(os.path.join(OUT, "parcels_city_meta.json"), json.dumps({"source": L483, "failed_utc": datetime.now(timezone.utc).isoformat(), "error": str(e)[:300]}, indent=1))
        print("yonkers citywide: FAILED", e); sys.exit(0)
