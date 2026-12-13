"""ZoLa layer join (Muse spec relayed 2026-12-12). Imported by build.py as dataset "zola".
Fetches each ZoLa layer from its published source with alternates, joins per Bronx lot, and writes
zola_layers.csv.gz (per-lot intersecting layers, ZoLa display names, plus detail) and the context tables
zap_projects.csv.gz, zap_bbls.csv.gz, dobnow_nb_dm.csv.gz, edes_detail.csv.gz. Any source that cannot be
reached after its alternates is carried as a named GAP in the manifest entry, never silently dropped."""
import json, re

def run(B, m):
    get, SODA, FS, BX_ENV = B.get, B.SODA, B.FS, B.BX_ENV
    gaps, used = [], {}

    def soda_geo(ids):
        for ds in ids:
            for url in (f"{SODA}/resource/{ds}.geojson?$limit=200000", f"{SODA}/api/geospatial/{ds}?method=export&format=GeoJSON"):
                try:
                    gj = get(url, tries=3)
                    if gj.get("features"):
                        return gj["features"], url
                except Exception as e:
                    print(f"zola: {url} failed: {str(e)[:120]}")
        return None, None

    CARTO = "https://carto.nycplanningdigital.com/api/v2/sql"
    def carto_geo(table):
        if not table: return None, None
        q = (f"SELECT * FROM {table} WHERE ST_Intersects(the_geom, ST_MakeEnvelope({BX_ENV['xmin']},{BX_ENV['ymin']},{BX_ENV['xmax']},{BX_ENV['ymax']},4326))")
        try:
            gj = get(CARTO, {"q": q, "format": "GeoJSON"}, tries=3)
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
    idx = {}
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
                if not g.is_empty: gs.append(g); ps.append({k: v for k, v in (f.get("properties") or {}).items() if not str(k).startswith(":")})
            except Exception:
                pass
        idx[key] = (disp, STRtree(gs), gs, ps); used[key] = f"{src} ({len(gs)} polygons)"
        print(f"zola: {key} <- {src}: {len(gs)}")
    # special districts already in the snapshot (DCP nysp_sd): Special Coastal Risk Districts by name
    sd = []
    try:
        for it in B.read_json_gz("special_districts.json.gz"):
            nm = " ".join(str(it["properties"].get(k) or "") for k in ("SDNAME", "SDLBL"))
            if re.search(r"coastal risk", nm, re.I):
                sd.append((make_valid(shape({"type": "Polygon", "coordinates": it["rings"]})), nm.strip()))
        used["scrd"] = f"special_districts.json.gz (DCP nysp_sd): {len(sd)} Special Coastal Risk polygons in the Bronx extent"
    except Exception as e:
        gaps.append(f"Special Coastal Risk District: special_districts snapshot unreadable ({e})")
    # E-designation detail (hxm3-23vy)
    ed = {}
    try:
        rows = B.soda_all("hxm3-23vy", "borocode='2' OR borough='BX' OR bbl like '2%'")
    except Exception:
        try: rows = B.soda_all("hxm3-23vy", "1=1")
        except Exception as e: rows = []; gaps.append(f"E-designation detail hxm3-23vy unreachable ({str(e)[:80]})")
    for r in rows:
        b = str(r.get("bbl") or "").split(".")[0]
        if not b.startswith("2"): continue
        ed.setdefault(b, []).append(r)
    if rows: used["edes_detail"] = f"{SODA}/resource/hxm3-23vy ({len(rows)} rows read, {sum(len(v) for v in ed.values())} Bronx)"
    # ZAP projects and BBLs (pending / adopted actions), DOB NOW NB/DM filings
    zap, zbbl, dob = [], [], []
    try:
        zbbl = B.soda_all("2iga-a6mk", "starts_with(bbl,'2')")
        used["zap_bbl"] = f"{SODA}/resource/2iga-a6mk ({len(zbbl)} Bronx BBL rows)"
        zap = B.soda_all("hgx4-8ukb", "borough='Bronx'")
        used["zap"] = f"{SODA}/resource/hgx4-8ukb ({len(zap)} Bronx projects)"
    except Exception as e:
        gaps.append(f"ZAP hgx4-8ukb / 2iga-a6mk unreachable ({str(e)[:80]})")
    try:
        dob = B.soda_all("w9ak-ipjd", "borough='BRONX' AND job_type in('New Building','Full Demolition')")
        used["dobnow"] = f"{SODA}/resource/w9ak-ipjd ({len(dob)} Bronx NB/DM filings)"
    except Exception as e:
        gaps.append(f"DOB NOW filings w9ak-ipjd unreachable ({str(e)[:80]})")
    # per-lot join
    pluto = B.read_csv_gz("pluto.csv.gz"); geom = B.read_json_gz("lot_geom.json.gz")
    ctxp = {r["bbl"]: r for r in B.read_csv_gz("lot_context.csv.gz")}
    out = []
    for r in pluto:
        b = r["BBL"]; rings = geom.get(b) or []
        row = {"bbl": b, "layers": "", "mih_detail": "", "ihda_detail": "", "fresh_detail": "", "coastal": "", "scrd": "", "ldgma": "", "wap": "", "appj": "",
               "transit_zone": "", "appendix_i": "", "gtz": (ctxp.get(b) or {}).get("gtz", ""), "edes_geo": "", "edes_detail": "", "zfa": "ZFA not evaluated: no published dataset"}
        try:
            g = make_valid(shape({"type": "Polygon", "coordinates": rings})) if rings else None
        except Exception:
            g = None
        hits = []
        if g is not None and not g.is_empty:
            for key, (disp, tree, gs, ps) in idx.items():
                h = [ps[i] for i in tree.query(g) if gs[i].intersects(g)]   # ZoLa's rule: ST_Intersects(layer, MapPLUTO lot)
                if not h: continue
                if key != "transit": hits.append(disp)
                det = "; ".join(sorted({", ".join(f"{k}={v}" for k, v in p.items() if v not in (None, "") and not re.search(r"shape|objectid|globalid", k, re.I))[:160] for p in h}))
                col = {"mih": "mih_detail", "ihda": "ihda_detail", "fresh": "fresh_detail", "coastal": "coastal", "ldgma": "ldgma", "wap": "wap", "appj": "appj", "transit": "transit_zone", "appi": "appendix_i", "edes": "edes_geo"}[key]
                row[col] = det or "Y"
            for sg, nm in sd:
                if sg.intersects(g): hits.append("Special Coastal Risk District"); row["scrd"] = nm
        e = ed.get(b, [])
        if e or (r.get("EDesigNum") or "").strip() or row["edes_geo"]:
            hits.append("Environmental Designation")
            row["edes_detail"] = "; ".join(sorted({" ".join(str(x.get(k) or "") for k in ("enumber", "hazmat_code", "air_code", "noise_code", "description", "ceqr_num", "ulurp_num", "effective_date", "satisfaction_status", "satisfaction_date") if x.get(k)) for x in e}))[:600] or f"PLUTO EDesigNum {r.get('EDesigNum')} (hxm3-23vy detail not found for this BBL)"
        # ZoLa's own list order, from hand reads 2026-12-13 (Boone, Gerard, Revere, Westchester Ave, Park Ave). Transit Zone and GTZ are
        # standing fields, not list entries: ZoLa does not show them in INTERSECTING MAP LAYERS.
        order = ["Inclusionary Housing Zone", "FRESH Zone", "Coastal Zone", "Special Coastal Risk District", "Lower Density Growth Management Zone", "Mandatory Inclusionary Housing Area", "Waterfront Access Plan", "Appendix J Designated M District", "Environmental Designation", "Appendix I"]
        hits = list(dict.fromkeys(hits))
        row["layers"] = "; ".join(x for x in order if x in hits)
        out.append(row)
    F = list(out[0].keys())
    e1 = B.write_csv_gz("zola_layers.csv.gz", out, F)
    zf = ["project_id", "project_name", "project_status", "public_status", "ulurp_non", "actions", "project_brief", "certified_referred", "approval_date", "completed_date", "dcp_units", "proposed_units"]
    B.write_csv_gz("zap_projects.csv.gz", [{k: z.get(k, "") for k in zf} | {"raw_keys": ",".join(sorted(z))[:300]} for z in zap], zf + ["raw_keys"])
    B.write_csv_gz("zap_bbls.csv.gz", [{"project_id": z.get("project_id", ""), "bbl": str(z.get("bbl", "")).split(".")[0]} for z in zbbl], ["project_id", "bbl"])
    df = ["job_filing_number", "filing_status", "job_type", "house_no", "street_name", "block", "lot", "bin", "proposed_dwelling_units", "filing_date", "current_status_date"]
    B.write_csv_gz("dobnow_nb_dm.csv.gz", [{k: d.get(k, "") for k in df} for d in dob], df)
    B.entry(m, "zola", dataset="ZoLa layer join (per-lot intersecting layers + context tables)", publisher="DCP / NYC Open Data (sources per layer)",
            source="; ".join(f"{k}: {v}" for k, v in used.items()), publisher_release="per source", rows=len(out), gaps=gaps, **e1)
    print(f"zola: {len(out)} lots; {sum(1 for o in out if o['layers'])} with at least one layer; gaps: {gaps}")
