"""Geography probe for the expansion build (Dec 14): reads service metadata only (fields, counts, last edits, layer lists) and writes
bounty/snapshot/geo_probe.json. No parcel data is stored. Run in GitHub Actions (the build workspace cannot reach these hosts)."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import json, os, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (BountyEngine public records snapshot)"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo_probe.json")
def get(url, params=None):
    last = None
    for i in range(4):
        try:
            u = url + ("?" + urllib.parse.urlencode(params) if params else "")
            raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
            try: return json.loads(raw)
            except Exception: return {"_text": raw[:400].decode("utf-8", "ignore")}
        except Exception as e:
            last = e; time.sleep(4 * (i + 1))
    return {"_error": str(last)[:300]}
def layer(url):
    i = get(url, {"f": "json"})
    if "_error" in i or "error" in i: return {"url": url, "error": i.get("_error") or i.get("error")}
    led = (i.get("editingInfo") or {}).get("lastEditDate") or (i.get("editingInfo") or {}).get("dataLastEditDate")
    n = get(url + "/query", {"where": "1=1", "returnCountOnly": "true", "f": "json"})
    return {"url": url, "name": i.get("name"), "fields": [f["name"] for f in i.get("fields") or []], "last_edit_ms": led, "count": n.get("count"), "geometry": i.get("geometryType")}
def groupcount(url, field, where="1=1"):
    st = json.dumps([{"statisticType": "count", "onStatisticField": field, "outStatisticFieldName": "n"}])
    r = get(url + "/query", {"where": where, "groupByFieldsForStatistics": field, "outStatistics": st, "f": "json"})
    if "features" not in r: return {"error": r.get("error") or r.get("_error")}
    return {str(f["attributes"].get(field)): f["attributes"].get("n") for f in r["features"]}
P = {}
cfg = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
for key, spec in cfg.items():
    spec_key = key
    try:
        if spec["kind"] == "layer":
            P[key] = layer(spec["url"])
            if spec.get("group"): P[key]["group"] = groupcount(spec["url"], spec["group"], spec.get("where", "1=1"))
        elif spec["kind"] == "services":
            r = get(spec["url"], {"f": "json"})
            P[key] = {"services": [(s.get("name"), s.get("type")) for s in r.get("services") or []], "folders": r.get("folders"), "layers": [(l.get("id"), l.get("name")) for l in r.get("layers") or []], "error": r.get("_error") or r.get("error")}
        elif spec["kind"] == "socrata":
            P[key] = {q: get(spec["url"], {"$query": q}) for q in spec["queries"]}
            if not spec["queries"]:   # Opendatasoft catalog search
                r = get(spec["url"], {"where": 'search("zoning")', "limit": 50})
                P[key] = [(d.get("dataset_id"), (d.get("metas") or {}).get("default", {}).get("title"), (d.get("metas") or {}).get("default", {}).get("modified")) for d in r.get("results") or []] if isinstance(r, dict) else r
        elif spec["kind"] == "webapp":   # official web app -> its web map -> operational layer URLs (metadata only)
            a = get(f"https://www.arcgis.com/sharing/rest/content/items/{spec['id']}/data", {"f": "json"})
            wm = (a.get("map") or {}).get("itemId") or (a.get("values") or {}).get("webmap") or spec.get("webmap")
            m = get(f"https://www.arcgis.com/sharing/rest/content/items/{wm}/data", {"f": "json"}) if wm else {}
            def walk(ls): 
                for l in ls or []:
                    yield (l.get("title"), l.get("url"))
                    yield from walk(l.get("layers"))
            P[spec_key] = {"webmap": wm, "layers": list(walk(m.get("operationalLayers")))}
        elif spec["kind"] == "agol_search":
            r = get("https://www.arcgis.com/sharing/rest/search", {"q": spec["q"], "num": 25, "f": "json"})
            P[key] = [(x.get("title"), x.get("type"), x.get("owner"), x.get("url"), x.get("modified")) for x in r.get("results") or []]
    except Exception as e:
        P[key] = {"error": str(e)[:300]}
    print(key, json.dumps(P[key])[:300])
atomic_write(OUT, json.dumps(P, indent=1))
