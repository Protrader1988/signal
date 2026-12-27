"""XT1-XT8 per town: acceptance for every town built by engine/expansion_town.py (Dec 14 all-towns build).
Recomputes each brief from the verified rules and the parcel snapshot; substance tests, not structure tests."""
import sys as _s, os as _o
_s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), '..', 'engine'))
import town_schema as TS
import csv, glob, json, math, os, re, sys
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R0, "engine")); sys.path.insert(0, os.path.join(R0, "ui"))
from expansion_town import envelope, lot_of, assemblage_parcels
REL = json.load(open(os.path.join(R0, "rules", "expansion", "towns", "town_release.json")))
def dist_of0(R, p):
    if p.get("printkey") in R.get("parcel_districts", {}): return R["parcel_districts"][p["printkey"]]
    d = R.get("district_constant") or (p.get(R["district_field"]) or "").strip()
    if R.get("district_split") and d: d = d.split(R["district_split"])[0].strip()   # layers whose code field joins code and name ("R-1 / Neighborhood Housing")
    d = R.get("district_alias", {}).get(d, d)   # assessor spellings mapped to the code's district names (RMF -> R-MF), each alias listed in the rules file
    return f"{(p.get(R['district_prefix_field']) or '').strip()}:{d}" if d and R.get("district_prefix_field") else d
