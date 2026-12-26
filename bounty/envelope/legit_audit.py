"""Legitimacy audit (Nikko's standing rule, Dec 13: "the whole system has to be legit not a front facing system that looks good but is bullshit").
Tests substance, not structure: every category the Finder shows is traced to its source rows; a seeded random sample of lots from every town is traced
UI -> brief -> finder row -> source dataset with each figure recomputed by code independent of the engine; every state label must point at a record.
Writes bounty/data/legitimacy_audit.md (defects by name, with counts) and prints PASS / FAIL lines. Runs on the rebuilt Finder data (build_ui.py first)."""
import csv, glob, gzip, json, math, os, random, re, subprocess, sys
from collections import Counter, defaultdict
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPO = os.path.join(R, "..")
subprocess.run([sys.executable, os.path.join(R, "ui", "build_ui.py")], check=True, capture_output=True)
sys.path.insert(0, os.path.join(R, "ui"))
from names_addr import norm_name, norm_addr
def P(*a): return os.path.join(R, *a)
def rd(p, **k): return list(csv.DictReader(gzip.open(p, "rt") if p.endswith(".gz") else open(p), **k))
D = json.load(open(P("ui", "out", "data.json")))
for _f in D.get("xshards", []):
    _a = json.load(open(P("ui", "out", _f)))
    D["lots"] += [{k: (_a["tab"][v["$"]] if isinstance(v, dict) and "$" in v else v) for k, v in l.items()} for l in _a["lots"]]
L = D["lots"]
DEF = defaultdict(list)            # defect name -> list of instances
CHK = []                           # (ok, line)
def ok(c, m): CHK.append((c, m)); print(f"{'PASS' if c else 'FAIL'}  {m}")
def defect(name, inst): DEF[name].append(inst)
TOWNS = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "yonkers": "Yonkers", "peekskill": "Peekskill", "port-chester": "Port Chester"}
DIV = 795
# ---------------- A. every category non-empty against its source ----------------
FR = {t: rd(P("data", f"town_finder_{t}.csv")) for t in TOWNS}
for t, rows in FR.items():
    ui = [l for l in L if l["tk"] == t]
    if len(ui) != len(rows) or not rows: defect("A1 town lot count differs from its finder file", f"{t}: UI {len(ui)} vs finder {len(rows)}")
    for r in rows:
        if not os.path.exists(P("data", "town_briefs", t, r["printkey"].replace("/", "_") + ".md")): defect("A1 finder row without its brief file", f"{t} {r['printkey']}")
ok(not DEF["A1 town lot count differs from its finder file"] and not DEF["A1 finder row without its brief file"], "LA1 lots: every town's Finder count equals its finder file, and every finder row has its brief (" + ", ".join(f"{TOWNS[t]} {len(r)}" for t, r in FR.items()) + ")")
# developers: the index must hold real records for the best-known names, each re-found in its source file
names = json.load(open(P("ui", "out", "dev_names.json"))); SRC = names["src"]
recs = []
for f in sorted(glob.glob(P("ui", "out", "dev_r*.json"))): recs += json.load(open(f))
NN = [norm_name(x) for x in names["names"]]
dob = None; acris = None; pluto = None
def src_has(r):
    global dob, acris, pluto
    s = SRC[r[1]]; nm = NN[r[0]]
    if s.startswith("DOB filing"):
        if dob is None:
            dob = defaultdict(set)
            for x in rd(P("snapshot", "bx", "dob_filings.csv.gz")):
                for n in (x.get("owner_s_business_name"), f"{x.get('owner_s_first_name') or ''} {x.get('owner_s_last_name') or ''}"):
                    if (n or "").strip(): dob[norm_name(n)].add((x.get("bbl") or "").split(".")[0])
        return r[2] in dob.get(nm, ())
    if s.startswith("ACRIS"):
        if acris is None:
            acris = defaultdict(set)
            for x in rd(P("snapshot", "bx", "acris_parties.csv.gz")): acris[norm_name(x["name"])].add(x["document_id"])
        doc = re.search(r"doc (\S+)$", r[5]); return bool(doc) and doc.group(1) in acris.get(nm, ())
    if s.startswith("Owner of record (MapPLUTO"):
        if pluto is None: pluto = {str(x["BBL"]).split(".")[0]: norm_name(x["OwnerName"]) for x in rd(P("snapshot", "bx", "pluto.csv.gz"))}
        return pluto.get(r[2]) == nm
    m = re.search(r"roll, (.+)\)$", s)
    if m:
        t = [k for k, v in TOWNS.items() if v == m.group(1)][0]
        for x in rd(P("snapshot", t, "roll.csv.gz")):
            if x["print_key_code"].strip() == r[2]: return norm_name(f"{x.get('primary_owner_first_name') or ''} {x.get('primary_owner_last_name') or ''}") == nm
        return False
    if s.startswith("Sub / team extraction wave 2"):   # checked first (Dec 26 fix: the generic prefix below also matches "wave 2" and looked in the Dec 12 files); Dec 18 second wave: re-found in the committed CI pull by name and job
        return any(nm in (norm_name(x.get("permittee")), norm_name(x.get("permittee_business"))) and x.get("job_number") == r[2] for x in rd(P("data", "sub_extraction_wave2", "permit_issuance_team.csv")))
    if s.startswith("Sub / team extraction"):
        ex = P("inbox", "sub-extraction-2026-12-12")
        return any(norm_name(x.get("owner_entity")) == nm and x.get("job_number") == r[2] for x in rd(os.path.join(ex, "projects.csv"))) or any(norm_name(x.get("firm_or_person_name")) == nm and x.get("job_number") == r[2] for x in rd(os.path.join(ex, "team.csv")))
    if s.startswith("RROKU trade footprint"):
        return any(nm in (norm_name(x.get("permittee")), norm_name(x.get("permittee_business")), norm_name(x.get("owner_as_recorded"))) and x.get("job_number") == r[2] for x in rd(P("data", "sub_extraction_wave2", "rroku_trade_footprint.csv")))
    if s.startswith("New York YIMBY"):
        return any(norm_name(x.get("developer_reported")) == nm or norm_name(x.get("architect_reported")) == nm for x in rd(P("snapshot", "yimby_leads.csv")))
    return False
