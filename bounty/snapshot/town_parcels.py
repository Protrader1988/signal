"""Expansion town packs: per-parcel district snapshot for one town.
Usage: python town_parcels.py <town_slug>   (config in bounty/rules/expansion/towns/<slug>_snapshot.json)
Pulls the town's Westchester County parcel layer and every City zoning layer named in the config, assigns each parcel
the code of each layer at a representative point, and writes bounty/snapshot/<slug>/parcels.csv, address_index.json,
layers/<name>.geojson and parcels_meta.json. Disagreements between layers are written per parcel, never resolved here.
Reference data for the town pack only; nothing in the Bronx engine reads it."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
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
            if url.endswith("/query") and not (i % 2):   # POST first (long objectIds overflow a GET URL on ArcGIS Online); retries alternate to GET for servers that refuse POST
                req = urllib.request.Request(url, data=urllib.parse.urlencode(params).encode(), headers=dict(UA, **{"Content-Type": "application/x-www-form-urlencoded"}))
            else:
                req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=UA)
            r = json.loads(urllib.request.urlopen(req, timeout=90).read())
            if isinstance(r, dict) and "error" in r: raise RuntimeError(r["error"])
            return r
        except Exception as e:
            last = e
            if "'code': 400" in str(e) and i >= 1: break   # a 400 is the query, not the network: stop retrying
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"{last} at {url}")
def _batch(layer_url, ids, fields):
    q = {"objectIds": ",".join(map(str, ids)), "outFields": fields, "returnGeometry": "true", "outSR": 4326, "geometryPrecision": 6}
    time.sleep(0.5)   # gentle pacing: the county server throttles bursts
    try:
        return get(layer_url + "/query", dict(q, f="geojson")).get("features", [])
    except Exception:   # some ArcGIS Server instances refuse f=geojson (HTTP 500): fall back to Esri JSON and convert
        try:
            ej = get(layer_url + "/query", dict(q, f="json"))
        except Exception:
            if len(ids) <= 25 and fields == "*": raise
            if len(ids) <= 25: return _batch(layer_url, ids, "*")   # a named field the layer lacks fails the query: retry with all fields
            h = len(ids) // 2   # a bad record fails the whole batch: split
            return _batch(layer_url, ids[:h], fields) + _batch(layer_url, ids[h:], fields)
        out = []
        for ft in ej.get("features", []):
            g = ft.get("geometry") or {}
            geo = {"type": "Polygon", "coordinates": g["rings"]} if g.get("rings") else ({"type": "Point", "coordinates": [g["x"], g["y"]]} if "x" in g else None)
            out.append({"type": "Feature", "properties": ft.get("attributes", {}), "geometry": geo})
        return out
def pull(layer_url, where="1=1", fields="*"):
    try:
        ids = get(layer_url + "/query", {"where": where, "returnIdsOnly": "true", "f": "json"}).get("objectIds") or []
    except Exception as e:   # some layers refuse 1=1: ask with the layer's own object-id field instead
        info = get(layer_url, {"f": "json"}); oid = info.get("objectIdField") or next((f["name"] for f in info.get("fields", []) if f.get("type") == "esriFieldTypeOID"), None)
        if not oid or where != "1=1": raise
        ids = get(layer_url + "/query", {"where": f"{oid} > 0", "returnIdsOnly": "true", "f": "json"}).get("objectIds") or []
    ids.sort(); feats = []
    for i in range(0, len(ids), 500):
        feats += _batch(layer_url, ids[i:i + 500], fields)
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
        if L.get("layer_name"):   # service URL without a layer index: pick the layer by name
            lyrs = get(url, {"f": "json"}).get("layers") or []
            hit = [l for l in lyrs if re.search(L["layer_name"], l["name"], re.I)] or lyrs[:1] or [{"id": 0, "name": "(no layer list; layer 0)"}]
            meta["layers"][L["name"] + "_layers"] = [(l["id"], l["name"]) for l in lyrs]
            url = url + "/" + str(hit[0]["id"])
        f, led = pull(url, where=L.get("where", "1=1"))
        atomic_write(os.path.join(out, "layers", L["name"] + ".geojson"), json.dumps({"type": "FeatureCollection", "features": f}))
        cf = L["code_field"]
        def code(pr):
            if isinstance(cf, list): return " / ".join(str(pr.get(k)) for k in cf if pr.get(k) not in (None, ""))
            return pr.get(cf)
        geoms = [(shape(x["geometry"]), code(x["properties"])) for x in f if x.get("geometry")]
        meta.setdefault("layer_fields", {})[L["name"]] = sorted((f[0]["properties"] if f else {}).keys())
        trees[L["name"]] = (STRtree([g for g, _ in geoms]), geoms)
        meta["layers"][L["name"]] = {"url": url, "features": len(f), "last_edit": led, "codes": sorted({str(c) for _, c in geoms})}
    if cfg.get("parcels"):   # non-Westchester backbone (CT CAMA / NJ MOD-IV composite): field map in the config
        return other_backbone(cfg, out, meta, trees)
    allL = get(COUNTY, {"f": "json"})["layers"]
    parcels, meta["county_parcels"] = [], []
    for nm in [cfg["county_layer"]] + cfg.get("extra_county_layers", []):
        lid = nm
        if isinstance(nm, str):
            lyr = [l for l in allL if l["name"].lower() == nm.lower()]
            if not lyr: raise RuntimeError("county layer not found: " + nm)
            lid = lyr[0]["id"]
        ps, led = pull(f"{COUNTY}/{lid}", fields="PRINTKEY,SBL,PROPADDRESS,PROPZIP,PROPERTYCLASS,OWNERNAME,SHAPE.AREA")
        for x in ps: x["properties"]["_layer"] = nm
        parcels += ps
        meta["county_parcels"].append({"url": f"{COUNTY}/{lid}", "name": nm, "parcels": len(ps), "last_edit": led})
    if len(meta["county_parcels"]) == 1: meta["county_parcels"] = meta["county_parcels"][0]
    if cfg.get("save_parcel_geometry"):
        atomic_write(os.path.join(out, "layers", "county_parcels.geojson"), json.dumps({"type": "FeatureCollection", "features": parcels}))
    rows, idx, agree = [], {}, Counter()
    names = [L["name"] for L in cfg["zoning_layers"] if L["name"] in trees]
    for x in parcels:
        p = x["properties"]
        try: pt = shape(x["geometry"]).representative_point()
        except Exception: pt = None
        r = {"printkey": p.get("PRINTKEY"), "sbl": p.get("SBL"), "address": p.get("PROPADDRESS"), "zip": p.get("PROPZIP"), "class": p.get("PROPERTYCLASS"),
             "owner": p.get("OWNERNAME"), "lot_sf": round(p.get("SHAPE.AREA") or 0), "county_layer": p.get("_layer"), "lon": round(pt.x, 6) if pt else "", "lat": round(pt.y, 6) if pt else ""}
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
    with atomic_open(os.path.join(out, "parcels.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    atomic_write(os.path.join(out, "address_index.json"), json.dumps(idx))
    meta["parcels"] = len(rows); meta["addresses_indexed"] = len(idx); meta["layers_agree_counts"] = dict(agree)
    atomic_write(os.path.join(out, "parcels_meta.json"), json.dumps(meta, indent=1))
    print(f"{slug}: {len(rows)} parcels, layers {names}, agree {dict(agree)}")
def other_backbone(cfg, out, meta, trees):
    S = cfg["parcels"]; F = S["fields"]
    parcels, led = pull(S["url"], where=S.get("where", "1=1"), fields=",".join(sorted({v for x in F.values() for v in (x if isinstance(x, list) else [x])} | set(S.get("extra", [])))))
    meta["parcel_backbone"] = {"url": S["url"], "where": S.get("where"), "parcels": len(parcels), "last_edit": led, "basis": S.get("basis", "")}
    if cfg.get("save_parcel_geometry"):
        atomic_write(os.path.join(out, "layers", "parcels_geometry.geojson"), json.dumps({"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"printkey": x["properties"].get(F["printkey"])}, "geometry": x["geometry"]} for x in parcels]}))
    names = [L["name"] for L in cfg["zoning_layers"] if L["name"] in trees]
    rows, idx = [], {}
    for x in parcels:
        p = x["properties"]
        try: g = shape(x["geometry"]); pt = g.representative_point()
        except Exception: g = pt = None
        area = p.get(F["lot_sf"]) if F.get("lot_sf") else None
        if F.get("acres") and p.get(F["acres"]): area = float(p[F["acres"]]) * 43560
        r = {"printkey": p.get(F["printkey"]), "sbl": p.get(F.get("sbl", F["printkey"])), "address": next((str(p.get(k)).strip() for k in (F["address"] if isinstance(F["address"], list) else [F["address"]]) if p.get(k) not in (None, "")), ""), "zip": p.get(F.get("zip", "")) if F.get("zip") else "",
             "class": p.get(F["class"]) if F.get("class") else "", "owner": p.get(F["owner"]), "lot_sf": round(float(area or 0)), "lon": round(pt.x, 6) if pt else "", "lat": round(pt.y, 6) if pt else ""}
        for k in S.get("extra", []): r[k] = p.get(k)
        for n in names:
            t, gg = trees[n]; v = ""
            if pt is not None:
                for j in t.query(pt):
                    if gg[j][0].contains(pt): v = gg[j][1]; break
            r[n] = v if v is not None else ""
        rows.append(r)
        a = norm(r["address"])
        if a: idx.setdefault(a, []).append(r["printkey"])
    with atomic_open(os.path.join(out, "parcels.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    atomic_write(os.path.join(out, "address_index.json"), json.dumps(idx))
    meta["parcels"] = len(rows); meta["addresses_indexed"] = len(idx)
    Q = cfg.get("sales_socrata")
    if Q:   # official recorded-sales listing (CT OPM 5mzw-sjtu / similar): every row for the town since the given date
        sales, off = [], 0
        while True:
            b = get(Q["url"], {"$where": Q["where"], "$limit": 50000, "$offset": off, "$order": ":id"})
            sales += b; off += 50000
            if len(b) < 50000: break
        fl = sorted({k for r in sales for k in r})
        with atomic_open(os.path.join(out, "sales.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fl); w.writeheader(); w.writerows(sales)
        meta["sales"] = {"url": Q["url"], "where": Q["where"], "rows": len(sales), "basis": Q.get("basis", ""), "latest": max((r.get(Q.get("date_field", "daterecorded")) or "" for r in sales), default="")}
    atomic_write(os.path.join(out, "parcels_meta.json"), json.dumps(meta, indent=1))
    print(f"{cfg['town']}: {len(rows)} parcels, layers {names}, sales {meta.get('sales', {}).get('rows')}")
if __name__ == "__main__":
    slug = sys.argv[1]
    try: main(slug)
    except Exception as e:
        os.makedirs(os.path.join(HERE, slug), exist_ok=True)
        atomic_write(os.path.join(HERE, slug, "parcels_meta.json"), json.dumps({"failed_utc": datetime.now(timezone.utc).isoformat(), "error": str(e)[:400]}, indent=1))
        print(slug, "FAILED", e); sys.exit(0)
