"""BOUNTY Bronx data layer (Job 1): bulk snapshots of official NYC / FEMA data, stored in the repo.

Every dataset lands in bounty/snapshot/bx/ as a gzipped file with a manifest entry
(dataset, publisher, source URL, publisher release / last-updated date, extracted time, row count, sha256).
The Envelope Engine and every BOUNTY tool read these files instead of calling city servers.

    python bounty/snapshot/build.py                 # every dataset that is due (see CADENCE)
    python bounty/snapshot/build.py pluto ztld      # named datasets, forced
    python bounty/snapshot/build.py context         # recompute the per-lot context table only

A dataset that fails is reported as FAILED in the manifest with the reason and the exit code is non-zero.
The previous good file is kept, and its age is printed: nothing is skipped silently.
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, hashlib, io, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bx")
ROOT = os.path.dirname(HERE)                        # bounty/
MANIFEST = os.path.join(HERE, "manifest.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; BountySnapshot/1.0; +https://github.com/Protrader1988/signal)"}
SODA = "https://data.cityofnewyork.us"
FS = "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services"
NFHL = "https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer"
BX_ENV = {"xmin": -73.935, "ymin": 40.784, "xmax": -73.747, "ymax": 40.918, "spatialReference": {"wkid": 4326}}
NOW = datetime.now(timezone.utc)

# days between refreshes; pluto/geom refresh when DCP publishes a new version (checked every run)
CADENCE = {"pluto": "release", "ztld": 30, "dob": 7, "acris": 7, "fema": 30, "dof": 30, "dcp_layers": 30, "context": "after inputs", "dec_remediation": 30, "dec_spills": 30, "hud_qct_dda": 30, "yimby": 7}


# ---------------------------------------------------------------- http
def get(url, params=None, data=None, tries=6, timeout=180):
    if params: url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    body = urllib.parse.urlencode(data).encode() if data else None
    last = None
    for i in range(tries):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(url, data=body, headers=UA), timeout=timeout).read()
            j = json.loads(raw)
            if isinstance(j, dict) and j.get("error"):
                raise RuntimeError(f"service error: {j['error']}")
            return j
        except Exception as e:
            last = e
            time.sleep(min(90, 4 * 2 ** i))
    raise RuntimeError(f"{url[:160]} failed after {tries} tries: {last}")

def soda_meta(ds):
    v = get(f"{SODA}/api/views/{ds}.json")
    return {"name": v.get("name"), "publisher": v.get("attribution"),
            "rows_updated": datetime.fromtimestamp(v.get("rowsUpdatedAt") or 0, timezone.utc).strftime("%Y-%m-%d"),
            "columns": [c["fieldName"] for c in v.get("columns", []) if not c["fieldName"].startswith(":")]}

def soda_all(ds, where, select=None, order=":id", page=50000):
    rows, off = [], 0
    while True:
        p = {"$where": where, "$limit": page, "$offset": off, "$order": order}
        if select: p["$select"] = select
        chunk = get(f"{SODA}/resource/{ds}.json", p)
        rows += chunk
        if len(chunk) < page: return rows
        off += page

def arcgis_all(layer_url, where="1=1", geometry=None, out_fields="*", geom=True, out_sr=4326, precision=6, order=None):
    meta = get(layer_url, {"f": "json"})
    n = int(meta.get("maxRecordCount") or 1000)
    oid = order or next((f["name"] for f in meta.get("fields", []) if f.get("type") == "esriFieldTypeOID"), "OBJECTID")
    feats, off = [], 0
    while True:
        p = {"where": where, "outFields": out_fields, "returnGeometry": "true" if geom else "false", "outSR": out_sr,
             "orderByFields": oid, "resultOffset": off, "resultRecordCount": n, "f": "json"}
        if geom: p["geometryPrecision"] = precision
        if geometry:
            p.update({"geometry": json.dumps(geometry), "geometryType": "esriGeometryEnvelope", "inSR": 4326,
                      "spatialRel": "esriSpatialRelIntersects"})
        j = get(layer_url + "/query", data=p)            # POST: long geometry strings
        fs = j.get("features") or []
        feats += fs
        if not fs or (len(fs) < n and not j.get("exceededTransferLimit")): break
        off += len(fs)
    return meta, feats


# ---------------------------------------------------------------- files + manifest
def load_manifest():
    try: return json.load(open(MANIFEST))
    except Exception: return {"about": "BOUNTY Bronx snapshot manifest. Staleness = days since extracted_utc; publisher_release is the source's own date.", "datasets": {}}

def save_manifest(m):
    m["updated_utc"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ")
    atomic_write(MANIFEST, json.dumps(m, indent=2, sort_keys=True)); open(MANIFEST, "a").write("\n")

def write_csv_gz(name, rows, fields):
    os.makedirs(OUT, exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for r in rows: w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in fields})
    return _write(name, buf.getvalue().encode())

def write_json_gz(name, obj):
    os.makedirs(OUT, exist_ok=True)
    return _write(name, json.dumps(obj, separators=(",", ":"), sort_keys=True).encode())

def _write(name, data):
    path = os.path.join(OUT, name)
    with atomic_open(path, "wb") as f:
        with gzip.GzipFile(fileobj=f, mode="wb", mtime=0) as g: g.write(data)   # mtime=0: identical data, identical bytes
    return {"file": f"bounty/snapshot/bx/{name}", "bytes": os.path.getsize(path), "sha256": hashlib.sha256(data).hexdigest()}

def read_csv_gz(name):
    with gzip.open(os.path.join(OUT, name), "rt", newline="") as f: return list(csv.DictReader(f))

def read_json_gz(name):
    with gzip.open(os.path.join(OUT, name), "rt") as f: return json.load(f)

def entry(m, key, **kw):
    if not kw.get("rows"):
        raise RuntimeError(f"{key}: 0 rows returned; refusing to record an empty dataset as OK")
    e = m["datasets"].get(key, {})
    e.update(kw); e["extracted_utc"] = NOW.strftime("%Y-%m-%dT%H:%M:%SZ"); e["status"] = "OK"; e.pop("error", None)
    m["datasets"][key] = e

def due(m, key):
    e = m["datasets"].get(key)
    if not e or e.get("status") != "OK": return True
    c = CADENCE.get(key)
    if not isinstance(c, int): return False
    age = NOW - datetime.strptime(e["extracted_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return age >= timedelta(days=c) - timedelta(hours=6)


# ---------------------------------------------------------------- datasets
def bbl_of(boro, block, lot):
    return f"{int(boro)}{int(block):05d}{int(lot):04d}"

def ds_pluto(m):
    """MapPLUTO, Bronx: every lot record + lot geometry, from DCP's MapPLUTO service (same release as NYC Open Data 64uk-42ks)."""
    meta, feats = arcgis_all(f"{FS}/MAPPLUTO/FeatureServer/0", where="Borough='BX'", out_fields="*")
    fields = [f["name"] for f in meta["fields"] if f["name"] not in ("OBJECTID", "Shape__Area", "Shape__Length")]
    rows, geom = [], {}
    for f in feats:
        a = f["attributes"]
        b = str(int(a["BBL"])) if a.get("BBL") else bbl_of(2, a["Block"], a["Lot"])
        a["BBL"] = b
        rows.append(a)
        if f.get("geometry"): geom[b] = f["geometry"]["rings"]
    rows.sort(key=lambda r: r["BBL"])
    versions = sorted({str(r.get("Version")) for r in rows if r.get("Version")})
    # cross-check against the NYC Open Data copy (64uk-42ks); a mismatch is printed, not hidden
    try:
        c = get(f"{SODA}/resource/64uk-42ks.json", {"$select": "count(*) as n, max(version) as v", "$where": "borough='BX'"})[0]
        xcheck = f"NYC Open Data 64uk-42ks: {c.get('n')} Bronx rows, version {c.get('v')}"
    except Exception as e:
        xcheck = f"NYC Open Data cross-check unavailable: {e}"
    e1 = write_csv_gz("pluto.csv.gz", rows, fields)
    e2 = write_json_gz("lot_geom.json.gz", geom)
    entry(m, "pluto", dataset="MapPLUTO (Bronx tax lots, all fields)", publisher="NYC Department of City Planning",
          source=f"{FS}/MAPPLUTO/FeatureServer/0", publisher_release=", ".join(versions), rows=len(rows), cross_check=xcheck, **e1)
    entry(m, "lot_geom", dataset="MapPLUTO lot polygons (Bronx), WGS84, 6 decimals", publisher="NYC Department of City Planning",
          source=f"{FS}/MAPPLUTO/FeatureServer/0", publisher_release=", ".join(versions), rows=len(geom), **e2)
    print(f"pluto: {len(rows)} lots, {len(geom)} polygons, version {versions}; {xcheck}")