KNOWN = ["LUMAJ", "TINAJ", "RROKU", "WESTORCHARD"]
kn_lines = []
for k in KNOWN:
    ix = {i for i, n in enumerate(NN) if k in n}; rr = [r for r in recs if r[0] in ix]
    by = Counter(SRC[r[1]] for r in rr)
    rnd = random.Random(f"legit-{k}"); samp = rnd.sample(rr, min(6, len(rr)))
    miss = [r for r in samp if not src_has(r)]
    for r in miss: defect("A2 developer-index record not found in its source file", f"{k}: {names['names'][r[0]]} · {SRC[r[1]]} · {r[2]}")
    if not rr: defect("A2 best-known name returns nothing", k)
    kn_lines.append(f"{k}: {len(ix)} names, {len(rr)} records ({'; '.join(f'{s} {n}' for s, n in by.most_common())}); {len(samp) - len(miss)} of {len(samp)} sampled records re-found in source")
ok(not DEF["A2 best-known name returns nothing"] and not DEF["A2 developer-index record not found in its source file"], "LA2 developers: the best-known names return their real records, sampled records re-found in the source files: " + " | ".join(kn_lines))
# prices: every acquisition shown traces to a recorded sale row with the same price and date
sales = defaultdict(list)
SW = {"551700": "white-plains", "550800": "mount-vernon", "551000": "new-rochelle", "551200": "peekskill", "554801": "port-chester", "551800": "yonkers"}
for x in rd(P("inbox", "orpts-sales-2026-12-13", "westchester_sales_2023_current_filtered.psv"), delimiter="|"):
    t = SW.get(x["swis"]); k = (x["vlg_print_key"] if t == "port-chester" and x["vlg_print_key"] else x["print_key"]).strip()
    if t: sales[(t, k)].append((float(x["sale_price"]), x["sale_date"], x["nbr_of_parcels"], x["condo_flag"]))
asks = defaultdict(list)
for x in rd(P("inbox", "listings.csv")):
    try: asks[norm_addr(x["address"])].append((float(x["price"] or 0), x["date"]))
    except ValueError: pass
muse = {}
for line in open(P("inbox", "white-plains-inputs", "08-orpts-sales-web-comps.txt")):
    m = re.search(r"(\d{3}\.\d{2}-\d+-[\d.]+)\s+—\s+(?:class \d+\s+—\s+)?(\d{2}/\d{2}/\d{4})\s+—\s+\$([\d,]+)", line)
    if m and not re.search(r"part of parcel|P/O", line, re.I): muse.setdefault(m.group(1), []).append((float(m.group(3).replace(",", "")), f"{m.group(2)[6:]}-{m.group(2)[:2]}-{m.group(2)[3:5]}"))
priced = [l for l in L if l["tk"] in TOWNS and l["acq"] is not None]
for l in priced:
    dt = l["acqb"].replace("recorded sale ", "").replace("active ask ", "").replace("ask ", "")
    if l["acqb"].startswith("ask ") or l["acqb"].startswith("active ask "):
        if not any(a[0] == l["acq"] and a[1] == dt for a in asks.get(norm_addr(l["addr"]), [])): defect("A3 town ask not traceable to its listing row", f"{l['town']} {l['key']} {l['acq']} {dt}")
        if abs(l["acq"] / l["bsf"] - l["psf"]) > 0.06: defect("A3 $/BSF does not recompute", f"{l['town']} {l['key']}")
        continue
    hit = [s for s in sales.get((l["tk"], l["key"]), []) if s[0] == l["acq"] and s[1] == dt and s[2] in ("1", "") and s[3] in ("0", "", "N")] or [s for s in muse.get(l["key"], []) if s[0] == l["acq"] and s[1] == dt]
    if not hit: defect("A3 town price not traceable to a recorded sale row", f"{l['town']} {l['key']} {l['acq']} {dt}")
    if abs(l["acq"] / l["bsf"] - l["psf"]) > 0.06: defect("A3 $/BSF does not recompute", f"{l['town']} {l['key']}")
