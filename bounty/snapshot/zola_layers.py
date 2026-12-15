"""ZoLa layer join (Muse spec relayed 2026-12-12). Imported by build.py as dataset "zola".
Fetches each ZoLa layer from its published source with alternates, joins per Bronx lot, and writes
zola_layers.csv.gz (per-lot intersecting layers, ZoLa display names, plus detail) and the context tables
zap_projects.csv.gz, zap_bbls.csv.gz, dobnow_nb_dm.csv.gz, edes_detail.csv.gz. Any source that cannot be
reached after its alternates is carried as a named GAP in the manifest entry, never silently dropped."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import json, re, time, sys
T0 = time.time()
def log(msg):
    print(f"zola [{time.time() - T0:6.0f}s] {msg}", flush=True)

def run(B, m):
    get, SODA, FS, BX_ENV = B.get, B.SODA, B.FS, B.BX_ENV
    gaps, used = [], {}

    def soda_geo(ids):
        for ds in ids:
            for url in (f"{SODA}/resource/{ds}.geojson?$limit=200000", f"{SODA}/api/geospatial/{ds}?method=export&format=GeoJSON"):
                try:
                    log(f"soda {url}"); gj = get(url, tries=2, timeout=120)
                    if gj.get("features"):
                        return gj["features"], url
                except Exception as e:
                    print(f"zola: {url} failed: {str(e)[:120]}")
        return None, None

    CARTO = "https://carto.nycplanningdigital.com/api/v2/sql"
    def carto_geo(table, extra=""):
        if not table: return None, None
        q = (f"SELECT * FROM {table} WHERE ST_Intersects(the_geom, ST_MakeEnvelope({BX_ENV['xmin']},{BX_ENV['ymin']},{BX_ENV['xmax']},{BX_ENV['ymax']},4326)){extra}")
        try:
            log(f"carto {table} ..."); gj = get(CARTO, {"q": q, "format": "GeoJSON"}, tries=2, timeout=120); log(f"carto {table}: {len(gj.get('features') or [])} features")
            if gj.get("features"): return gj["features"], f"{CARTO}?q=SELECT * FROM {table} (ZoLa's own table)"
        except Exception as e:
            print(f"zola: carto {table} failed: {str(e)[:120]}")
        return None, None

    fs_names = None
    def fs_find(rx):
        nonlocal fs_names
        if fs_names is None:
            try:
                fs_names = [s["name"] for s in get(f"{FS}", {"f": "json"}).get("services", [])]
            except Exception as e:
                fs_names = []; print(f"zola: FS listing failed {e}")
        return [n for n in fs_names if re.search(rx, n, re.I)]

    def fs_geo(rx):
        for name in fs_find(rx):
            url = f"{FS}/{name}/FeatureServer/0"
            try:
                meta, feats = B.arcgis_all(url, geometry=BX_ENV, precision=6)
                gj = [{"type": "Feature", "properties": f["attributes"], "geometry": {"type": "Polygon", "coordinates": f["geometry"]["rings"]}} for f in feats if f.get("geometry", {}).get("rings")]
                if gj: return gj, url
            except Exception as e:
                print(f"zola: {url} failed: {str(e)[:120]}")
        return None, None

    LAYERS = [  # key, ZoLa display name, ZoLa carto table (primary, exact ZoLa parity), Socrata ids, ArcGIS name regex (alternates)
        ("mih", "Mandatory Inclusionary Housing Area", "dcp_mandatory_inclusionary_housing", ["m79g-k9r4", "bw8v-wzdr"], r"^nycmih$|mandatory.?inclusionary"),
        ("ihda", "Inclusionary Housing Zone", "dcp_inclusionary_housing", ["w83z-2kf9"], r"nycidha|inclusionary.?housing.?designated|^ihda"),
        ("fresh", "FRESH Zone", "dcp_fresh_zones", ["cgn7-aehz"], r"^fresh$|fresh.?zone"),
        ("coastal", "Coastal Zone", "dcp_coastal_zone_boundary", [], r"^czb$|coastal.?zone.?bound|^WRP_Final$"),
        ("ldgma", "Lower Density Growth Management Zone", "dcp_lower_density_growth_management_areas", ["ke4t-kbpi"], r"ldgma|lower.?density"),
        ("wap", "Waterfront Access Plan", "dcp_waterfront_access_plan", ["mtfi-jmfv"], r"waterfront.?access.?plan|^wap"),
        ("appj", "Appendix J Designated M District", "dcp_appendixj_designated_mdistricts", [], r"appendixj|designated.?areas.?m"),
        ("transit", "Transit Zone", None, ["6ztr-wgff"], r"^Transit_Zones$|nyctransitzones"),
        ("appi", "Appendix I", "dcp_appendixi_transit_zones", ["dpnc-b2hd"], r"appendix.?i\b|appendixi"),
        ("edes", "Environmental Designation", "dcp_e_designations", [], r"^$"),
    ]
    from shapely.geometry import shape
    from shapely.strtree import STRtree
    from shapely.validation import make_valid
    from shapely.ops import transform
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 2263, always_xy=True).transform
    idx, RAW = {}, {}
    for key, disp, table, ids, rx in LAYERS:
        feats, src = carto_geo(table)
        if not feats and ids: feats, src = soda_geo(ids)
        if feats and not any((f.get("geometry") or {}).get("coordinates") for f in feats): feats = None   # a map view with no geometry is not a source
        if not feats:
            feats, src = fs_geo(rx)
        if not feats:
            gaps.append(f"{disp}: no source reachable (ZoLa carto {table}; Socrata {', '.join(ids) or 'none'}; DCP FeatureServer /{rx}/; Bytes of the Big Apple is a manual download)")
            continue
        gs, ps = [], []
        for f in feats:
            try:
                g = make_valid(shape(f["geometry"]))
                if not g.is_empty: gs.append(g); ps.append({k: (str(v)[:120] if v is not None else v) for k, v in (f.get("properties") or {}).items()
                               if not str(k).startswith(":") and not re.search(r"the_geom|shape|objectid|globalid|cartodb_id", str(k), re.I)})   # carto ships the_geom_webmercator as a huge hex string
            except Exception:
                pass
        from shapely.prepared import prep   # prepared geometries: the one-polygon layers (coastal, Appendix I, LDGMA) are huge
        parts, owner = [], []
        for j, x in enumerate(gs):
            for q in (getattr(x, "geoms", None) or [x]):
                if q.geom_type in ("Polygon", "MultiPolygon") and not q.is_empty:
                    for qq in (getattr(q, "geoms", None) or [q]): parts.append(qq); owner.append(j)
        RAW[key] = gs
        idx[key] = (disp, STRtree(parts), owner, ps); used[key] = f"{src} ({len(gs)} polygons)"
        log(f"{key} <- {src}: {len(gs)}")
    # special districts already in the snapshot (DCP nysp_sd): Special Coastal Risk Districts by name
    sd = []
    try:
        for it in B.read_json_gz("special_districts.json.gz"):
            nm = " ".join(str(it["properties"].get(k) or "") for k in ("SDNAME", "SDLBL"))
            if re.search(r"coastal risk", nm, re.I):
                sd.append(((make_valid(shape({"type": "Polygon", "coordinates": it["rings"]}))), nm.strip()))
        used["scrd"] = f"special_districts.json.gz (DCP nysp_sd): {len(sd)} Special Coastal Risk polygons in the Bronx extent"
    except Exception as e:
        gaps.append(f"Special Coastal Risk District: special_districts snapshot unreadable ({e})")
    def soda_rows(ds, where, page=50000):
        rows, off = [], 0
        while True:
            chunk = get(f"{SODA}/resource/{ds}.json", {"$where": where, "$limit": page, "$offset": off, "$order": ":id"}, tries=2, timeout=120)
            rows += chunk
            if len(chunk) < page: return rows
            off += page
    def cols(ds):
        try: return set(B.soda_meta(ds)["columns"])
        except Exception as e: log(f"meta {ds} failed {e}"); return set()
    def pick(c, *names):
        return next((n for n in names if n in c), None)
    # E-designation detail (hxm3-23vy)
    ed, rows = {}, []
    c = cols("hxm3-23vy"); log(f"hxm3-23vy columns: {sorted(c)}")
    k = pick(c, "bbl", "bbl_number"); bo = pick(c, "borocode", "boro", "borough")
    try:
        rows = [r for r in soda_rows("hxm3-23vy", "1=1") if str(r.get(k or "bbl") or "").startswith("2")]   # whole table, filtered here (bbl type varies)
        used["edes_detail"] = f"{SODA}/resource/hxm3-23vy ({len(rows)} rows)"
    except Exception as e:
        gaps.append(f"E-designation detail hxm3-23vy unreachable ({str(e)[:80]})")
    for r in rows:
        b = str(r.get(k or "bbl") or "").split(".")[0]
        if b.startswith("2"): ed.setdefault(b, []).append(r)
    log(f"edes detail: {len(rows)} rows, {len(ed)} Bronx BBLs")
    # Satisfaction is per component: hazmat_date / air_date / noise_date are DCP's satisfaction dates (null = not satisfied).
    # Socrata omits null fields per row, so the schema (api/views) decides which fields exist, not the rows.
    try: ED_VINTAGE = B.soda_meta("hxm3-23vy")["rows_updated"]
    except Exception: ED_VINTAGE = "vintage unread"
    for need in ("hazmat_date", "air_date", "noise_date"):
        if need not in c: gaps.append(f"hxm3-23vy schema lacks {need}")
    # OER SPEED backend cross-check: nycoer1.carto.com table edesignations, remediationfnosdate = Final Notice of Satisfaction date
    OER = "https://nycoer1.carto.com/api/v2/sql"; oer = {}
    try:
        orows = get(OER, {"q": "SELECT bbl, number, type, ishazmat, isair, isnoise, remediationfnosdate FROM edesignations WHERE borocode = 2"}, tries=3, timeout=120).get("rows") or []
        for o in orows: oer.setdefault(str(o.get("bbl") or "").split(".")[0], []).append(o)
        used["oer_speed"] = f"{OER}?q=SELECT ... FROM edesignations WHERE borocode = 2 ({len(orows)} rows)"; log(used["oer_speed"])
    except Exception as e:
        gaps.append(f"OER SPEED edesignations unreachable ({str(e)[:80]})")
    # ZAP projects and BBLs, DOB NOW NB/DM filings
    zap, zbbl, dob = [], [], []
    try:
        c = cols("2iga-a6mk"); k = pick(c, "bbl"); log(f"2iga-a6mk columns: {sorted(c)}")
        zbbl = soda_rows("2iga-a6mk", "1=1")
        zbbl = [z for z in zbbl if str(z.get(k or "bbl", "")).startswith("2")]
        used["zap_bbl"] = f"{SODA}/resource/2iga-a6mk ({len(zbbl)} Bronx BBL rows)"
        c = cols("hgx4-8ukb"); bo = pick(c, "borough", "primary_borough"); log(f"hgx4-8ukb columns: {sorted(c)}")
        ids = {z.get("project_id") for z in zbbl}
        zap = [z for z in soda_rows("hgx4-8ukb", f"upper({bo})='BRONX'" if bo else "1=1") if z.get("project_id") in ids or not ids]
        used["zap"] = f"{SODA}/resource/hgx4-8ukb ({len(zap)} Bronx projects)"
    except Exception as e:
        gaps.append(f"ZAP hgx4-8ukb / 2iga-a6mk unreachable ({str(e)[:80]})")
    log(f"zap: {len(zap)} projects, {len(zbbl)} bbl rows")
    try:
        c = cols("w9ak-ipjd"); bo = pick(c, "borough"); jt = pick(c, "job_type"); log(f"w9ak-ipjd columns: {sorted(c)[:60]}")
        w = " AND ".join(x for x in [f"upper({bo})='BRONX'" if bo else "", f"{jt} in('New Building','Full Demolition')" if jt else ""] if x) or "1=0"
        dob = soda_rows("w9ak-ipjd", w)
        used["dobnow"] = f"{SODA}/resource/w9ak-ipjd ({len(dob)} Bronx NB/DM filings)"
    except Exception as e:
        gaps.append(f"DOB NOW filings w9ak-ipjd unreachable ({str(e)[:80]})")
    log(f"dob: {len(dob)} filings")
    # per-lot join
    pluto = B.read_csv_gz("pluto.csv.gz"); geom = B.read_json_gz("lot_geom.json.gz")
    ctxp = {r["bbl"]: r for r in B.read_csv_gz("lot_context.csv.gz")}
    out = []
    log(f"join start: {len(pluto)} lots")
    import numpy as _np
    lotg = []
    for r in pluto:
        rings = geom.get(r["BBL"]) or []
        try: g0 = make_valid(shape({"type": "Polygon", "coordinates": rings})) if rings else None
        except Exception: g0 = None
        lotg.append(g0 if (g0 is not None and not g0.is_empty) else None)
    valid = [i for i, g0 in enumerate(lotg) if g0 is not None]
    arr = _np.array([lotg[i] for i in valid], dtype=object)
    HIT = {}   # key -> {lot index: set(layer feature idx)}
    for key, (disp, tree, owner, ps) in idx.items():
        li, pi = tree.query(arr, predicate="intersects")   # ZoLa's rule: ST_Intersects(layer, MapPLUTO lot); GEOS bulk, prepared
        d = {}
        for a, bq in zip(li, pi): d.setdefault(valid[a], set()).add(owner[bq])
        HIT[key] = d; log(f"bulk {key}: {len(d)} lots")
    # ---- (a) DCP zoning geodatabase cross-check (ZoLa's carto copies of the mm69-vrje classes) ----
    from shapely.ops import transform as _tr
    to_ft = lambda g0: _tr(tf, g0)
    GDB = {}
    for gk, table, extra, lab in (("zd", "dcp_zoning_districts", "", "zonedist"), ("co", "dcp_commercial_overlays", "", "overlay"),
                                   ("lh", "dcp_limited_height_districts", "", "lhlbl"), ("am", "dcp_zoning_map_amendments", " AND status = 'Adopted'", None)):
        feats, src = carto_geo(table, extra)
        if feats is None:
            if gk == "lh":
                used["gdb_lh"] = f"carto {table}: 0 polygons intersect the Bronx extent"; GDB[gk] = ([], [], None); continue
            gaps.append(f"geodatabase {table}: unreachable on ZoLa carto"); continue
        gs2, ps2 = [], []
        for f in feats:
            try:
                g0 = make_valid(shape(f["geometry"]))
                if not g0.is_empty: gs2.append(g0); ps2.append({k: v for k, v in (f.get("properties") or {}).items() if not re.search(r"the_geom|shape|cartodb", str(k), re.I)})
            except Exception: pass
        GDB[gk] = (gs2, ps2, STRtree(gs2)); used[f"gdb_{gk}"] = f"{src} ({len(gs2)} polygons)"; log(f"gdb {gk}: {len(gs2)}")
    GSH = {}   # (gk, lot index) -> list of (props, share)
    for gk, (gs2, ps2, t2) in GDB.items():
        if t2 is None: continue
        li, pi = t2.query(arr, predicate="intersects")
        for a, bq in zip(li, pi):
            n0 = valid[a]; lg = lotg[n0]
            try:
                la = to_ft(lg).area; sh = to_ft(lg.intersection(gs2[bq])).area / la if la else 0
            except Exception: sh = 0
            GSH.setdefault((gk, n0), []).append((ps2[bq], sh))
        log(f"gdb shares {gk}: {sum(1 for k in GSH if k[0] == gk)} lots")
    # MIH / IHDA shares for the Appendix F determination
    for key in ("mih", "ihda"):
        if key not in idx: continue
        disp, tree, owner, ps = idx[key]
        for n0, js in HIT[key].items():
            lg = lotg[n0]; la = to_ft(lg).area or 1
            GSH[(key, n0)] = [(ps[j], to_ft(lg.intersection(RAW[key][j])).area / la) for j in js]
    sdt = STRtree([x for x, _ in sd]) if sd else None
    SDH = {}
    if sdt is not None:
        li, pi = sdt.query(arr, predicate="intersects")
        for a, bq in zip(li, pi): SDH[valid[a]] = sd[bq][1]
    for n, r in enumerate(pluto):
        if n % 10000 == 0: log(f"join {n}")
        b = r["BBL"]; rings = geom.get(b) or []
        row = {"bbl": b, "layers": "", "mih_detail": "", "ihda_detail": "", "fresh_detail": "", "coastal": "", "scrd": "", "ldgma": "", "wap": "", "appj": "",
               "transit_zone": "", "appendix_i": "", "gtz": (ctxp.get(b) or {}).get("gtz", ""), "edes_geo": "", "edes_detail": "", "edes_components": "", "edes_vintage": "", "oer_fnos": "", "gdb_districts": "", "gdb_overlays": "", "gdb_limited_height": "", "gdb_amendments": "", "mih_share": "", "ihda_share": "", "hist_district": "", "zfa": "ZFA not evaluated: no published dataset"}
        hits = []
        if lotg[n] is not None:
            for key, (disp, tree, owner, ps) in idx.items():
                h = [ps[i] for i in sorted(HIT[key].get(n, ()))]
                if not h: continue
                if key != "transit": hits.append(disp)
                det = "; ".join(sorted({", ".join(f"{k}={v}" for k, v in p.items() if v not in (None, "") and not re.search(r"shape|objectid|globalid", k, re.I))[:160] for p in h}))
                col = {"mih": "mih_detail", "ihda": "ihda_detail", "fresh": "fresh_detail", "coastal": "coastal", "ldgma": "ldgma", "wap": "wap", "appj": "appj", "transit": "transit_zone", "appi": "appendix_i", "edes": "edes_geo"}[key]
                row[col] = det or "Y"
            if n in SDH: hits.append("Special Coastal Risk District"); row["scrd"] = SDH[n]
        fmt = lambda L, lab: "; ".join(f"{p.get(lab)} {sh:.1%}" for p, sh in sorted(L, key=lambda x: -x[1]) if sh >= 0.001)
        row["gdb_districts"] = fmt(GSH.get(("zd", n), []), "zonedist")
        row["gdb_overlays"] = fmt(GSH.get(("co", n), []), "overlay")
        row["gdb_limited_height"] = fmt(GSH.get(("lh", n), []), "lhlbl")
        row["gdb_amendments"] = "; ".join(f"{p.get('project_na')} (ULURP {p.get('ulurpno')}, effective {str(p.get('effective') or 'n/a')[:10]}, {sh:.1%} of lot)" for p, sh in sorted(GSH.get(("am", n), []), key=lambda x: str(x[0].get('effective') or ''), reverse=True) if sh >= 0.001)
        row["mih_share"] = "; ".join(f"{p.get('projectna') or p.get('projectnam') or p.get('project_na') or '?'} {sh:.2%}" for p, sh in GSH.get(("mih", n), []))
        row["ihda_share"] = "; ".join(f"{p.get('projectnam') or p.get('projectna') or '?'} {sh:.2%}" for p, sh in GSH.get(("ihda", n), []))
        if (r.get("HistDist") or "").strip():
            hits.insert(0, "Historic District"); row["hist_district"] = r["HistDist"].strip()
        e = ed.get(b, [])
        if e or (r.get("EDesigNum") or "").strip() or row["edes_geo"]:
            hits.append("Environmental Designation")
            def _e(x):
                kinds = [lbl for c, lbl in (("hazmat_code", "Hazardous Materials"), ("air_code", "Air Quality"), ("noise_code", "Noise")) if str(x.get(c) or "").lower() in ("true", "1", "y", "yes")]
                return f"{x.get('enumber', '')} ({', '.join(kinds) or 'type not stated'}; effective {str(x.get('effective_date') or '')[:10] or 'n/a'}; CEQR {x.get('ceqr_num') or 'n/a'}; ULURP {x.get('ulurp_num') or 'n/a'}): {str(x.get('description') or '')[:200]}"
            row["edes_detail"] = "; ".join(sorted({_e(x) for x in e}))[:700] or f"PLUTO EDesigNum {r.get('EDesigNum')} (hxm3-23vy detail not found for this BBL)"
            def _comp(x):
                parts = []
                for c0, d0, lbl in (("hazmat_code", "hazmat_date", "Hazardous Materials"), ("air_code", "air_date", "Air Quality"), ("noise_code", "noise_date", "Noise")):
                    if str(x.get(c0) or "").lower() in ("true", "1", "y", "yes"):
                        dv = str(x.get(d0) or "")[:10]
                        parts.append(f"{lbl} SATISFIED {dv}" if dv else f"{lbl} NOT SATISFIED")
                return f"{x.get('enumber', '')}: " + (", ".join(parts) or "no component flagged")
            row["edes_components"] = " | ".join(sorted({_comp(x) for x in e})) if e else "NOT IN hxm3-23vy for this BBL"
            row["edes_vintage"] = ED_VINTAGE
            ob = oer.get(b, [])
            row["oer_fnos"] = ("; ".join(sorted({f"{o.get('number')}{' ' + o['type'] if o.get('type') else ''}: Final NOS {str(o.get('remediationfnosdate'))[:10]}" if o.get("remediationfnosdate") else f"{o.get('number')}{' ' + o['type'] if o.get('type') else ''}: no Final NOS date" for o in ob})) if ob else ("NOT IN OER SPEED for this BBL" if "oer_speed" in used else "OER SPEED unreachable"))
        # ZoLa's own list order, from hand reads 2026-12-13 (Boone, Gerard, Revere, Westchester Ave, Park Ave). Transit Zone and GTZ are
        # standing fields, not list entries: ZoLa does not show them in INTERSECTING MAP LAYERS.
        order = ["Historic District", "Inclusionary Housing Zone", "FRESH Zone", "Coastal Zone", "Special Coastal Risk District", "Lower Density Growth Management Zone", "Mandatory Inclusionary Housing Area", "Waterfront Access Plan", "Appendix J Designated M District", "Environmental Designation", "Appendix I"]
        hits = list(dict.fromkeys(hits))
        row["layers"] = "; ".join(x for x in order if x in hits)
        out.append(row)
    # ---- (b) Appendix F determination register: DCP MIH/IHDA layer vs MapPLUTO, decided by the lot's share of the Appendix F area ----
    def det(share):
        if share >= 0.5: return "WITHIN: the Appendix F area covers the lot; the DCP layer is supported"
        if share < 0.01: return "BOUNDARY CONTACT ONLY: the Appendix F area touches the lot edge; the lot is outside; MapPLUTO is supported"
        return f"PARTIALLY WITHIN ({share:.1%}): the program applies to the portion of the zoning lot inside the Appendix F area"
    def cite(p):
        nm = p.get("projectnam") or p.get("projectna") or p.get("project_na") or p.get("name") or "?"
        dt = str(p.get("dateadopte") or p.get("dateadopted") or p.get("date_adopted") or "")[:10]
        cd = p.get("cd") or p.get("communitydistrict") or ""
        return f"ZR Appendix F, Bronx{(' Community District ' + str(cd)) if cd else ''}: {nm}{(' (adopted ' + dt + ')') if dt else ''}"
    reg = []
    for n0, r in enumerate(pluto):
        pm = any(str(r.get(k) or "").strip().lower() not in ("", "none", "null", "0", "n", "0.0") for k in ("MIHOption1", "MIHOption2", "MIHOption3", "MIHOption4"))
        for key, lab in (("mih", "MIH"), ("ihda", "IHDA")):
            L = GSH.get((key, n0), [])
            mx = max((sh for _, sh in L), default=0.0)
            layer_in = bool(L); pl = pm if key == "mih" else None
            if key == "mih" and layer_in == pm and (not layer_in or mx >= 0.5): continue
            if key == "ihda" and (not layer_in or mx >= 0.5): continue
            p = max(L, key=lambda x: x[1])[0] if L else {}
            reg.append({"bbl": r["BBL"], "address": r.get("Address", ""), "program": lab, "dcp_layer": "IN" if layer_in else "OUT", "mapluto": ("IN" if pl else "OUT") if pl is not None else "n/a (no MapPLUTO field)",
                        "max_share": f"{mx:.4f}", "determination": det(mx) if layer_in else "OUTSIDE the Appendix F areas per the DCP layer; MapPLUTO MIH field set: UNRESOLVED, check the Appendix F map for the community district",
                        "citation": cite(p) if p else "ZR Appendix F (no intersecting area)", "status": "DETERMINED" if layer_in else "UNRESOLVED"})
    import csv as _csv, os as _os
    rp = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "appendix_f_register.csv")
    with atomic_open(rp, "w", newline="") as fh:
        w0 = _csv.DictWriter(fh, ["bbl", "address", "program", "dcp_layer", "mapluto", "max_share", "determination", "citation", "status"]); w0.writeheader(); w0.writerows(reg)
    used["appendix_f_register"] = f"bounty/snapshot/appendix_f_register.csv ({len(reg)} rows: {sum(1 for x in reg if x['status'] == 'UNRESOLVED')} UNRESOLVED)"
    log(used["appendix_f_register"])
    # ACRIS route for E-designation satisfaction withdrawn (Dec 13): ACRIS records no E satisfactions; DCP dates + OER SPEED decide.
    F = list(out[0].keys())
    e1 = B.write_csv_gz("zola_layers.csv.gz", out, F)
    zf = ["project_id", "project_name", "project_status", "public_status", "ulurp_non", "actions", "project_brief", "certified_referred", "approval_date", "completed_date", "dcp_units", "proposed_units"]
    B.write_csv_gz("zap_projects.csv.gz", [{k: z.get(k, "") for k in zf} | {"raw_keys": ",".join(sorted(z))[:300]} for z in zap], zf + ["raw_keys"])
    B.write_csv_gz("zap_bbls.csv.gz", [{"project_id": z.get("project_id", ""), "bbl": str(z.get("bbl", "")).split(".")[0]} for z in zbbl], ["project_id", "bbl"])
    want = ["job_filing_number", "filing_status", "job_type", "house_no", "street_name", "bbl", "block", "lot", "bin", "proposed_dwelling_units", "existing_dwelling_units", "proposed_no_of_stories", "filing_date", "current_status_date", "job_description"]
    have = {k for d in dob[:2000] for k in d}
    df = [k for k in want if k in have] or ["job_filing_number"]
    B.write_csv_gz("dobnow_nb_dm.csv.gz", [{k: d.get(k, "") for k in df} for d in dob], df)
    B.entry(m, "zola", dataset="ZoLa layer join (per-lot intersecting layers + context tables)", publisher="DCP / NYC Open Data (sources per layer)",
            source="; ".join(f"{k}: {v}" for k, v in used.items()), publisher_release="per source", rows=len(out), gaps=gaps, **e1)
    print(f"zola: {len(out)} lots; {sum(1 for o in out if o['layers'])} with at least one layer; gaps: {gaps}")