_YS = {}
def yard_shapes(t):
    if t not in _YS:
        import shapely
        from shapely.geometry import shape
        from pyproj import Transformer
        tf = Transformer.from_crs("EPSG:4326", "EPSG:2234", always_xy=True)
        G = json.load(open(os.path.join(R0, "snapshot", t, "layers", "parcels_geometry.geojson")))
        _YS[t] = {f["properties"]["printkey"]: shapely.transform(shape(f["geometry"]), lambda c: __import__("numpy").column_stack(tf.transform(c[:, 0], c[:, 1]))) for f in G["features"]}
    return _YS[t]
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
towns = sorted(os.path.basename(p)[:-11] for p in glob.glob(os.path.join(R0, "rules", "expansion", "towns", "*_rules.json")))
for t in towns:
    R = json.load(open(os.path.join(R0, "rules", "expansion", "towns", f"{t}_rules.json")))
    fp = os.path.join(R0, "data", f"town_finder_{t}.csv")
    if not os.path.exists(fp): print(f"NOT YET  XT0 {t}: rules on file, build waiting on its parcel snapshot (bounty/snapshot/{t}/parcels.csv)"); continue
    fin = list(csv.DictReader(open(fp)))
    plist = list(csv.DictReader(open(os.path.join(R0, "snapshot", t, "parcels.csv"))))
    plist += assemblage_parcels(json.load(open(os.path.join(R0, "rules", "expansion", "towns", f"{t}_rules.json"))), plist)   # Dec 27: the same plan-area assemblage parcels the build adds
    if R.get("traced_file"):   # district traced from the adopted map, joined by printkey exactly as the build does
        TR = {r["printkey"]: r for r in csv.DictReader(open(os.path.join(R0, "snapshot", t, R["traced_file"])))}
        for p in plist: p.update({k: v for k, v in TR.get(p.get("printkey"), {}).items() if k != "printkey"})
    snap = {}
    for p in sorted(plist, key=lambda p: (dist_of0(R, p) in R["districts"], lot_of(p, R["backbone"]))): snap[p["printkey"]] = p     # as in the build: the largest polygon in a 6+ district per key
    bdir = os.path.join(R0, "data", "town_briefs", t)
    def dist_of(p): return dist_of0(R, p)
    bad1 = [x["printkey"] for x in fin if x["district"] not in R["districts"] or x["district"] in R.get("excluded", {})]
    ok(not bad1 and all(dist_of(snap[x["printkey"]]) == x["district"] for x in fin),
       f"XT1 {t}: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot ({len(fin)} briefs; districts {sorted({x['district'] for x in fin})})")
    ENV = {}
    for r in csv.DictReader(open(os.path.join(R0, "data", f"{t}_envelope.csv"))):
        if r["printkey"] not in ENV or float(r["lot_sf"] or 0) > float(ENV[r["printkey"]]["lot_sf"] or 0): ENV[r["printkey"]] = r
    bad2 = []
    for x in fin:
        lot = lot_of(snap[x["printkey"]], R["backbone"]); B0 = R["backbone"]
        if x["printkey"] in R.get("parcel_lots", {}): lot = float(R["parcel_lots"][x["printkey"]]["lot_sf"])   # Dec 26: geometry-corrected lot, as in the build
        rr = dict(R["districts"][x["district"]], unit_divisor_override=R.get("unit_divisor"))
        if rr.get("yard_ft"):   # independent yard recompute: parcel shape in CT State Plane (ft), inset by the yard, area ratio against the coverage cap
            g = yard_shapes(t).get(x["printkey"])
            if g is None: bad2.append(x["printkey"]); continue
            rr["cov"] = min(rr["cov"], max(0.0, g.buffer(-rr["yard_ft"]).area) / g.area)
        u, bsf, _ = envelope(rr, lot)
        PE = R.get("parcel_envelopes", {}).get(x["printkey"])
        if PE and u is not None:   # independent recompute of the Dec 24 yard-bounded envelope from its stored inputs
            W, D = PE["rect"]; k = lot / (W * D)
            pl = lambda s_: max(0.0, W - 2 * s_["side"]) * max(0.0, D - s_["front"] - s_["rear"]) * k
            bsf = round(pl(PE["ground"]) + PE["res_plates"] * pl(PE["res"]))
        if R.get("abutting_cap") and ENV.get(x["printkey"], {}).get("abutting_cap"):
            cap = float(ENV[x["printkey"]]["abutting_cap"]); u2 = math.floor(lot / cap)
            if u is not None and u2 < u: u = u2   # Dec 20 ruling (a): the abutting density limits units only; bsf stays the lawful envelope
        for sb in rr.get("street_bonus_units", []):   # Hoboken C-2: plus one unit on Court Street, only where the density rule set the count
            if u is not None and re.search(sb["re"], (snap[x["printkey"]].get(B0.get("address_field", "address")) or x.get("address") or "").upper()) and u == math.floor(lot / rr.get("sfdu", (rr.get("forms") or [{}])[0].get("sfdu", 1))) and u < math.floor(bsf / 795): u += sb["units"]   # only where the density rule (not the 795 fit) set the count
        if u != int(x["units"]) or int(bsf) != int(x["bsf"]) or int(x["units"]) < 6: bad2.append(x["printkey"])
    ok(not bad2, f"XT2 {t}: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied ({len(fin) - len(bad2)}/{len(fin)})")
    B = R["backbone"]
    def dw(pk):
        try: return int(float(snap[pk].get(B["dwellings_field"]) or 0)) if B.get("dwellings_field") else 0
        except ValueError: return 0
    bad3 = [x["printkey"] for x in fin if re.search(B["existing_apartments"], x["class"] or "") or re.search(B["condo"], x["class"] or "") or re.search(B["public"], x["class"] or "")
            or (B.get("dwellings_field") and dw(x["printkey"]) >= B.get("dwellings_min", 4))
            or (B.get("condo_field") and re.search(B["condo_field_re"], str(snap[x["printkey"]].get(B["condo_field"]) or "")))]
    ok(not bad3, f"XT3 {t}: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed")
    bad4 = []
    for x in fin:
        try: TS.check_row({k: x[k] for k in TS.FIELDS})
        except (TS.SchemaError, KeyError): bad4.append(x["printkey"]); continue
        b_ = float(x["bsf"])   # independent recompute of the two lines (Dec 18, as clarified): ceilings $125 max / $120 standard, opening offer $80-$100, band of the ask at $125 / $150
        if any(abs(float(x[f_]) - b_ * r_) > 1 for f_, r_ in (("ceiling_125", 125), ("ceiling_120", 120), ("opening_low", 80), ("opening_high", 100))): bad4.append(x["printkey"])
        if x["ask"]:
            q = float(x["ask"]) / b_
            if x["ask_band"] != ("OFFERABLE" if q <= 125 else "IN-SCREEN" if q <= 150 else "OVER-SCREEN"): bad4.append(x["printkey"])
    ok(not bad4, f"XT4 {t}: two lines on every row (ceiling (max) = lawful BSF x $125 with the standard ceiling BSF x $120 alongside, opening offer BSF x $80-$100, recomputed); active asks only, each with its $/BSF at ask and band (OFFERABLE <= $125, IN-SCREEN $125-150, OVER-SCREEN > $150); recorded sales display-only ({sum(1 for x in fin if x['ask'])} active asks, {sum(1 for x in fin if x['recorded_sale_context'])} recorded-sale context lines)")
    files = {os.path.basename(f)[:-3] for f in glob.glob(os.path.join(bdir, "*.md"))}
    want = {re.sub(r"[^A-Za-z0-9._-]+", "_", x["printkey"]) for x in fin}
    ok(files == want, f"XT5 {t}: one brief file per finder row and no orphan briefs ({len(files)} files, {len(want)} rows)")
    blanks = []
    for f in glob.glob(os.path.join(bdir, "*.md")):
        s = open(f).read()
        if re.search(r"owner of record ,|district ;|\bNone\b|\bnan\b|: \n|\(\)\s*,", s) or "Hard cost: $" not in s or "- Two lines: " not in s or "- Ceiling (max): " not in s or "- Opening offer: " not in s or TS.RETIRED.search(s) or re.search(r"\bTDC\b|\bNOI\b|tax rate", s): blanks.append(os.path.basename(f))
    ok(not blanks, f"XT6 {t}: no blank, None or placeholder field in any brief; every brief carries the two lines, the ceiling (max), the opening offer and the hard-cost band, none of the retired wording ($125-approvals tier; $120 / $125 as an offer), and no rent, tax or NOI input ({len(blanks)} defective)")
    rel = REL.get(t, {})
    HP = rel.get("held_parcels", {})   # Dec 20: a parcel held by name stays HELD inside a released town, and only a parcel listed there may
    FB = rel.get("form_based", {}); FBD = set(FB.get("districts", [])) if FB.get("held") else set()   # Dec 23: a released town may hold its form-based districts as a group (as Yonkers and Port Chester do); only listed districts may
    fbrow = lambda x: x["printkey"] not in HP and x["district"] in FBD
    held = all(x["status"].startswith("HELD for Muse verification (form-based") == fbrow(x) for x in fin) \
        and all((("HELD" in x["status"]) != bool(rel.get("released"))) if x["printkey"] not in HP else x["status"].startswith("HELD by name") for x in fin if not fbrow(x)) \
        and all(x["status"].startswith("HELD by name") == (x["printkey"] in HP) for x in fin)
    ok(held, f"XT7 {t}: release state matches town_release.json ({'released' if rel.get('released') else 'HELD: not live until Muse verifies and Nikko releases'})")
    dkeys = {p["printkey"] for p in plist if dist_of0(R, p) in R['districts'] and (p["printkey"] or "").strip()}
    pk_par = len(dkeys)
    summ = json.load(open(os.path.join(R0, "data", f"town_build_{t}.json")))
    accounted = summ["briefs"] + summ.get("yield_only_briefs", 0) + sum(v for k, v in summ["set_aside"].items() if k != "no parcel key on the parcel layer")   # Dec 27: yield-only briefs are accounted, not set aside
    ok(accounted == pk_par,
       f"XT8 {t}: every parcel in a 6+ district is accounted for: {summ['briefs']} briefs + {summ.get('yield_only_briefs', 0)} yield-only + named set-asides {summ['set_aside']} = {accounted} of {pk_par} district parcels; {summ['parcels_without_district']} parcels without a district on the layer named")
    un = summ.get("unledgered_district_codes", {})
    ok(not un, f"XT9 {t}: every district code on the parcel join is ledgered (firm, excluded or held with a reason){'' if not un else ': unledgered ' + str(un)}; held: " + (", ".join(f"{d} {v['parcels']}" for d, v in summ.get('held_district_parcels', {}).items()) or "none"))