ok(priced and not DEF["A3 town price not traceable to a recorded sale row"] and not DEF["A3 $/BSF does not recompute"], f"LA3 prices: all {len(priced)} town acquisitions trace to their market source, a recorded arm's-length whole-parcel sale row or a listing ask (same price and date: {sum(1 for l in priced if l['acqb'].startswith('ask '))} asks), and their $/BSF recomputes")
bx = [l for l in L if l["tk"] == "bronx"]
pb = Counter(re.sub(r"\s.*", "", (l["acqb"] or "none")) for l in bx)
circ = [l for l in bx if (l["acqb"] or "").startswith(("off-market ceiling", "NO ACTUAL PRICE (economics"))]
for l in circ: defect("A4 Bronx verdict priced at its own offer figure (no actual price, so the band passes by construction)", f"{l['key']} {l['addr']} {l['rec']}")
for l in bx:
    if (l["acqb"] or "").startswith("letter"): defect("A4 Bronx verdict priced at Nikko's own offer-letter figure (an offer, not a recorded sale or an ask)", f"{l['key']} {l['addr']} {l['rec']}")
nap = [l for l in bx if l.get("rec") == "NO ACTUAL PRICE"]
bad_nap = [l for l in nap if l["acq"] is not None or l["psf"] is not None or l["screen"] != "NO ACTUAL PRICE (ceiling and opening-offer math only)"]
letter_basis = [l for l in bx if (l["acqb"] or "").startswith("letter")]
ok(not circ and not letter_basis and not bad_nap, f"LA4 Bronx verdicts rest only on market prices (Nikko's ruling, Dec 13): price bases {dict(pb)}; verdicts on the lot's own ceiling {len(circ)}, on an offer letter {len(letter_basis)}; {len(nap)} lots NO ACTUAL PRICE with ceiling and opening-offer math only, no band, no price")
# gates: every READ points at a logged session; every NOT READ has none
LOG = json.load(open(P("rules", "live_map_reads.json")))["reads"]
for l in bx:
    keys = l["key"].split("+")
    if (l.get("gate") or "").startswith("READ") and not all(k in LOG for k in keys): defect("A5 READ label without a logged live map session", l["key"])
    if l.get("gate") == "NOT READ" and all(k in LOG for k in keys): defect("A5 NOT READ label on a lot with a logged session", l["key"])
ok(not DEF["A5 READ label without a logged live map session"] and not DEF["A5 NOT READ label on a lot with a logged session"], f"LA5 gates: {sum(1 for l in bx if (l.get('gate') or '').startswith('READ'))} READ labels each point at a logged session in live_map_reads.json; {sum(1 for l in bx if l.get('gate') == 'NOT READ')} NOT READ have none")
# towns: every district shown is one the town's own code ledger reads and cites
LED = {t: set(json.load(open(P("rules", "expansion", "towns", f"{t}_pack.json")))["district_ledger"]["read_and_cited"]) for t in ("new-rochelle", "peekskill", "port-chester")}
LED["yonkers"] = set(json.load(open(P("rules", "yonkers_draft.json")))["district_ledger"]["read_and_cited"])
LED["white-plains"] = set(json.load(open(P("rules", "expansion", "towns", "white-plains_envelope.json")))["districts"])
LED["mount-vernon"] = {"RMF-10", "RMF-15", "TOD-1", "DTOAD", "MX-1", "MVW-H", "MVW-H (NC)", "MVW-C", "MVW-T", "MVW-T (NC)"}
for l in L:
    if l["tk"] in LED and not (l["dist"] in LED[l["tk"]] or any(k.endswith(f"({l['dist']})") for k in LED[l["tk"]])): defect("A6 lot in a district its town's code ledger does not cite", f"{l['town']} {l['key']} {l['dist']}")
ok(not DEF["A6 lot in a district its town's code ledger does not cite"], "LA6 towns: every lot sits in a district its town's own code ledger reads and cites")
# ---------------- B. seeded random sample, traced end to end, figures recomputed independently ----------------
def shoelace(g):
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]; a = 0
    for p in polys:
        for j, ring in enumerate(p):
            s = abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1])) / 2); a += s if j == 0 else -s
    return a