def ds_ztld(m):
    md = soda_meta("fdkv-4t4z")
    rows = soda_all("fdkv-4t4z", "borough_code=2", order="bbl")
    for r in rows: r["bbl"] = str(int(float(r["bbl"])))
    e = write_csv_gz("ztld.csv.gz", rows, [c for c in md["columns"]])
    entry(m, "ztld", dataset=md["name"] + " (Bronx)", publisher=md["publisher"], source=f"{SODA}/resource/fdkv-4t4z",
          publisher_release=md["rows_updated"], rows=len(rows), **e)
    print(f"ztld: {len(rows)} rows (updated {md['rows_updated']})")

BOARD_EXCLUDE = {"finder_lowdensity.csv", "universe_exceptions.csv", "evaluated.csv"}   # evaluated.csv: Muse's intake log (Dec 15) spans every borough; its block/lot text is not Bronx
BOARD_MAX = 5000
def board_bbls():
    """Every Bronx BBL the pipeline touches: inbox CSVs, letters, deal board, on-market watch."""
    txt = ""
    for d in ("inbox", "data"):
        for fn in sorted(os.listdir(os.path.join(ROOT, d))):
            if fn == "finder_candidates.csv":       # only the top of the finder's ranking joins the watch (keeps ACRIS pulls small)
                rows = list(csv.DictReader(open(os.path.join(ROOT, d, fn), encoding="utf-8")))
                txt += " ".join(r["bbls"] for r in rows if r.get("band") in ("pipeline band", "listing") and int(r.get("rank") or 9e9) <= 300) + "\n"
            elif fn in BOARD_EXCLUDE or fn.startswith(("town_", "xt_")) or fn.endswith("_envelope.csv"):
                continue                                # analysis universes and town-stage outputs are not the board (Dec 15: they widened ACRIS 28x and ran Node out of memory)
            elif fn.endswith(".csv") or fn in ("nyc_deals.json", "onmarket_watch.json", "letters.json", "feasibility.json"):
                txt += open(os.path.join(ROOT, d, fn), encoding="utf-8", errors="ignore").read() + "\n"
    s = set(re.findall(r"(?<!\d)(2\d{9})(?:\.0+)?(?!\d)", txt))
    for blk, lot in re.findall(r"Block\s+(\d{1,5})\s+Lots?\s+(\d{1,4})", txt):   # "Block 3096 Lot 8" in Bronx rows
        s.add(bbl_of(2, blk, lot))
    for blk, a, b in re.findall(r"\b2(\d{5})(\d{4})-2\1(\d{4})\b", txt):          # 2029650225-2029650231 ranges
        for n in range(int(a), int(b) + 1): s.add(f"2{blk}{n:04d}")
    # Bronx rows that carry only an address (comps, listings, status ledger) resolve through the snapshot
    try:
        sys.path.insert(0, HERE)
        from lookup import Resolver
        R = Resolver()
        for fn in sorted(os.listdir(os.path.join(ROOT, "inbox"))):
            if not fn.endswith(".csv") or fn in BOARD_EXCLUDE: continue
            for r in csv.DictReader(open(os.path.join(ROOT, "inbox", fn), encoding="utf-8", errors="ignore")):
                if (r.get("town") or "").strip().lower() in ("bronx", "the bronx") or fn == "status.csv":
                    hit = R.resolve(r.get("address") or "")
                    if hit and hit.get("method") != "fuzzy": s.add(hit["bbl"])
    except FileNotFoundError:
        pass                                    # first build: no PLUTO snapshot yet
    out = sorted(x for x in s if re.match(r"^2\d{9}$", x) and 2260 <= int(x[1:6]) <= 5999)
    if len(out) > BOARD_MAX:                       # fail closed: a board this size is an input defect, not a watch list
        raise SystemExit(f"board_bbls: {len(out)} BBLs exceeds the {BOARD_MAX} ceiling; a data or inbox file has widened the board. Snapshot NOT taken.")
    import guard as _g   # the 5,000 cap is the first instance of the Dec 15 input-size rule: the board is also held to +/-25% of the last good run
    _g.check_derived("snapshot_build", "board_bbls", len(out), "lots")
    return out

DOB_BIS_COLS = ["job__", "doc__", "borough", "house__", "street_name", "block", "lot", "bin__", "job_type", "job_status", "job_status_descrp",
                "latest_action_date", "pre__filing_date", "approved", "fully_permitted", "signoff_date", "proposed_no_of_stories",
                "proposed_height", "proposed_dwelling_units", "proposed_zoning_sqft", "owner_s_business_name", "owner_s_first_name",
                "owner_s_last_name", "job_description"]