# XT-TR (Dec 17): a district traced from the adopted map is assigned only where at least 80% of the parcel's sampled area reads it,
# every traced code is a district the rules file classifies (priced, excluded or held), and the basis names the map and the method.
for t in towns:
    R = json.load(open(os.path.join(R0, "rules", "expansion", "towns", f"{t}_rules.json")))
    if not R.get("traced_file"): continue
    TR = list(csv.DictReader(open(os.path.join(R0, "snapshot", t, R["traced_file"]))))
    known = set(R["districts"]) | set(R.get("excluded", {})) | set(R.get("held_districts", {}))
    low = [r["printkey"] for r in TR if r["district_traced"] and float(r["trace_share"]) < 0.8]
    unk = sorted({r["district_traced"] for r in TR if r["district_traced"] and r["district_traced"] not in known})
    seeded = [{"district_traced": "R-3", "trace_share": "0.61"}]
    neg = any(r["district_traced"] and float(r["trace_share"]) < 0.8 for r in seeded)
    ok(not low and not unk and "TRACED FROM THE ADOPTED MAP" in R["district_basis"] and neg,
       f"XT-TR {t}: {sum(1 for r in TR if r['district_traced'])} traced districts, none under the 80% share rule ({len(low)} found), every code classified (unknown: {unk}), basis labeled; a seeded 61% assignment is caught")