SRCPAR = {"white-plains": {r["printkey"]: r for r in rd(P("snapshot", "white-plains", "parcels.csv"))},
          "new-rochelle": {r["printkey"]: r for r in rd(P("snapshot", "new-rochelle", "parcels.csv"))}, "peekskill": {r["printkey"]: r for r in rd(P("snapshot", "peekskill", "parcels.csv"))},
          "port-chester": {r["printkey"]: r for r in rd(P("snapshot", "port-chester", "parcels.csv"))}, "yonkers": {r["printkey"]: r for r in rd(P("snapshot", "yonkers", "parcels.csv"))}}
SRCDIST = {"white-plains": {k: v["zoningwp_current"] for k, v in SRCPAR["white-plains"].items()}, "yonkers": {k: v["district"] for k, v in SRCPAR["yonkers"].items()},
           "port-chester": {k: v["village_zoning_2025_03"] for k, v in SRCPAR["port-chester"].items()},
           "new-rochelle": {r["printkey"]: r["district"] for r in rd(P("snapshot", "new-rochelle", "parcels_derived.csv"))}, "peekskill": {r["printkey"]: r["district"] for r in rd(P("snapshot", "peekskill", "parcels_derived.csv"))}}
MVG = {f["properties"]["PRINTKEY"]: f for f in json.load(open(P("inbox", "mount-vernon-geography-2026-12-13", "mv_parcel_zoning.geojson")))["features"]}
MXW = {r["printkey"]: r for r in rd(P("inbox", "mount-vernon-geography-2026-12-13", "mx1-geometry-widths-2026-12-13.csv"))}
WPE = json.load(open(P("rules", "expansion", "towns", "white-plains_envelope.json")))["districts"]
FAR = {  # independent rule table from the verified ledgers (not imported from the engine)
 "yonkers": {"MG": (1.20, .40, 3, 10000, 1000), "M": (1.25, .40, 6, 0, 800), "A": (3.0, .40, 99, 0, 0), "B": (1.25, .40, 3, 0, 0), "BA": (3.0, .40, 99, 0, 0), "UR-MD": (99, .70, 5, 10000, 0)},
 "new-rochelle": {"RMF-0.5": (.5, .30, 3, 7000, 3500), "RMF-0.7": (.7, .35, 3, 7000, 0), "RMF-1.0": (1.0, .35, 7, 7000, 0), "RMF-1.3": (1.3, .40, 7, 7000, 0), "RMF-2.0": (2.0, .50, 14, 40000, 0),
                  "RMF-SC-4.0": (4.0, .50, 12, 20000, 250), "DMU": (4.0, 1.0, 20, 0, 0), "DMUR": (5.5, 1.0, 24, 0, 0), "NB-H": (4.0, .70, 7, 0, 0), "NA": (2.0, .70, -3, 0, 0), "NB": (.5, .50, -2, 0, 0), "NB-2.0": (2.0, 1.0, -3, 0, 0), "DB": (2.0, .90, -6, 0, 0)},
 "peekskill": {"R-4": (.6, .25, 3, 0, 5000), "R-6": (1.5, .25, 10, 20000, 2000)}}

# Dec 17 form-based massing, recomputed independently from the parcel shapes (Yonkers D-MX / UR-HD / L-MX; Port Chester CD): footprint x stories / 795
FBR = {"yonkers": {"D-MX": (10, None, 6, 0), "UR-HD": (20, None, 6, 0), "L-MX": (0, .70, 6, 0)},
       "port-chester": {"CD-4": (7, .70, 3, 15), "CD-4MU": (3, .80, 3, 15), "CD-5": (0, None, 6, 0), "CD-5W": (12, .80, 4, 0), "CD-5T": (0, None, 9, 0), "CD-6": (0, None, 12, 0), "CD-6T": (0, None, 15, 0)}}
_FBG = {}
def fb_geom(t, k):
    if t not in _FBG:
        from shapely.geometry import shape
        from shapely.ops import transform
        from pyproj import Transformer
        tr = Transformer.from_crs(4326, 2263, always_xy=True).transform
        _FBG[t] = {f["properties"]["printkey"]: transform(tr, shape(f["geometry"])) for f in json.load(open(P("snapshot", f"{t}-geom", "layers", "parcels_geometry.geojson")))["features"]}
    return _FBG[t].get(k)
