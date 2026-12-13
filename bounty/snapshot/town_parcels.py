"""Expansion town packs: per-parcel district snapshot for one town.
Usage: python town_parcels.py <town_slug>   (config in bounty/rules/expansion/towns/<slug>_snapshot.json)
Pulls the town's Westchester County parcel layer and every City zoning layer named in the config, assigns each parcel
the code of each layer at a representative point, and writes bounty/snapshot/<slug>/parcels.csv, address_index.json,
layers/<name>.geojson and parcels_meta.json. Disagreements between layers are written per parcel, never resolved here.
Reference data for the town pack only; nothing in the Bronx engine reads it."""
import csv, json, os, re, sys, time, urllib.parse, urllib.request
from collections import Counter
from datetime import datetime, timezone
from shapely.geometry import shape
from shapely.strtree import STRtree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
UA = {"User-Agent": "Mozilla/5.0 (BountyEngine public records snapshot)"}
COUNTY = "https://giswww.westchestergov.com/arcgis/rest/services/MunicipalTaxParcels_Query/MapServer"
def get(url, params):
    last = None
    for i in range(5):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=UA), timeout=180).read())
            if isinstance(r, dict) and "error" in r: raise RuntimeError(r["error"])
            return r
        except Exception as e:
            last = e; time.sleep(5 * (i + 1))
    raise last
def pull(layer_url, where="1=1", fields="*"):
    ids = get(layer_url + "/query", {"where": where, "returnIdsOnly": "true", "f": "json"}).get("objectIds") or []
    ids.sort(); feats = []
    for i in range(0, len(ids), 500):
        q = {"objectIds": ",".join(map(str, ids[i:i + 500])), "outFields": fields, "returnGeometry": "true", "outSR": 4326, "geometryPrecision": 6}
        try:
            feats += get(layer_url + "/query", dict(q, f="geojson")).get("features", [])
        except Exception:   # some ArcGIS Server instances refuse f=geojson (HTTP 500): fall back to Esri JSON and convert
            ej = get(layer_url + "/query", dict(q, f="json"))
            for ft in ej.get("features", []):
                g = ft.get("geometry") or {}
                geo = {"type": "Polygon", "coordinates": g["rings"]} if g.get("rings") else ({"type": "Point", "coordinates": [g["x"], g["y"]]} if "x" in g else None)
                feats.append({"type": "Feature", "properties": ft.get("attributes", {}), "geometry": geo})
    info = get(layer_url, {"f": "json"}); led = (info.get("editingInfo") or {}).get("lastEditDate")
    return feats, (datetime.fromtimestamp(led / 1000, timezone.utc).date().isoformat() if led else None)
def norm(a):
    a = re.sub(r"\s+", " ", re.sub(r"[.,#]", " ", (a or "").upper())).strip()
    for k, v in {" STREET": " ST", " AVENUE": " AVE", " ROAD": " RD", " PLACE": " PL", " BOULEVARD": " BLVD", " DRIVE": " DR", " TERRACE": " TER", " LANE": " LN", " PARKWAY": " PKWY", " COURT": " CT"}.items():
        a = re.sub(k + r"\b", v, a)
    return a
def main(slug):
    cfg = json.load(open(os.path.join(ROOT, f"bounty/rules/expansion/towns/{slug}_snapshot.json")))
    out = os.path.join(HERE, slug); os.makedirs(os.path.join(out, "layers"), exist_ok=True)
    meta = {"town": cfg["town"], "fetched_utc": datetime.now(timezone.utc).isoformat(), "layers": {}}
    trees = {}
    for L in cfg["zoning_layers"]:
        url = L["url"]
        if L.get("discover"):  # find a service in an ArcGIS org by name
            svc = get(L["org_services"], {"f": "json"}).get("services", [])
            hit = [s for s in svc if re.search(L["discover"], s["name"], re.I)]
            meta["layers"][L["name"] + "_discovery"] = [s["name"] for s in hit]
            if not hit: meta["layers"][L["name"]] = "NOT FOUND in org"; continue
            url = hit[0]["url"] + "/0"
        f, led = pull(url)
        json.dump({"type": "FeatureCollection", "features": f}, open(os.path.join(out, "layers", L["name"] + ".geojson"), "w"))
        geoms = [(shape(x["geometry"]), x["properties"].get(L["code_field"])) for x in f if x.get("geometry")]
        trees[L["name"]] = (STRtree([g for g, _ in geoms]), geoms)
        meta["layers"][L["name"]] = {"url": url, "features": len(f), "last_edit": led, "codes": sorted({str(c) for _, c in geoms})}
    if isinstance(cfg["county_layer"], str):
        lyr = [l for l in get(COUNTY, {"f": "json"})["layers"] if l["name"].lower() == cfg["county_layer"].lower()]
        if not lyr: raise RuntimeError("county layer not found: " + cfg["county_layer"])
        cfg["county_layer"] = lyr[0]["id"]
    parcels, led = pull(f"{COUNTY}/{cfg['county_layer']}", fields="PRINTKEY,SBL,PROPADDRESS,PROPZIP,PROPERTYCLASS,OWNERNAME,SHAPE.AREA")
    meta["county_parcels"] = {"url": f"{COUNTY}/{cfg['county_layer']}", "parcels": len(parcels)}
    if cfg.get("save_parcel_geometry"):
        json.dump({"type": "FeatureCollection", "features": parcels}, open(os.path.join(out, "layers", "county_parcels.geojson"), "w"))
    rows, idx, agree = [], {}, Counter()
    names = [L["name"] for L in cfg["zoning_layers"] if L["name"] in trees]
    for x in parcels:
        p = x["properties"]
        try: pt = shape(x["geometry"]).representative_point()
        except Exception: pt = None
        r = {"printkey": p.get("PRINTKEY"), "sbl": p.get("SBL"), "address": p.get("PROPADDRESS"), "zip": p.get("PROPZIP"), "class": p.get("PROPERTYCLASS"),
             "owner": p.get("OWNERNAME"), "lot_sf": round(p.get("SHAPE.AREA") or 0), "lon": round(pt.x, 6) if pt else "", "lat": round(pt.y, 6) if pt else ""}
        for n in names:
            t, g = trees[n]; v = ""
            if pt is not None:
                for j in t.query(pt):
                    if g[j][0].contains(pt): v = g[j][1]; break
            r[n] = v if v is not None else ""
        prim = [r[n] for n in cfg.get("compare", [])]
        r["layers_agree"] = "" if len(prim) < 2 else ("Y" if len(set(prim)) == 1 else "N")
        agree[r["layers_agree"]] += 1
        rows.append(r)
        a = norm(p.get("PROPADDRESS"))
        if a: idx.setdefault(a, []).append(p.get("PRINTKEY"))
    with open(os.path.join(out, "parcels.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    json.dump(idx, open(os.path.join(out, "address_index.json"), "w"))
    meta["parcels"] = len(rows); meta["addresses_indexed"] = len(idx); meta["layers_agree_counts"] = dict(agree)
    json.dump(meta, open(os.path.join(out, "parcels_meta.json"), "w"), indent=1)
    print(f"{slug}: {len(rows)} parcels, layers {names}, agree {dict(agree)}")
if __name__ == "__main__":
    slug = sys.argv[1]
    try: main(slug)
    except Exception as e:
        os.makedirs(os.path.join(HERE, slug), exist_ok=True)
        json.dump({"failed_utc": datetime.now(timezone.utc).isoformat(), "error": str(e)[:400]}, open(os.path.join(HERE, slug, "parcels_meta.json"), "w"), indent=1)
        print(slug, "FAILED", e); sys.exit(0)