# XT10 (Muse, Dec 18, 2026): outside NYC the town's own density rule sets the count; a count no town rule sets prints only as
# "design scenario @795 SF avg gross (not an as-of-right count)" with the lawful count named open. Read across every town brief, independent of the build.
sys.path.insert(0, os.path.join(R0, "engine")); import town_schema as _TS
_lines, _bad, _chk, _mis = 0, [], 0, []
_LAW = re.compile(r"^- (\d+) units, the lawful count under the town rule: \S")
_DES = re.compile(r"^- (\d+) units: design scenario @795 SF avg gross \(not an as-of-right count\); lawful count OPEN: \S")
for _f in glob.glob(os.path.join(R0, "data", "town_briefs", "*", "*.md")):
    _x = open(_f).read(); _ul = [l for l in _x.splitlines() if re.match(r"- \d+ units", l)]
    _lines += 1
    if len(_ul) != 1 or not (_LAW.match(_ul[0]) or _DES.match(_ul[0])): _bad.append(_f); continue
    if _DES.match(_ul[0]) and "lawful unit count" not in _x: _bad.append(_f + " (UNREAD line)")
    _m = re.search(r"the lawful count under the town rule: units = lot / ([\d,]+) SF of (?:lot|land) per (?:dwelling )?unit", _ul[0]); _lot = re.search(r"; lot ([\d,]+) SF", _x)
    if _m and _lot:
        _chk += 1; _u = int(_LAW.match(_ul[0]).group(1)); _calc = math.floor(int(_lot.group(1).replace(",", "")) / int(_m.group(1).replace(",", "")))
        if abs(_calc - _u) > 1: _mis.append(f"{_f}: {_u} vs {_calc}")
try:
    _TS.check_brief("seed", "X", "## 2. As-of-right envelope\n- 38 units; 30,236 SF buildable (BSF / 795)\n- Ceiling: x\n- Offer: x\n- Hard cost: $1 to $2 ($200 to $250/SF; $200 is a floor)\n"); _neg = False
except _TS.SchemaError: _neg = True
ok(not _bad and not _mis and _neg, f"XT10 town unit counts (Muse, Dec 18): every town brief either cites the town's lawful count rule or labels the count 'design scenario @795 SF avg gross (not an as-of-right count)' with the lawful count named open ({_lines} briefs; {len(_bad)} bad{': ' + _bad[0] if _bad else ''}); {_chk} lot-per-unit counts recomputed from the printed lot ({len(_mis)} off by more than 1{': ' + _mis[0] if _mis else ''}); a seeded bare count is refused by the schema: {_neg}")

# XT-CAP (Dec 20, Nikko's ruling (a)): a unit cap caps units only. Every brief whose count is set by a unit cap carries the ruling's
# marker, and its priced BSF is the lawful envelope, never cap x 795 (seeded negative: an old-form cap brief is caught).
def _cap_defects(texts):
    bad = []
    for name, s in texts:
        if re.search(r"-unit cap of the|as-of-right ceiling of \d+ DU per development", s):
            m = re.search(r"^- (\d+) units", s, re.M); b = re.search(r"Ceiling \(max\): \$[\d,]+ \(([\d,]+) lawful BSF", s)
            if "the cap limits units only, the floor area stays the lawful envelope" not in s: bad.append(f"{name}: no cap-ruling marker")
            elif m and b and int(b.group(1).replace(",", "")) == int(m.group(1)) * 795: bad.append(f"{name}: BSF = units x 795")
    return bad
_T = [(f, open(f).read()) for f in glob.glob(os.path.join(R0, "data", "town_briefs", "*", "*.md"))]
_capn = sum(1 for _, s in _T if re.search(r"-unit cap of the|as-of-right ceiling of \d+ DU per development", s))
_neg = [("seed", "- 9 units, the lawful count under the town rule: the 9-unit cap of the X form; 7,155 SF buildable\n- Ceiling (max): $894,375 (7,155 lawful BSF x $125)")]
_bad = _cap_defects(_T)
ok(not _bad and len(_cap_defects(_neg)) == 1, f"XT-CAP unit caps cap units only: {_capn} cap-bound briefs carry the lawful envelope BSF{'' if not _bad else ': ' + '; '.join(_bad[:3])}")