def fb_recompute(t, k, d, lot):
    yard, cov, st, deep = FBR[t][d]; g = fb_geom(t, k)
    if g is None: return None, None
    fp = g.area if not yard else max(0.0, g.buffer(-yard).area)
    if deep:
        c = list(g.minimum_rotated_rectangle.exterior.coords); a, b = math.dist(c[0], c[1]), math.dist(c[1], c[2])
        if max(a, b) > 120: fp = max(0.0, fp - (deep - yard) * min(a, b))
    if cov is not None and cov < 1.0: fp = min(fp, cov * lot)
    bsf = fp * st
    if t == "yonkers" and d in ("D-MX", "UR-HD"):
        global _MB
        if "_MB" not in globals(): _MB = {r["printkey"]: int(r["mapb_ft"]) for r in csv.DictReader(open(P("snapshot", "yonkers", "mapb_heights_tmp0811.csv")))}
        h = _MB.get(k, 66)
        if h in (100, 120, 150, 200): bsf += min(12000.0, fp) * ((1 + (h - 12) // 10) - st)
    if t == "yonkers" and d == "L-MX":   # Map G total heights (§43-238B): 35 ft = 3 stories, 55 ft = 5, 90 ft = the 6-story base plus one tower to 8 stories
        global _MG
        if "_MG" not in globals(): _MG = {r["printkey"]: r["mapg_ft"] for r in csv.DictReader(open(P("snapshot", "yonkers", "mapg_heights.csv")))}
        h = int(_MG.get(k) or 65); s2 = {35: 3, 55: 5}.get(h, st)
        bsf = fp * s2
        if h == 90: bsf += min(12000.0, fp) * 2
    return math.floor(bsf / DIV), bsf
def recompute(l):
    t, k = l["tk"], l["key"]
    if t == "mount-vernon":
        f = MVG.get(k); lot = shoelace(f["geometry"]) if f else None; dist = f["properties"]["district_final"] if f else None
        if l["dist"] == "MX-1" and k in MXW: return lot, dist, int(float(MXW[k]["units_795"])), int(float(MXW[k]["res_gsf"]))
        d = l["dist"]
        if lot is None: return lot, dist, None, None
        if d == "RMF-10":
            u = math.floor(lot / 1200); cap = 0.40 * lot * 3
            if u * DIV > cap: u = math.floor(cap / DIV)
            return lot, dist, u, cap   # Dec 20 ruling (a): density limits units only; BSF is the 40% x 3 stories envelope
        if d == "RMF-15":
            u = 2 + math.floor((lot - 4500) / 660); cap = 0.40 * lot * 7
            if u * DIV > cap: u = math.floor(cap / DIV)
            return lot, dist, u, cap   # Dec 20 ruling (a)
        if d == "TOD-1": return lot, dist, math.floor(8.0 * lot / DIV), 8.0 * lot
        if d == "DTOAD": return lot, dist, math.floor(7.5 * lot / DIV), 7.5 * lot
        if d.startswith("MVW"):      # §267-19B(4)-(5) as read on eCode360: (min lot, min width, coverage, stories, non-residential stories, open space SF/unit)
            from shapely.geometry import shape
            c = list(shape(f["geometry"]).minimum_rotated_rectangle.exterior.coords); w = min(math.dist(c[0], c[1]), math.dist(c[1], c[2]))
            forms = {"mixed": (5000, 50, .60, 5, 1, 200), "mfa": (7500, 75, .60, 6, 0, 200), "tower": (15000, 100, .85, 15, 1, 130)}
            perm = {"MVW-H": ("mixed", "tower"), "MVW-H (NC)": ("mfa", "tower"), "MVW-C": ("mixed",), "MVW-T": ("mfa",), "MVW-T (NC)": ("mfa", "tower")}[d]
            best = 0
            for fm in perm:
                ml, mw, cov, st, nr, os_ = forms[fm]
                if lot < ml or w < mw: continue
                res = st - nr; best_f = 0
                for F in [cov * lot * i / 2000 for i in range(1, 2001)]:     # brute force over footprints: the most units meeting both caps
                    best_f = max(best_f, min(math.floor(F * res / DIV), math.floor((lot - F) / os_)))
                best = max(best, best_f)
            return lot, dist, best or None, (best * DIV) if best else None
        return lot, dist, None, None
    p = SRCPAR[t].get(k); lot = float(p["lot_sf"]) if p else None; dist = SRCDIST[t].get(k)
    if t in FBR and lot and l["dist"] in FBR[t]:
        u, bsf = fb_recompute(t, k, l["dist"], lot); return lot, dist, u, bsf
    if t == "white-plains" and lot:
        d = WPE.get(l["dist"], {})
        if "sf_per_du" in d:
            u = math.floor(lot / d["sf_per_du"]); cap = d["coverage"] * lot * d["stories"] if d.get("stories") else None
            if cap and cap < u * DIV: u = math.floor(cap / DIV)
            return lot, dist, u, (cap if cap else u * DIV)   # Dec 20 ruling (a): BSF is the coverage x stories envelope; units x 795 only where none exists (labeled design)
        if "far" in d: return lot, dist, math.floor(d["far"] * lot / DIV), d["far"] * lot
    if t in FAR and lot and l["dist"] in FAR[t]:
        far, cov, st, mn, per = FAR[t][l["dist"]]
        if l["dist"] == "R-5": return lot, dist, None, None
        bsf = min(far * lot, cov * lot * (abs(st) - 1 if st < 0 else st)); u = math.floor(bsf / DIV)
        if per: u2 = math.floor(lot / per); u = min(u, u2)   # Dec 20 ruling (a): density limits units only
        return lot, dist, u, bsf
    if t == "port-chester" and lot: return lot, dist, math.floor(0.81 * lot / DIV), 0.81 * lot
    return lot, dist, None, None
def brief_vals(path):
    tx = open(path).read()   # Dec 18 units line: lawful-rule or design-scenario form
    u = re.search(r"- (\d+) units[;:,][^\n]*?; ([\d,]+) SF buildable", tx); c = re.search(r"- Ceiling \(max\): \$([\d,]+) \([\d,]+ lawful BSF x \$125\), with the standard ceiling \$([\d,]+) ", tx)
    a = re.search(r"(?:Acquisition \(actual\)|- Active ask): \$([\d,]+)", tx); st = "LIVE" if "**LIVE:" in tx else "HELD" if "**HELD" in tx else "?"
    return (int(u.group(1)) if u else None, int(u.group(2).replace(",", "")) if u else None, (int(c.group(1).replace(",", "")), int(c.group(2).replace(",", ""))) if c else None, float(a.group(1).replace(",", "")) if a else None, st)
rnd = random.Random(20261213); traced = 0; recomputed = 0
SAMPLE = []
for t in TOWNS:
    ls = [l for l in L if l["tk"] == t]; SAMPLE += rnd.sample(ls, min(12, len(ls)))
for l in SAMPLE:
    t, k = l["tk"], l["key"]; traced += 1
    fr = next(r for r in FR[t] if r["printkey"] == k)
    bu, bb, bc, ba, bst = brief_vals(P("data", "town_briefs", t, k.replace("/", "_") + ".md"))
    if (l["units"], l["bsf"]) != (int(fr["units"]), int(fr["bsf"])) or (bu, bb) != (l["units"], l["bsf"]): defect("B1 UI / brief / finder figures disagree", f"{l['town']} {k}: UI {l['units']}/{l['bsf']} brief {bu}/{bb} finder {fr['units']}/{fr['bsf']}")
    if bc is None or abs(bc[0] - l["bsf"] * 125) > 1 or abs(bc[1] - l["bsf"] * 120) > 1 or l.get("c125") != bc[0] or l.get("c120") != bc[1] or abs((l.get("olo") or 0) - l["bsf"] * 80) > 1 or abs((l.get("ohi") or 0) - l["bsf"] * 100) > 1: defect("B1 two-lines ceilings / opening offer do not recompute (BSF x $125 max, x $120 standard, x $80-$100 opening) or differ between brief and Finder", f"{l['town']} {k}")
    if l["acq"] is not None and l.get("band") != ("OFFERABLE" if l["acq"] / l["bsf"] <= 125 else "IN-SCREEN" if l["acq"] / l["bsf"] <= 150 else "OVER-SCREEN"): defect("B1 band does not recompute from the ask ($125 / $150 lines)", f"{l['town']} {k}")
    if (ba or None) != (l["acq"] or None): defect("B1 brief acquisition differs from the Finder", f"{l['town']} {k}")
    if not l["status"].startswith(bst): defect("B1 brief release banner differs from the finder status", f"{l['town']} {k}")
    lot, dist, u, bsf = recompute(l)
    if lot is None: defect("B2 sampled lot not found in its source parcel layer", f"{l['town']} {k}")
    elif abs(lot - l["lot"]) > max(2, 0.002 * lot): defect("B2 lot area does not recompute from the source parcel", f"{l['town']} {k}: source {lot:.0f} vs {l['lot']}")
    if dist is not None and (dist or "").strip() != l["dist"]: defect("B2 district does not match the source layer", f"{l['town']} {k}: source {dist} vs {l['dist']}")
    if u is not None:
        recomputed += 1
        if u != l["units"] or abs(bsf - l["bsf"]) > 1: defect("B3 units / BSF do not recompute from the code rule", f"{l['town']} {k} {l['dist']}: recomputed {u} / {bsf:.0f} vs {l['units']} / {l['bsf']}")
ok(not any(n.startswith("B") for n in DEF), f"LB sample traced end to end: {traced} lots ({', '.join(f'{TOWNS[t]} {sum(1 for l in SAMPLE if l[chr(116)+chr(107)] == t)}' for t in TOWNS)}); UI = brief = finder row; lot area and district re-read from the source layer; units and BSF recomputed independently on {recomputed} (the rest have no independent recompute: Peekskill R-5, whose land-per-unit is net of unmeasured rock and slope deductions)")
# ---------------- C. every state label points at the record that proves it ----------------
REL = json.load(open(P("rules", "expansion", "towns", "town_release.json")))
for l in L:
    if l["tk"] in TOWNS and l["status"].startswith("LIVE") and not REL.get(l["tk"], {}).get("released"): defect("C1 LIVE label without a release record", f"{l['town']} {l['key']}")
    if l["tk"] in TOWNS and l["status"].startswith("HELD") and REL.get(l["tk"], {}).get("released") and not REL[l["tk"]].get("held_districts") and not REL[l["tk"]].get("schema_conversion", {}).get("held") and not (REL[l["tk"]].get("form_based", {}).get("held") and l["dist"] in REL[l["tk"]]["form_based"].get("districts", [])): defect("C1 HELD label on a released town", f"{l['town']} {l['key']}")
slug_of = lambda f: f.replace("_pack.json", "")
packs = {"White Plains": "white-plains_pack.json", "Port Chester": "port-chester_pack.json", "Peekskill": "peekskill_pack.json", "New Rochelle": "new-rochelle_pack.json", "Mount Vernon": "mount-vernon_pack.json"}
INBOX = os.listdir(P("inbox"))
for town, f in packs.items():
    st = json.load(open(P("rules", "expansion", "towns", f)))["status"]
    if re.search(r"awaiting Muse verification", st, re.I) and REL.get(slug_of(f), {}).get("released"):
        defect("C2 town released while its pack status still reads 'awaiting Muse verification'", town); continue
    if not re.search(r"verif", st, re.I): continue
    h = re.search(r"\bat ([0-9a-f]{7,})|commit ([0-9a-f]{7,})", st)
    rec = h and subprocess.run(["git", "-C", REPO, "cat-file", "-e", h.group(1) or h.group(2)], capture_output=True).returncode == 0
    slug = f.replace("_pack.json", "")
    files = [x for x in INBOX if x.startswith(slug) and re.search(r"verif", " ".join(os.listdir(P("inbox", x))) if os.path.isdir(P("inbox", x)) else x, re.I)]
    vr = open(P("rules", "expansion", "towns", "verification_records.md")).read() if os.path.exists(P("rules", "expansion", "towns", "verification_records.md")) else ""
    if re.search(rf"## {re.escape(town)} — verified by Muse", vr): rec = True
    if not rec and not files: defect("C2 VERIFIED label with no verification record in the repo (no commit hash, no verification file)", f"{town}: \"{re.search(r'[^.;|]*verif[^.;|]*', st, re.I).group(0).strip()[:110]}\"")
yv = json.load(open(P("rules", "yonkers_draft.json")))["status"]; h = re.search(r"at ([0-9a-f]{7,})", yv)
if not (h and subprocess.run(["git", "-C", REPO, "cat-file", "-e", h.group(1)], capture_output=True).returncode == 0): defect("C2 VERIFIED label with no verification record in the repo (no commit hash, no verification file)", "Yonkers")
for x in rd(P("snapshot", "yimby_leads.csv")):
    if x["verification"].startswith("VERIFIED") and not (x["dob_filings"] or x["zap_projects"]): defect("C3 VERIFIED lead without DOB / ZAP evidence", x["link"])
ok(not any(n.startswith("C") for n in DEF), "LC every LIVE / HELD / READ / VERIFIED label points at its record (release record, read log, commit or verification file, DOB / ZAP evidence)")
# ---------------- M. Muse's first traces (Dec 13): each item dispositioned by name ----------------
wp = [l for l in L if l["tk"] == "white-plains"]; bxl = [l for l in L if l["tk"] == "bronx"]
m1 = sum(1 for l in wp if not l["env"] or not l["basis"])
ok(m1 == 0, f"LM-1 White Plains Envelope tab: governing rule and district basis present on {len(wp) - m1} of {len(wp)} lots (was empty on all 361: the builder read the wrong column)")
m2 = [sum(1 for l in bxl if not l.get("lot")), sum(1 for l in bxl if not l.get("cls") or l["cls"].startswith("MISSING")), sum(1 for l in bxl if l["dist"] in ("standard", "", None) or l["dist"].startswith("MISSING"))]
ok(m2 == [0, 0, 0], f"LM-2 Bronx records: lot size missing {m2[0]}, class missing {m2[1]}, district not a real zoning district {m2[2]} of {len(bxl)} (now read from MapPLUTO per BBL, summed or joined for assemblies)")
ns = [l for l in L if l.get("nosearch")]
bad = [l for l in L if l["tk"] in TOWNS and (l["addr"].startswith("Print key") or not l["owner"]) and not l.get("nosearch")]
ok(not bad, f"LM-3 lots with no address or owner: {len(ns)} flagged 'searchable by print key only' with the reason ({', '.join(sorted(set(l['town'] for l in ns)))}); Peekskill's 6 were condominium common elements ('-COMMON') and are now set aside as existing buildings, as is one Mount Vernon condominium base parcel; none unflagged")
ok(D["built"].startswith("TOTAL:"), f"LM-4 build stamp reads the committed acceptance aggregate: \"{D['built'][:60]}\" (was '== ui_test.py': it read the last line of a file still being written)")
pg = open(P("ui", "out", "index.html")).read()
ok("decide_note" in pg and re.match(r"Bronx: \d+ of \d+ PURSUE lots can be decided today", D.get("decide_note", "")), f"LM-5 Decide says plainly: \"{D.get('decide_note', '')}\"")
# ---------------- N. the no-blanks gate (Nikko's standard, Dec 13) ----------------
blank = Counter()
for l in L:
    for k in ("addr", "dist", "basis", "units", "bsf", "lot", "owner", "env", "flags", "screen", "status", "brief"):
        v = l.get(k)
        if v in (None, "", []) or (isinstance(v, str) and v.strip().lower() in ("standard", "n/a", "tbd", "none", "-", "—")): blank[(l["town"], k)] += 1; defect("N1 blank or placeholder field", f"{l['town']} {l['key']} {k}")
        if isinstance(v, str) and v.startswith("MISSING") and "route:" not in v: blank[(l["town"], k + " (MISSING without route)")] += 1; defect("N1 MISSING without its route", f"{l['town']} {l['key']} {k}")
    if not l.get("cls"): blank[(l["town"], "class")] += 1; defect("N1 blank or placeholder field", f"{l['town']} {l['key']} class")
    if l["acq"] is None and not (l["screen"].startswith(("NO ACTUAL PRICE", "OFF-MARKET")) or l["tk"] == "bronx"): defect("N1 no price and no offer statement", f"{l['town']} {l['key']}")
miss = sum(1 for l in L for k in ("owner", "cls") if str(l.get(k) or "").startswith("MISSING"))
ok(not blank, f"LN no-blanks gate: every field of all {len(L)} lots is populated from its source, or is a named open item with its route ({miss} MISSING items, each with a route); blanks or placeholders: {sum(blank.values())}")
# ---------------- D. claims with nothing behind them ----------------
ext = [f for f in glob.glob(P("inbox", "*extraction*", "team.csv")) + glob.glob(P("inbox", "*extraction*", "projects.csv"))]
xs = [i for i, s_ in enumerate(SRC) if s_.startswith("Sub / team extraction")]
xr = [r for r in recs if r[1] in xs]
PH = {"", "N/A", "NA", "NOT APPLICABLE", "PR", "NONE"}
firms = {norm_name(r["firm_or_person_name"]) for f in ext if f.endswith("team.csv") for r in rd(f) if (r.get("firm_or_person_name") or "").strip().upper() not in PH}
for f in ext:
    for r in rd(f):
        v = (r.get("firm_or_person_name") if f.endswith("team.csv") else r.get("owner_entity")) or ""
        if v.strip().upper() in ("NA", "N/A") : defect("D2 extraction row carries a placeholder name ('NA' / 'N/A'): kept out of the index, needs the real owner", f"{os.path.basename(f)} job {r.get('job_number')} {r.get('address')}")
idxn = {NN[r[0]] for r in xr}
ok(bool(ext) and bool(xr) and firms <= idxn, "LD developer extraction wired into the index: " + (f"{len(ext)} files ({', '.join(os.path.relpath(f, R) for f in ext)}); {len(xr):,} index records from it; {len(firms & idxn)} of {len(firms)} named firms / persons in the team file searchable" if ext else "NOT IN THE REPO (route: Muse commits it to bounty/inbox/)"))
if not ext:
    defect("D1 the developer extraction (318 firms, per Muse) is not in the repo, so it is not wired in", "developer index built from DOB filings, ACRIS recordings, owner-of-record rolls and YIMBY; the extraction joins it once committed to the repo")
# ---------------- report ----------------
for n in [n for n, v in DEF.items() if not v]: del DEF[n]
out = ["# Legitimacy audit", "", f"Run on the rebuilt Finder data ({D['built'][:70]}). Nikko's standing rule, Dec 13: the whole system has to be legit, not a front that looks good over hollow data.", "",
       "## Checks", ""] + [f"- {'PASS' if c else 'FAIL'}: {m}" for c, m in CHK] + ["", "## Defects by name (count, then instances)", ""]
if not DEF: out.append("None.")
for n, inst in sorted(DEF.items()):
    out += [f"### {n}: {len(inst)}", ""] + [f"- {x}" for x in inst[:40]] + ([f"- … {len(inst) - 40} more"] if len(inst) > 40 else []) + [""]
open(P("data", "legitimacy_audit.md"), "w").write("\n".join(out) + "\n")
for n in [n for n, v in DEF.items() if not v]: del DEF[n]
print("DEFECTS " + "; ".join(f"{n}: {len(v)}" for n, v in sorted(DEF.items())) if DEF else "DEFECTS none")