DOB_NOW_COLS = ["job_filing_number", "filing_status", "house_no", "street_name", "borough", "block", "lot", "bin", "job_type",
                "filing_date", "current_status_date", "first_permit_date", "proposed_no_of_stories", "proposed_height",
                "proposed_dwelling_units", "owner_s_business_name", "initial_cost"]

def ds_dob(m):
    """DOB job filings: NB / A1 / DM for every Bronx lot (BIS) + every DOB NOW Bronx filing + full BIS history for board BBLs."""
    board = set(board_bbls())
    bis_meta, now_meta = soda_meta("ic3t-wcy2"), soda_meta("w9ak-ipjd")
    bis_cols = [c for c in DOB_BIS_COLS if c in bis_meta["columns"]]
    now_cols = [c for c in DOB_NOW_COLS if c in now_meta["columns"]]
    bis = soda_all("ic3t-wcy2", "borough='BRONX' AND job_type in('NB','A1','DM')", select=",".join(bis_cols))
    blocks = sorted({b[1:6] for b in board})
    hist = []
    for i in range(0, len(blocks), 40):
        chunk = blocks[i:i + 40]
        vals = ",".join(f"'{b}','{int(b)}'" for b in chunk)
        hist += soda_all("ic3t-wcy2", f"borough='BRONX' AND block in({vals})", select=",".join(bis_cols))
    seen, rows = set(), []
    for r in bis + hist:
        try: r["bbl"] = bbl_of(2, r["block"], r["lot"])
        except Exception: continue
        if r.get("job_type") not in ("NB", "A1", "DM") and r["bbl"] not in board: continue
        k = (r.get("job__"), r.get("doc__"))
        if k in seen: continue
        seen.add(k); r["system"] = "BIS"; rows.append(r)
    groups = get(f"{SODA}/resource/w9ak-ipjd.json", {"$select": "borough, count(*) as n", "$group": "borough", "$limit": 100})
    bx_vals = [g["borough"] for g in groups if re.match(r"^(bronx|bx|2)$", str(g.get("borough", "")).strip(), re.I)]
    now_note = ""
    if bx_vals:
        now = soda_all("w9ak-ipjd", "borough in(" + ",".join(f"'{v}'" for v in bx_vals) + ")", select=",".join(now_cols))
    else:
        # publisher gap (Dec 2026): DOB NOW job filings on Open Data carry no Bronx rows. Use DOB NOW approved permits instead.
        pm = soda_meta("rbx6-tga4")
        keep = [c for c in ["job_filing_number", "work_permit", "filing_reason", "house_no", "street_name", "borough", "block", "lot", "bin",
                            "work_on_floor", "work_type", "permit_status", "job_description", "estimated_job_costs", "owner_business_name",
                            "owner_name", "issued_date", "approved_date", "expired_date", "tracking_number"] if c in pm["columns"]]
        now = soda_all("rbx6-tga4", "borough='Bronx'", select=",".join(keep))
        for r in now:
            r["job_type"] = r.get("work_type") or ""; r["filing_date"] = r.get("issued_date") or r.get("approved_date") or ""
            r["filing_status"] = r.get("permit_status") or ""; r["owner_s_business_name"] = r.get("owner_business_name") or r.get("owner_name") or ""
        now_note = (f"DOB NOW job filings (w9ak-ipjd) publish no Bronx rows (boroughs present: {[g.get('borough') for g in groups]}); "
                    f"DOB NOW approved permits (rbx6-tga4, updated {pm['rows_updated']}) used for the Bronx. The watcher is therefore "
                    "PERMITS-BASED for DOB NOW (a filing shows when a permit issues, not when it is filed). The new-filings feed is re-checked "
                    "for Bronx rows on every DOB refresh (weekly, so at least monthly); when Bronx rows appear it is used automatically.")
    if not now: raise RuntimeError("DOB NOW returned 0 Bronx rows")
    for r in now:
        try: r["bbl"] = bbl_of(2, r["block"], r["lot"])
        except Exception: continue
        r["system"] = "DOB NOW"; rows.append(r)
    rows.sort(key=lambda r: (r["bbl"], r.get("system"), r.get("job__") or r.get("job_filing_number") or ""))
    extra = ["work_permit", "work_type", "permit_status", "issued_date", "approved_date", "job_description", "estimated_job_costs"]
    e = write_csv_gz("dob_filings.csv.gz", rows, ["bbl", "system"] + DOB_BIS_COLS + [c for c in DOB_NOW_COLS if c not in DOB_BIS_COLS] + [c for c in extra if c not in DOB_BIS_COLS + DOB_NOW_COLS])
    entry(m, "dob", dataset="DOB job filings, Bronx (BIS NB/A1/DM all lots + full BIS history for board BBLs + all DOB NOW filings)",
          publisher="NYC Department of Buildings", source=f"{SODA}/resource/ic3t-wcy2 ; {SODA}/resource/w9ak-ipjd",
          publisher_release=f"BIS updated {bis_meta['rows_updated']}; DOB NOW updated {now_meta['rows_updated']}",
          rows=len(rows), board_bbls=len(board), note=now_note, **e)
    print(f"dob: {len(rows)} filings ({len(bis)} BIS NB/A1/DM, {len(hist)} BIS board-history rows, {len(now)} DOB NOW)")