# XT-DENS (Dec 20, ruling (a) on the density path): a lot-area-per-unit, DU-per-acre or abutting-density rule limits units only.
# Every brief whose lawful count comes from such a rule carries the ruling's marker and a BSF that is not units x 795; where the
# verified figures give no envelope at all, the basis must label BSF = units x 795 a DESIGN FIGURE (seeded negative is caught).
DENS_RX = re.compile(r"the lawful count under the town rule: (units = (net )?lot / [\d,]+ SF of (land|lot) per|[\d.]+ DU per acre|units = 2 \+ \(lot)")
def _dens_defects(texts):
    bad = []
    for name, s in texts:
        if not DENS_RX.search(s) or "the cap limits units only" in s: continue
        m = re.search(r"^- (\d+) units", s, re.M); b = re.search(r"Ceiling \(max\): \$[\d,]+ \(([\d,]+) lawful BSF", s)
        nofig = "no residential FAR or coverage in the verified figures" in s or "DESIGN FIGURE" in s
        if nofig: continue
        if "the density rule limits units only, the floor area stays the lawful envelope" not in s and "the town density rule governs the count (Nikko's ruling, Dec 21)" not in s: bad.append(f"{name}: no density-ruling marker")
        elif m and b and int(b.group(1).replace(",", "")) == int(m.group(1)) * 795: bad.append(f"{name}: BSF = units x 795")
    return bad
_densn = sum(1 for _, s in _T if DENS_RX.search(s) and "the cap limits units only" not in s)
_dneg = [("seed", "- 6 units, the lawful count under the town rule: units = lot / 3,500 SF of land per unit (X); 4,770 SF buildable\n- Ceiling (max): $596,250 (4,770 lawful BSF x $125)")]
_dbad = _dens_defects(_T)
ok(not _dbad and len(_dens_defects(_dneg)) == 1, f"XT-DENS density rules limit units only: {_densn} density-count briefs carry the lawful envelope BSF or a labeled design figure{'' if not _dbad else ': ' + '; '.join(_dbad[:3])}")

# XT-Y (Dec 27, Muse's D-21 answer): the named YIELD-ONLY form. Every yield-only row recomputes its lawful count from the district's own
# lot-area-per-unit rule and the parcel's lot, has exactly one brief, passes the form's own check (no ceiling, ladder, opening band or
# hard-cost figure; design floor area in section 2 only, labeled), and never appears in the priced finder. Seeded negative: a yield brief
# carrying a ceiling line is refused.
import town_schema as _TSY
_ybad, _yn = [], 0
for _yf in sorted(glob.glob(os.path.join(R0, "data", "town_yield_*.csv"))):
    _t = os.path.basename(_yf)[11:-4]; _R = json.load(open(os.path.join(R0, "rules", "expansion", "towns", f"{_t}_rules.json")))
    _fin = {x["printkey"] for x in csv.DictReader(open(os.path.join(R0, "data", f"town_finder_{_t}.csv")))}
    _rows = list(csv.DictReader(open(_yf))); _files = set(os.listdir(os.path.join(R0, "data", "town_yield_briefs", _t)))
    if _files != {re.sub(r"[^A-Za-z0-9._-]+", "_", x["printkey"]) + ".md" for x in _rows}: _ybad.append(f"{_t}: brief files do not match rows")
    for x in _rows:
        _yn += 1; Y = _R["districts"][x["district"]].get("yield_only")
        try:
            _TSY.check_yield_row(x); _TSY.check_yield_brief(_t, x["printkey"], open(os.path.join(R0, "data", "town_yield_briefs", _t, re.sub(r"[^A-Za-z0-9._-]+", "_", x["printkey"]) + ".md")).read())
        except Exception as ex: _ybad.append(str(ex)); continue
        if not Y or int(x["lawful_units"]) != math.floor(float(x["lot_sf"]) / Y["sfdu"]) or x["printkey"] in _fin: _ybad.append(f"{_t} {x['printkey']}: count does not recompute, district not yield-only, or row also priced")
try: _TSY.check_yield_brief("seed", "X", "## 2. Lawful yield\n- 9 units, the lawful count under the town rule: x\n- Floor area: 7,155 SF (design figure)\n## 3. Price\n- Price form: " + _TSY.YIELD_FORM + "\n- no lawful BSF exists; price basis is the lawful unit count\n- Ceiling (max): $894,375\n"); _yneg = False
except Exception: _yneg = True
ok(not _ybad and _yneg, f"XT-Y yield-only form: {_yn} yield-only briefs recompute their lawful count, carry no price math and stay out of the priced finder; seeded ceiling line refused{'' if not _ybad else ': ' + '; '.join(_ybad[:3])}")