def ds_acris(m):
    """ACRIS document index (legals, master, parties) for every board BBL."""
    board = board_bbls()
    lm, mm, pm = soda_meta("8h5j-fqxa"), soda_meta("bnx9-e6tj"), soda_meta("636b-3b5g")
    legals = []
    for i in range(0, len(board), 30):
        ors = " OR ".join(f"(block={int(b[1:6])} AND lot={int(b[6:])})" for b in board[i:i + 30])
        legals += soda_all("8h5j-fqxa", f"borough=2 AND ({ors})")
    for r in legals: r["bbl"] = bbl_of(2, r["block"], r["lot"])
    ids = sorted({r["document_id"] for r in legals})
    master, parties = [], []
    for i in range(0, len(ids), 150):
        inl = ",".join(f"'{d}'" for d in ids[i:i + 150])
        master += soda_all("bnx9-e6tj", f"document_id in({inl})")
        parties += soda_all("636b-3b5g", f"document_id in({inl})")
    good = max([r.get("good_through_date", "")[:10] for r in master] or [""])
    k = lambda r: (r.get("document_id"), r.get("bbl", ""), r.get("party_type", ""), r.get("name", ""))
    legals.sort(key=k); master.sort(key=k); parties.sort(key=k)
    e1 = write_csv_gz("acris_legals.csv.gz", legals, ["bbl"] + lm["columns"])
    e2 = write_csv_gz("acris_master.csv.gz", master, mm["columns"])
    e3 = write_csv_gz("acris_parties.csv.gz", parties, pm["columns"])
    base = dict(publisher="NYC Department of Finance (ACRIS)", board_bbls=len(board),
                publisher_release=f"ACRIS Open Data good through {good} (recordings after that date are not yet published)")
    entry(m, "acris_legals", dataset="ACRIS Real Property Legals (board BBLs)", source=f"{SODA}/resource/8h5j-fqxa", rows=len(legals), **base, **e1)
    entry(m, "acris_master", dataset="ACRIS Real Property Master (board BBLs)", source=f"{SODA}/resource/bnx9-e6tj", rows=len(master), **base, **e2)
    entry(m, "acris_parties", dataset="ACRIS Real Property Parties (board BBLs)", source=f"{SODA}/resource/636b-3b5g", rows=len(parties), **base, **e3)
    m["datasets"]["acris"] = {"status": "OK", "extracted_utc": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"), "note": "see acris_legals / acris_master / acris_parties"}
    print(f"acris: {len(board)} board BBLs, {len(legals)} legals, {len(master)} documents, {len(parties)} parties, good through {good}")

def ds_fema(m):
    """FEMA NFHL flood hazard zones and FIRM panels covering the Bronx."""
    _, zones = arcgis_all(f"{NFHL}/28", geometry=BX_ENV,
                          out_fields="FLD_AR_ID,DFIRM_ID,VERSION_ID,FLD_ZONE,ZONE_SUBTY,SFHA_TF,STATIC_BFE,SOURCE_CIT", precision=6)
    _, panels = arcgis_all(f"{NFHL}/3", geometry=BX_ENV, out_fields="DFIRM_ID,FIRM_PAN,PANEL,SUFFIX,PANEL_TYP,EFF_DATE", precision=6)
    feat = lambda f: {"type": "Feature", "properties": f["attributes"], "rings": f["geometry"]["rings"]}
    zones = sorted((feat(f) for f in zones if f.get("geometry")), key=lambda f: str(f["properties"].get("FLD_AR_ID")))
    panels = sorted((feat(f) for f in panels if f.get("geometry")), key=lambda f: str(f["properties"].get("FIRM_PAN")))
    for p in panels:
        d = p["properties"].get("EFF_DATE")
        if d: p["properties"]["EFF_DATE"] = datetime.fromtimestamp(d / 1000, timezone.utc).strftime("%Y-%m-%d")
    e1 = write_json_gz("fema_zones.json.gz", zones)
    e2 = write_json_gz("fema_panels.json.gz", panels)
    dfirm = sorted({f["properties"].get("DFIRM_ID") for f in zones})
    eff = sorted({p["properties"].get("EFF_DATE") for p in panels if p["properties"].get("EFF_DATE")})
    entry(m, "fema_zones", dataset="FEMA NFHL Flood Hazard Zones (Bronx extent)", publisher="FEMA", source=f"{NFHL}/28",
          publisher_release=f"DFIRM {', '.join(map(str, dfirm))}; panels effective {eff[0] if eff else '?'} to {eff[-1] if eff else '?'}", rows=len(zones), **e1)
    entry(m, "fema_panels", dataset="FEMA NFHL FIRM Panels (Bronx extent)", publisher="FEMA", source=f"{NFHL}/3",
          publisher_release=f"effective {eff[0] if eff else '?'} to {eff[-1] if eff else '?'}", rows=len(panels), **e2)
    m["datasets"]["fema"] = {"status": "OK", "extracted_utc": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"), "note": "see fema_zones / fema_panels"}
    print(f"fema: {len(zones)} zone polygons, {len(panels)} panels")

DOF_KEEP = ["parid", "boro", "block", "lot", "easement", "year", "period", "owner", "bldg_class", "curtaxclass", "curmktland", "curmkttot",
            "curactland", "curacttot", "curtxbtot", "finmkttot", "finacttot", "tenmkttot", "zoning", "land_area", "gross_sqft", "yrbuilt",
            "units", "housenum_lo", "housenum_hi", "street_name", "zip_code", "condo_number", "appt_date", "appt_boro", "appt_block", "appt_lot"]

def ds_dof(m):
    """DOF Property Valuation and Assessment, Bronx, latest roll year."""
    md = soda_meta("8y4t-faws")
    yr = get(f"{SODA}/resource/8y4t-faws.json", {"$select": "max(year) as y", "$where": "boro=2"})[0]["y"]
    cols = [c for c in DOF_KEEP if c in md["columns"]]
    rows = soda_all("8y4t-faws", f"boro=2 AND year='{yr}'", select=",".join(cols), order="parid")
    for r in rows:
        try: r["bbl"] = bbl_of(2, r["block"], r["lot"])
        except Exception: r["bbl"] = ""
    rows.sort(key=lambda r: (r["bbl"], r.get("period", ""), r.get("easement", "")))
    e = write_csv_gz("dof_valuation.csv.gz", rows, ["bbl"] + cols)
    entry(m, "dof", dataset=f"DOF Property Valuation and Assessment (Bronx, roll year {yr})", publisher=md["publisher"],
          source=f"{SODA}/resource/8y4t-faws", publisher_release=f"roll {yr}; updated {md['rows_updated']}", rows=len(rows), **e)
    print(f"dof: {len(rows)} rows, roll {yr}")

def ds_dec_remediation(m):
    """NYS DEC Environmental Remediation Sites (State Superfund, Brownfield Cleanup, Environmental Restoration, Voluntary Cleanup),
    NY Open Data c6ci-rzpg, Bronx rows, each resolved to a BBL by address where it resolves exactly (Job 11, BCP flags)."""
    NY = "https://data.ny.gov"
    v = get(f"{NY}/api/views/c6ci-rzpg.json")
    cols = [c["fieldName"] for c in v.get("columns", []) if not c["fieldName"].startswith(":")]
    county = next((c for c in cols if "county" in c.lower()), None)
    if not county: raise RuntimeError(f"dec_remediation: no county column in {cols}")
    rows, off = [], 0
    while True:
        chunk = get(f"{NY}/resource/c6ci-rzpg.json", {"$where": f"upper({county})='BRONX'", "$limit": 50000, "$offset": off, "$order": ":id"})
        rows += chunk
        if len(chunk) < 50000: break
        off += 50000
    addr_col = next((c for c in cols if "address" in c.lower()), None)
    try:
        sys.path.insert(0, HERE); from lookup import Resolver; R = Resolver()
    except Exception: R = None
    for r in rows:
        hit = R.resolve(r.get(addr_col) or "") if (R and addr_col) else None
        r["bbl"] = hit["bbl"] if hit and hit.get("method") in ("exact", "dof-range") else ""
        r["bbl_method"] = hit.get("method") if hit else "unresolved"
    e = write_csv_gz("dec_remediation.csv.gz", rows, ["bbl", "bbl_method"] + cols)
    entry(m, "dec_remediation", dataset="NYS DEC Environmental Remediation Sites (Bronx)", publisher=v.get("attribution") or "NYS DEC",
          source=f"{NY}/resource/c6ci-rzpg", publisher_release=f"updated {datetime.fromtimestamp(v.get('rowsUpdatedAt') or 0, timezone.utc).strftime('%Y-%m-%d')}",
          rows=len(rows), resolved=sum(1 for r in rows if r["bbl"]), **e)
    print(f"dec_remediation: {len(rows)} Bronx rows, {sum(1 for r in rows if r['bbl'])} resolved to a BBL")

def ds_dec_spills(m):
    """NYS DEC Spill Incidents, NY Open Data u44d-k5fk, Bronx rows, each resolved to a BBL by street_1 where it resolves exactly.
    Flags only: the engine never attaches a cost to a spill (costs are Nikko's fields or come from diligence)."""
    NY = "https://data.ny.gov"
    v = get(f"{NY}/api/views/u44d-k5fk.json")
    cols = [c["fieldName"] for c in v.get("columns", []) if not c["fieldName"].startswith(":")]
    rows, off = [], 0
    while True:
        chunk = get(f"{NY}/resource/u44d-k5fk.json", {"$where": "upper(county)='BRONX'", "$limit": 50000, "$offset": off, "$order": ":id"})
        rows += chunk
        if len(chunk) < 50000: break
        off += 50000
    try:
        sys.path.insert(0, HERE); from lookup import Resolver; R = Resolver()
    except Exception: R = None
    for r in rows:
        hit = R.resolve(r.get("street_1") or "") if R else None
        r["bbl"] = hit["bbl"] if hit and hit.get("method") in ("exact", "dof-range") else ""
        r["bbl_method"] = hit.get("method") if hit else "unresolved"
    e = write_csv_gz("dec_spills.csv.gz", rows, ["bbl", "bbl_method"] + cols)
    entry(m, "dec_spills", dataset="NYS DEC Spill Incidents (Bronx)", publisher=v.get("attribution") or "NYS DEC",
          source=f"{NY}/resource/u44d-k5fk", publisher_release=f"updated {datetime.fromtimestamp(v.get('rowsUpdatedAt') or 0, timezone.utc).strftime('%Y-%m-%d')}",
          rows=len(rows), resolved=sum(1 for r in rows if r["bbl"]), **e)
    print(f"dec_spills: {len(rows)} Bronx rows, {sum(1 for r in rows if r['bbl'])} resolved to a BBL")

HUD_QCT = "https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/QUALIFIED_CENSUS_TRACTS_2026/FeatureServer/0"
HUD_DDA = "https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/Difficult_Development_Areas_2026/FeatureServer/0"

def ds_hud_qct_dda(m):
    """HUD 2026 Qualified Census Tracts (2020 tracts) and Small DDAs (2020 ZCTAs), effective Jan 1, 2026, resolved per Bronx lot:
    QCT by PLUTO BCT2020 -> tract GEOID; DDA by the PLUTO lot point inside the HUD ZCTA polygon (HUD says use the ZCTA, not the USPS ZIP)."""
    from shapely.geometry import Polygon, Point
    from shapely.strtree import STRtree
    _, q = arcgis_all(HUD_QCT, where="STATE='36' AND COUNTY='005'", out_fields="GEOID,TRACT,NAME", geom=False)
    qct = {f["attributes"]["GEOID"] for f in q}
    _, d = arcgis_all(HUD_DDA, geometry=BX_ENV, out_fields="ZCTA5,DDA_CODE,DDA_NAME,DDA_TYPE", precision=6)
    polys, attrs = [], []
    for f in d:
        g = f.get("geometry") or {}
        for ring in g.get("rings", []):
            try: polys.append(Polygon(ring)); attrs.append(f["attributes"])
            except Exception: pass
    tree = STRtree(polys)
    rows = []
    for r in read_csv_gz("pluto.csv.gz"):
        bbl = str(r.get("BBL") or r.get("bbl") or "").split(".")[0]
        bct = str(r.get("BCT2020") or "").split(".")[0]
        geoid = ("36005" + bct[1:].zfill(6)) if bct else ""
        dda = ""
        try:
            pt = Point(float(r["Longitude"]), float(r["Latitude"]))
            for i in tree.query(pt):
                if polys[i].contains(pt): dda = attrs[i]["ZCTA5"]; break
        except Exception: pass
        rows.append({"bbl": bbl, "tract_geoid": geoid, "qct": "Y" if geoid in qct else ("N" if geoid else ""), "dda_zcta": dda, "dda": "Y" if dda else "N"})
    e = write_csv_gz("hud_qct_dda.csv.gz", rows, ["bbl", "tract_geoid", "qct", "dda_zcta", "dda"])
    entry(m, "hud_qct_dda", dataset="HUD 2026 Qualified Census Tracts and Small Difficult Development Areas (Bronx lots)", publisher="HUD PD&R",
          source=f"{HUD_QCT} ; {HUD_DDA}", publisher_release="2026 designations, effective 2026-01-01 (FR 2025-09-30)",
          rows=len(rows), qct_tracts=len(qct), dda_zctas=len({a["ZCTA5"] for a in attrs}), **e)
    print(f"hud_qct_dda: {len(qct)} Bronx QCTs, {len({a['ZCTA5'] for a in attrs})} DDA ZCTAs in the Bronx extent, {sum(1 for r in rows if r['qct']=='Y')} QCT lots, {sum(1 for r in rows if r['dda']=='Y')} DDA lots")

def ds_gtz(m):
    """DCP Greater Transit Zone (City of Yes, ZR §12-10): NYC Open Data vhqf-adkz. Used only for the QRS GTZ prong; never the parking transit zone."""
    md = soda_meta("vhqf-adkz")
    gj = None
    for url in (f"{SODA}/resource/vhqf-adkz.geojson?$limit=50000", f"{SODA}/api/geospatial/vhqf-adkz?method=export&format=GeoJSON"):
        try:
            gj = get(url); break
        except Exception as e:
            print(f"gtz: {url} failed: {e}")
    if not gj: raise RuntimeError("gtz: no GeoJSON export available")
    items = []
    for f in gj.get("features", []):
        g = f.get("geometry") or {}
        polys = [g["coordinates"]] if g.get("type") == "Polygon" else g.get("coordinates", []) if g.get("type") == "MultiPolygon" else []
        for p in polys:
            items.append({"properties": {k: v for k, v in (f.get("properties") or {}).items() if not str(k).startswith(":")}, "rings": p})
    e = write_json_gz("gtz.json.gz", items)
    entry(m, "gtz", dataset=md["name"], publisher=md["publisher"] or "NYC Department of City Planning", source=f"{SODA}/resource/vhqf-adkz",
          publisher_release=f"updated {md['rows_updated']}", rows=len(items), **e)
    print(f"gtz: {len(items)} polygons")

def ds_nys_roll(m):
    """NYS Tax & Finance assessment rolls (data.ny.gov 7vem-aaz7) for the Westchester expansion towns, plus ORPTS equalization rates
    (data.ny.gov e6pv-77bh). Acquisition basis for town briefs: assessed total / final equalization rate (PUBLISHED TERMS, derived)."""
    import csv as _c, gzip as _g
    NY = "https://data.ny.gov"
    here = os.path.dirname(os.path.abspath(__file__))
    only = [t for t in os.environ.get("ROLL_TOWNS", "").split(",") if t]
    TOWNS = [("white-plains", "White Plains", "551700"), ("mount-vernon", "Mt Vernon", "550800"), ("new-rochelle", "New Rochelle", "551000"),
             ("peekskill", "Peekskill", "551200"), ("port-chester", "Port Chester", None), ("yonkers", "Yonkers", "551800")]
    for town, muni, swis in TOWNS:
        if only and town not in only: continue
        if swis is None:   # village parcels are assessed by their town: find the SWIS by name (village first, then the Town of Rye)
            for nm in (muni, "Rye"):
                r0 = get(f"{NY}/resource/7vem-aaz7.json", {"$select": "swis_code,municipality_name", "$where": f"county_name='Westchester' and municipality_name='{nm}' and roll_year='2025'", "$limit": 1}, tries=2, timeout=300)
                if r0: swis = r0[0]["swis_code"]; muni = r0[0]["municipality_name"]; break
            if swis is None: print(f"nys_roll {town}: no SWIS found by name"); continue
        yr = get(f"{NY}/resource/7vem-aaz7.json", {"$select": "roll_year", "$where": f"swis_code='{swis}'", "$order": "roll_year DESC", "$limit": 1}, tries=3)[0]["roll_year"]
        rows, off = [], 0
        while True:
            b = get(f"{NY}/resource/7vem-aaz7.json", {"$where": f"swis_code='{swis}' and roll_year='{yr}'", "$limit": 50000, "$offset": off, "$order": ":id"}, tries=3)
            rows += b; off += 50000
            if len(b) < 50000: break
        fl = sorted({k for r in rows for k in r})
        os.makedirs(os.path.join(here, town), exist_ok=True)
        with _g.open(os.path.join(here, town, "roll.csv.gz"), "wt", newline="") as fh:
            w = _c.DictWriter(fh, fl); w.writeheader(); w.writerows(rows)
        entry(m, f"nys_roll_{town}", dataset="Property Assessment Data from Local Assessment Rolls", publisher="NYS Department of Taxation and Finance",
              source=f"{NY}/resource/7vem-aaz7 (SWIS {swis} {muni}, roll year {yr})", publisher_release=f"roll year {yr}", rows=len(rows))
        print(f"nys_roll {town}: roll {yr}, {len(rows)} parcels")
    eq = get(f"{NY}/resource/e6pv-77bh.json", {"$limit": 50000}, tries=3)
    eq = [r for r in eq if str(r.get("county_name", "")).strip().lower() == "westchester"]
    fl = sorted({k for r in eq for k in r})
    with atomic_open(os.path.join(here, "westchester_equalization.csv"), "w", newline="") as fh:
        w = _c.DictWriter(fh, fl); w.writeheader(); w.writerows(eq)
    entry(m, "westchester_equalization", dataset="Equalization Rates", publisher="NYS ORPTS", source=f"{NY}/resource/e6pv-77bh", rows=len(eq))
    print(f"equalization: {len(eq)} Westchester rows; columns {fl}")

def ds_yimby(m):
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location("yimby", os.path.join(os.path.dirname(os.path.abspath(__file__)), "yimby.py"))
    y = importlib.util.module_from_spec(spec); spec.loader.exec_module(y)
    y.run(sys.modules[__name__], m, days=int(os.environ.get("YIMBY_DAYS", "8")))

def ds_zola(m):
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location("zola_layers", os.path.join(os.path.dirname(os.path.abspath(__file__)), "zola_layers.py"))
    z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
    z.run(sys.modules[__name__], m)

def ds_dcp_layers(m):
    """DCP layers the engine needs offline: zoning districts, special districts, E-designations, street centerline widths."""
    out = {}
    for key, url, where, fields in [
        ("zoning_districts", f"{FS}/ZoningDistricts/FeatureServer/0", "1=1", "ZONEDIST"),
        ("special_districts", f"{FS}/nysp_sd/FeatureServer/0", "1=1", "SDNAME,SDLBL,SUBDIST,SUB_AREA_NM"),
        ("mih_areas", f"{FS}/nycmih/FeatureServer/0", "1=1", "ProjectNam,MIH_Option,Status,DateAdopte,ZR_ULURPno"),
        ("dcm_streets", f"{FS}/DCM_Street_Center_Line/FeatureServer/0", "Borough='Bronx'", "Street_NM,Streetwidth,Feat_Type,Feat_status,Build_Status,Paper_ST"),
    ]:
        lmeta, feats = arcgis_all(url, where=where, geometry=BX_ENV, out_fields=fields, precision=6)
        key_geom = "paths" if key == "dcm_streets" else "rings"
        items = [{"properties": f["attributes"], key_geom: f["geometry"][key_geom]} for f in feats if f.get("geometry") and f["geometry"].get(key_geom)]
        items.sort(key=lambda f: json.dumps(f["properties"], sort_keys=True) + json.dumps(f[key_geom][0][0]))
        e = write_json_gz(f"{key}.json.gz", items)
        edit = (lmeta.get("editingInfo") or {}).get("dataLastEditDate")
        rel = datetime.fromtimestamp(edit / 1000, timezone.utc).strftime("%Y-%m-%d") if edit else "not stated by service"
        extra = {"layer_vintage": rel}
        if key == "zoning_districts":
            extra["note"] = (f"LAYER VINTAGE {rel}: zoning-district polygons as last edited by DCP on this service. Split-lot portions use them only "
                             "for the districts MapPLUTO / ZTLD list; small area drift against older pipeline figures (e.g. 458 Southern 42,189 vs 42,120 SF) "
                             "is vintage, not error.")
        entry(m, key, dataset=f"DCP {lmeta.get('name')} (Bronx extent)", publisher="NYC Department of City Planning", source=url,
              publisher_release=f"service data last edited {rel}", rows=len(items), **extra, **e)
        out[key] = len(items)
    _, ed = arcgis_all(f"{FS}/nyedesignations/FeatureServer/0", where="BOROCODE=2", geom=False, out_fields="ENUMBER,CEQR_NUM,ULURP_NUM,BBL,DESCRIPTION")
    rows = sorted((f["attributes"] for f in ed), key=lambda r: (str(r.get("BBL")), str(r.get("ENUMBER"))))
    for r in rows: r["BBL"] = str(int(r["BBL"])) if r.get("BBL") else ""
    e = write_csv_gz("e_designations.csv.gz", rows, ["BBL", "ENUMBER", "CEQR_NUM", "ULURP_NUM", "DESCRIPTION"])
    entry(m, "e_designations", dataset="DCP (E) Designations (Bronx)", publisher="NYC Department of City Planning",
          source=f"{FS}/nyedesignations/FeatureServer/0", publisher_release="service current at extraction", rows=len(rows), **e)
    m["datasets"]["dcp_layers"] = {"status": "OK", "extracted_utc": NOW.strftime("%Y-%m-%dT%H:%M:%SZ"), "note": "zoning_districts, special_districts, mih_areas, dcm_streets, e_designations"}
    print("dcp layers:", out, "e-designations", len(rows))


# ---------------------------------------------------------------- per-lot context (derived; depends on the files above)
ABBR = {"AVENUE": "AVE", "STREET": "ST", "BOULEVARD": "BLVD", "PLACE": "PL", "ROAD": "RD", "PARKWAY": "PKWY", "PY": "PKWY", "PKY": "PKWY", "TERRACE": "TER",
        "COURT": "CT", "DRIVE": "DR", "LANE": "LN", "EXPRESSWAY": "EXPY", "SQUARE": "SQ", "EAST": "E", "WEST": "W", "NORTH": "N",
        "SOUTH": "S", "SAINT": "ST", "AV": "AVE", "CONCOURSE": "CONC", "HIGHWAY": "HWY"}
def norm_street(s):
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", r"\1", s)
    return " ".join(ABBR.get(t, t) for t in s.split())
def street_of(address):
    a = (address or "").upper().strip()
    mm = re.match(r"^[\d\-]+[A-Z]?\s+(.*)$", a)
    return norm_street(mm.group(1) if mm else a)
def width_ft(w):
    n = re.findall(r"\d+(?:\.\d+)?", str(w or ""))
    return max(float(x) for x in n) if n else None

CHURCH = re.compile(r"\bR\.? ?C\.? CH\b|\bCH OF\b|\bCH\.? OF\b|ROMAN CATH|\bR C CHURCH|\bPROT EPIS|\bEPIS CH|\bEV LUTH|\bLUTH CH|\bBAPT CH|\bMETH CH|"
                    r"CHURCH|CONGREGATION|PARISH|DIOCESE|ARCHDIOCESE|MINISTR|TABERNACLE|SYNAGOGUE|TEMPLE|MOSQUE|MASJID|ISLAMIC|"
                    r"BAPTIST|METHODIST|PENTECOST|EVANGEL|LUTHERAN|PRESBYTER|EPISCOPAL|CATHOLIC|ASSEMBLY OF GOD|KINGDOM HALL|"
                    r"JEHOVAH|CHRISTIAN CENTER|GOSPEL|APOSTOLIC|ADVENTIST|RELIGIOUS|BISHOP|RECTOR|WARDENS|YESHIVA|TORAH")

def ds_context(m):
    """One row per Bronx lot: split-lot portions, street widths, MIH, transit zone, special district, flood zone + panel,
    E-designation, church flag. Everything the engine needs offline."""
    from shapely.geometry import Polygon, MultiPolygon, LineString, shape
    from shapely.strtree import STRtree
    from shapely.ops import transform, unary_union
    from shapely.validation import make_valid
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 2263, always_xy=True).transform
    proj = lambda g: transform(tf, g)

    def poly(rings):
        try:
            polys, holes = [], []
            for r in rings:
                p = Polygon(r)
                (polys if p.exterior.is_ccw is False else holes).append(p)   # Esri: outer rings clockwise
            g = unary_union(polys) if polys else unary_union(holes)
            for h in holes:
                if polys: g = g.difference(h)
            return make_valid(proj(g)) if not g.is_empty else None
        except Exception:
            return None

    pluto = read_csv_gz("pluto.csv.gz")
    geom = read_json_gz("lot_geom.json.gz")
    lots = {}
    for r in pluto:
        g = poly(geom.get(r["BBL"], []))
        if g is not None and not g.is_empty: lots[r["BBL"]] = g

    def index(name, gkey):
        from shapely.geometry import MultiLineString
        gs, props = [], []
        for it in read_json_gz(f"{name}.json.gz"):
            g = proj(MultiLineString(it["paths"])) if gkey == "paths" else poly(it["rings"])
            if g is None or g.is_empty: continue
            gs.append(g); props.append(it["properties"])
        return STRtree(gs), gs, props

    zt, zg, zp = index("zoning_districts", "rings")
    st, sg, sp = index("dcm_streets", "paths")
    ft, fg, fp = index("fema_zones", "rings")
    pt, pg, pp = index("fema_panels", "rings")
    try:
        gt, gg, _ = index("gtz", "rings")
    except Exception:
        gt = None
    edes = {}
    for r in read_csv_gz("e_designations.csv.gz"): edes.setdefault(r["BBL"], []).append(r["ENUMBER"])

    out = []
    for r in pluto:
        b = r["BBL"]; g = lots.get(b)
        row = {"bbl": b, "address": r.get("Address"), "has_geometry": "Y" if g is not None else "N"}
        if g is not None:
            area = g.area
            row["gis_area_sf"] = round(area)
            # split-lot portions (zoning district polygons x lot polygon)
            parts = {}
            for i in zt.query(g):
                a = zg[i].intersection(g).area
                if a > 0: parts[zp[i]["ZONEDIST"]] = parts.get(zp[i]["ZONEDIST"], 0) + a
            parts = {k: v for k, v in parts.items() if v >= max(25, 0.01 * area)}
            row["portions"] = ";".join(f"{k}:{round(v)}" for k, v in sorted(parts.items(), key=lambda kv: -kv[1]))
            # streets: frontage street (name matches the lot address) and cross streets, mapped widths (DCM)
            want = street_of(r.get("Address"))
            front, cross = [], []
            for i in st.query(g.buffer(80)):
                w = width_ft(sp[i].get("Streetwidth"))
                if not w: continue
                d = sg[i].distance(g)
                if d > w / 2 + 15: continue
                (front if norm_street(sp[i].get("Street_NM")) == want else cross).append((w, sp[i].get("Street_NM")))
            row["front_street"] = front[0][1] if front else want
            row["front_width_ft"] = max(w for w, _ in front) if front else ""
            row["cross_street"] = max(cross)[1] if cross else ""
            row["cross_width_ft"] = max(cross)[0] if cross else ""
            # flood: zone at the lot's interior point, any SFHA touching the lot, FIRM panel
            ip = g.representative_point()
            zone, sfha = "", "N"
            for i in ft.query(g):
                if fg[i].intersects(g) and fp[i].get("SFHA_TF") == "T": sfha = "Y"
                if fg[i].contains(ip): zone = fp[i].get("FLD_ZONE") or zone
            row["flood_zone"] = zone; row["flood_sfha_on_lot"] = sfha
            pan = [pp[i] for i in pt.query(ip) if pg[i].contains(ip)]
            row["firm_panel"] = pan[0].get("FIRM_PAN") if pan else ""
            row["firm_panel_effective"] = pan[0].get("EFF_DATE") if pan else ""
            # Greater Transit Zone (DCP, vhqf-adkz): Y if the lot touches the zone, blank if the layer is absent
            row["gtz"] = ("Y" if any(gg[i].intersects(g) for i in gt.query(g)) else "N") if gt is not None else ""
        row["mih"] = ", ".join(f"Option {k}" for k in (1, 2, 3, 4)
                               if str(r.get(f"MIHOption{k}") or "").strip().lower() not in ("", "none", "null", "0", "n", "0.0"))
        row["transit_zone"] = r.get("TrnstZone") or ""
        row["special_district"] = ";".join(x for x in (r.get("SPDist1"), r.get("SPDist2"), r.get("SPDist3")) if x)
        row["e_designation"] = ";".join(sorted(set(edes.get(b, [])))) or (r.get("EDesigNum") or "")
        own = (r.get("OwnerName") or "").upper()
        row["pfirm15"] = "Y" if str(r.get("PFIRM15_FLAG") or "") in ("1", "1.0") else "N"
        row["church"] = "Y" if (str(r.get("BldgClass") or "").startswith("M") or CHURCH.search(own)) else "N"
        out.append(row)
    fields = ["bbl", "address", "has_geometry", "gis_area_sf", "portions", "front_street", "front_width_ft", "cross_street", "cross_width_ft",
              "mih", "transit_zone", "special_district", "e_designation", "flood_zone", "flood_sfha_on_lot", "firm_panel",
              "firm_panel_effective", "pfirm15", "church", "gtz"]
    e = write_csv_gz("lot_context.csv.gz", out, fields)
    inputs = {k: m["datasets"].get(k, {}).get("publisher_release") for k in ("pluto", "zoning_districts", "dcm_streets", "fema_zones", "fema_panels", "e_designations")}
    entry(m, "context", dataset="Per-lot context (derived): split portions, street widths, MIH, transit zone, flood zone/panel, (E), church flag",
          publisher="BOUNTY (derived from the snapshot files listed in inputs)", source="bounty/snapshot/build.py ds_context",
          publisher_release="derived", inputs=inputs, rows=len(out),
          lots_without_geometry=sum(1 for x in out if x["has_geometry"] == "N"), **e)
    print(f"context: {len(out)} lots ({sum(1 for x in out if x['has_geometry']=='N')} without geometry), "
          f"{sum(1 for x in out if ';' in (x.get('portions') or ''))} split, {sum(1 for x in out if x['church']=='Y')} church-flagged")


DATASETS = {"pluto": ds_pluto, "ztld": ds_ztld, "dcp_layers": ds_dcp_layers, "fema": ds_fema, "dof": ds_dof, "dob": ds_dob,
            "acris": ds_acris, "dec_remediation": ds_dec_remediation, "dec_spills": ds_dec_spills, "hud_qct_dda": ds_hud_qct_dda, "gtz": ds_gtz, "context": ds_context, "zola": ds_zola, "nys_roll": ds_nys_roll, "yimby": ds_yimby}

def pluto_release_changed(m):
    try:
        v = get(f"{FS}/MAPPLUTO/FeatureServer/0/query", {"where": "Borough='BX'", "outFields": "Version", "returnGeometry": "false",
                                                        "resultRecordCount": 1, "f": "json"})["features"][0]["attributes"]["Version"]
        return str(v) not in (m["datasets"].get("pluto", {}).get("publisher_release") or ""), v
    except Exception as e:
        return False, f"version check failed: {e}"

def main(argv):
    board_bbls()   # Dec 15: the board's size guards (5,000 cap, +/-25% of the last good run) run before any dataset is fetched or written
    m = load_manifest()
    forced = [a for a in argv if a in DATASETS]
    if forced: todo = forced
    else:
        todo = [k for k in DATASETS if k not in ("context", "pluto", "nys_roll") and due(m, k)]
        changed, v = pluto_release_changed(m)
        print(f"MapPLUTO live version {v}; snapshot {m['datasets'].get('pluto', {}).get('publisher_release')}")
        if changed or due(m, "pluto"): todo.insert(0, "pluto")
        if any(k in todo for k in ("pluto", "dcp_layers", "fema")) or due(m, "context"): todo.append("context")
    print("datasets this run:", todo)
    failed = []
    for k in todo:
        t = time.time()
        try:
            DATASETS[k](m)
        except Exception as e:
            failed.append(k)
            prev = m["datasets"].get(k, {})
            prev.update({"status": "FAILED", "error": str(e)[:400], "failed_utc": NOW.strftime("%Y-%m-%dT%H:%M:%SZ")})
            m["datasets"][k] = prev
            print(f"FAILED {k}: {e}  (previous good file kept; extracted {prev.get('extracted_utc', 'never')})")
        print(f"  {k}: {time.time() - t:.0f}s")
        save_manifest(m)
    # staleness report: printed every run
    print("\nSNAPSHOT STATUS")
    for k, e in sorted(m["datasets"].items()):
        if "extracted_utc" not in e: continue
        age = (NOW - datetime.strptime(e["extracted_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)).days
        print(f"  {k:18} {e.get('status','?'):7} extracted {e['extracted_utc'][:10]} ({age}d)  rows {e.get('rows','-')}  release: {e.get('publisher_release','-')}")
    if failed:
        print(f"\nFAILED: {', '.join(failed)}"); sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
