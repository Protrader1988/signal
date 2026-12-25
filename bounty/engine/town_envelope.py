"""As-of-right envelope screen for the verified expansion towns built Dec 13 (Peekskill, New Rochelle, Port Chester), from each town's
Muse-verified pack ledger (bounty/rules/expansion/towns/<town>_pack.json, read_and_cited), section-cited per district. Unit divisor 795 SF
(same convention as White Plains / Mount Vernon). Bonuses, special permits, overlays and floating zones are flagged, never priced.
Writes bounty/data/<town>_envelope.csv (6+ unit test applied at pricing)."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, math, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DIV = 795
def P(path): return os.path.join(ROOT, path)
# --- district rules (only figures the verified ledger states; inference labeled) ---
PEEK = {
 "R-4": dict(cite="§575-25A(2), D-J", sfdu=5000, far=0.6, cov=0.25, stories=3, note="35 ft read as 3 stories (inference)"),
 "R-5": dict(cite="§575-26A(1), D; §575-25E-J", sfdu=6000, sfdu_big=4000, big=5 * 43560, net=0.80, far=1.5, cov=0.25, stories=4, note="land per DU is net of 20% ROW, water, rock and >20% slopes: 20% deducted here; rock/slope deductions not measured; 45 ft read as 4 stories (inference)"),
 "R-6": dict(cite="§575-27A(1), D-F", sfdu=2000, far=1.5, cov=0.25, stories=10, minlot=20000, note="100 ft / 10 stories; coverage +5% (ZBA garages) / +10% (80% of dwellings in <=4 stories) not priced; §575-27B(1)(h) townhouse bonus is a special permit, not priced"),
}
NR = {
 "RMF-0.5": dict(cite="§331-39A(3); 331 Att. 1", far=0.5, cov=0.30, stories=3, minlot=7000, sfdu=3500),
 "RMF-0.7": dict(cite="§331-40A(3); 331 Att. 1", far=0.7, cov=0.35, stories=3, minlot=7000),
 "RMF-1.0": dict(cite="§331-41A(3); 331 Att. 1", far=1.0, cov=0.35, stories=7, minlot=7000, note="70 ft read as 7 stories (inference)"),
 "RMF-1.3": dict(cite="§331-42A(3); 331 Att. 1 (notes 6-8)", far=1.3, cov=0.40, stories=7, minlot=7000, note="70 ft read as 7 stories (inference)"),
 "RMF-2.0": dict(cite="§331-43A(3); 331 Att. 1", far=2.0, cov=0.50, stories=14, minlot=40000, note="140 ft read as 14 stories (inference)"),
 "RMF-SC-4.0": dict(cite="§331-44A(3)-(4); 331 Att. 1", far=4.0, cov=0.50, stories=12, minlot=20000, sfdu=250, note="120 ft read as 12 stories (inference)"),
 "DMU": dict(cite="§331-47A(2)-(3); 331 Att. 2; §331-62B", far=4.0, cov=1.00, stories=20, note="FAR / height bonus only by City Council (DDB), not priced; 390 ft only on >75,000 SF LDA parcels"),
 "DMUR": dict(cite="§331-48A(1); 331 Att. 2", far=5.5, cov=1.00, stories=24, note="39 stories / 390 ft on Block 416 (note 9) not priced"),
 "NB-H": dict(cite="§331-54.2A(11)-(12); §331-73.2A", far=4.0, cov=0.70, stories=7),
 "NA": dict(cite="§331-54.1A(1); 331 Att. 3", far=2.0, cov=0.70, stories=3, upper_only=True),
 "NB": dict(cite="§331-56A(13); 331 Att. 3", far=0.5, cov=0.50, stories=2, upper_only=True),
 "NB-2.0": dict(cite="§331-56.1A(13); 331 Att. 3", far=2.0, cov=1.00, stories=3, upper_only=True),
 "DB": dict(cite="§331-57A(2); 331 Att. 3", far=2.0, cov=0.90, stories=6, upper_only=True, note="City Council DDB bonus (note 2) not priced"),
}
YK = {  # Yonkers Ch. 43, Muse-verified 2026-12-09 (bounty/rules/yonkers_draft.json)
 "MG": dict(cite="Table 43-1; Table 43-3 (through Ord. 4-2025)", sfdu=1000, far=1.20, cov=0.40, stories=3, minlot=10000),
 "M": dict(cite="Table 43-1; Table 43-3 (through Ord. 4-2025)", sfdu=800, far=1.25, cov=0.40, stories=6, note="65 ft read as 6 stories (inference)"),
 "A": dict(cite="Table 43-1; Table 43-3 (through Ord. 4-2025)", far=3.00, cov=0.40, stories=99, note="height 1.5 x fronting street width (note 3) not checked: FAR governs here"),
 "B": dict(cite="Table 43-1; Table 43-3 (through Ord. 4-2025)", far=1.25, cov=0.40, stories=3, note="35 ft read as 3 stories (inference)"),
 "BA": dict(cite="Table 43-1; Table 43-3 (through Ord. 4-2025)", far=3.00, cov=0.40, stories=99, note="height 1.5 x street width (note 3) not checked: FAR governs here"),
 "UR-MD": dict(cite="Table 43-6; Table 43-9", far=99, cov=0.70, stories=5, minlot=10000, note="no FAR stated: 70% coverage x 5 stories governs"),
}
YK_MISSING = {"D-MX": "Table 43-8: 66 ft unless §43-221B / Map B; no FAR or density stated", "UR-HD": "Table 43-9: 66 ft unless §43-221B / Map B; no lot area, width or coverage limit stated",
              "L-MX": "Art. XX / Table 43-3: 65 ft base, coverage 70%, no FAR or lot area per unit", "SB": "§43-47: subdistrict (Core / North / South / Center) must be read per parcel from Map E before pricing",
              "PMD": "§43-45: 80+ acre tracts under an approved site plan, FAR 1.6 on the whole tract: tract-level, not a parcel envelope"}
PC = {  # form-based CD districts: no FAR, no density, no building coverage stated -> units need a massing convention (open, like MVW was)
 "CD-4": "Table 345.405.A-5: 1-3 stories; lot area not regulated, no FAR", "CD-4MU": "Table 345.405.A-13: 1-3 stories; impervious 80%; no FAR",
 "CD-5": "Table 345.405.A-6: 2-6 stories (+2 to 8 under §345-405X); impervious 100%; no FAR", "CD-5W": "Table 345.405.A-7: 6 stories (4 on the Byram River); impervious 80%; no FAR",
 "CD-5T": "Table 345.405.A-15: 3-9 stories; impervious 100%; no FAR", "CD-6": "Table 345.405.A-8: 6-12 stories; impervious 100%; no FAR",
 "CD-6T": "Table 345.405.A-9: 6-15 stories; impervious 100%; no FAR", "CD-4MU/ CD-5T": "split label CD-4MU / CD-5T on the village layer; Tables A-13 / A-15",
}

# ---- Form-based massing convention, Dec 17, 2026 (Nikko's direction "envelopes from the form-based rules as adopted"); HELD for Muse's verification ----
# stories from a height in feet: 12 ft ground floor (the D-MX / UR / L-MX code minimum) + 10 ft floors (65 or 66 ft = 6 stories, the reading the M row already uses)
def stories_from_ft(h): return 1 + int((h - 12) // 10)
FB_YK = {  # footprint: lot less the required yard, taken inward on every side because the parcel record does not say which line is the rear (conservative)
 "D-MX": dict(cite="Table 43-8 (base height 66 ft unless Map B; front, side and side-front build-to 0; rear 10 ft residential; §43-221A); Map B tower heights not priced", h=66, yard=10, cov=None),
 "UR-HD": dict(cite="Table 43-9, UR-HD apartment house (66 ft unless Map B; build-to 0 per Map C; interior side 0; rear 20 ft; no lot area, width or coverage limit)", h=66, yard=20, cov=None),
 "L-MX": dict(cite="Art. XX §43-238 (base height 65 ft unless Map G; 12,000 SF residential tower footprint above 65 ft) and Table 43-3 (43 Attachment 3, amended through Ord. No. 4-2025: L-MX building coverage 70%, front yard 0, rear yard 10 ft, FAR none)", h=65, yard=10, cov=0.70),
}
FB_PC = {  # Port Chester character districts: Tables 345.405.A-x as now codified (bounty/inbox/port-chester-345-405-current-ecode360.txt), checked Dec 18 against Article 4 (Tables J-1 / J-2)
 "CD-4": dict(cite="Table 345.405.A-5 as now codified (3 stories max; impervious surface 70% max; side 7 ft one / 10 ft total; rear 3 ft, 15 ft if lot depth > 120 ft)", st=3, yard=7, deep_rear=15, cov=0.70),
 "CD-4MU": dict(cite="Table 345.405.A-13 (3 stories max; impervious 80%; side 0; rear 3 ft, 15 ft if lot depth > 120 ft)", st=3, yard=3, deep_rear=15, cov=0.80),
 "CD-5": dict(cite="Table 345.405.A-6 (6 stories max; impervious 100%; front, side 0 min; rear not regulated); §345-405X +2 stories not priced", st=6, yard=0, cov=1.0),
 "CD-5W": dict(cite="Table 345.405.A-7 (impervious 80%; side 12 ft min; 6 stories, 4 along the Byram River waterfront: priced at 4 because the waterfront lots are not identified on the parcel record)", st=4, yard=12, cov=0.80),
 "CD-5T": dict(cite="Table 345.405.A-15 (9 stories max; impervious 100%; front, side 0 min; rear not regulated)", st=9, yard=0, cov=1.0),
 "CD-6": dict(cite="Table 345.405.A-8 (12 stories max; impervious 100%; front, side 0 min; rear not regulated)", st=12, yard=0, cov=1.0),
 "CD-6T": dict(cite="Table 345.405.A-9 (15 stories max; impervious 100%; front, side 0 min; rear not regulated)", st=15, yard=0, cov=1.0),
}
def _geom(slug):
    import json as _j
    f = P(f"snapshot/{slug}-geom/layers/parcels_geometry.geojson")
    if not os.path.exists(f): return {}
    from shapely.geometry import shape
    from pyproj import Transformer
    from shapely.ops import transform
    tr = Transformer.from_crs(4326, 2263, always_xy=True).transform   # NY State Plane Long Island, US ft
    out = {}
    for ft in _j.load(open(f))["features"]:
        k = (ft["properties"] or {}).get("printkey")
        try: out[k] = transform(tr, shape(ft["geometry"]))
        except Exception: pass
    from collections import Counter as _C
    sig = {k: (round(g.area), round(g.centroid.x), round(g.centroid.y)) for k, g in out.items()}
    n = _C(sig.values())
    for k in list(out):
        if n[sig[k]] > 1: out[k] = "STACKED"
    return out
def env_fb(r, g, lot, stories):
    """footprint x stories; footprint = coverage cap and/or lot less the required yard inward; BSF / 795."""
    if g is None: return None, None, f"{r['cite']}: parcel shape not in the geometry pull, so the footprint cannot be measured: units MISSING"
    if g == "STACKED": return None, None, f"{r['cite']}: the parcel shares one footprint with other tax lots (condominium units or stacked lots): an existing building, not a site; units MISSING by rule"
    parts = []
    fp = g.area
    if r.get("yard"):
        fp = max(0.0, g.buffer(-r["yard"]).area); parts.append(f"lot less a {r['yard']} ft yard taken on every side (the rear line is not identified on the parcel record: conservative)")
    if r.get("deep_rear"):
        mrr = g.minimum_rotated_rectangle; xs = list(mrr.exterior.coords)
        import math as _m
        a = _m.dist(xs[0], xs[1]); b = _m.dist(xs[1], xs[2]); depth, width = max(a, b), min(a, b)
        if depth > 120:
            fp = max(0.0, fp - (r["deep_rear"] - r["yard"]) * width); parts.append(f"lot depth {depth:.0f} ft > 120 ft: rear yard {r['deep_rear']} ft")
    if r.get("cov") is not None and r["cov"] < 1.0:
        if r["cov"] * lot < fp: fp = r["cov"] * lot
        parts.append(f"coverage cap {r['cov']:.0%}")
    bsf = fp * stories; u = math.floor(bsf / DIV)
    return u, bsf, (f"{r['cite']}: FORM-BASED MASSING CONVENTION (Dec 17, 2026: 12 ft ground floor, upper floors at 10 ft each, yards per the code taken inward; a convention, not a code figure): footprint {fp:,.0f} SF ({'; '.join(parts) or 'full lot'}) x {stories} stories = {bsf:,.0f} SF; units at the 795 SF/unit divisor")
def env_far(r, lot):
    if lot < r.get("minlot", 0): return None, None, f"below the {r['minlot']:,} SF minimum lot ({r['cite']})"
    if r.get("upper_only"):
        bsf = min(r["far"] * lot, r["cov"] * lot * (r["stories"] - 1)); how = f"dwellings on the second floor and above only: residential BSF = lesser of FAR {r['far']} x lot and {r['cov']:.0%} coverage x {r['stories'] - 1} upper floors"
    else:
        bsf = min(r["far"] * lot, r["cov"] * lot * r["stories"]); how = f"BSF = lesser of FAR {r['far']} x lot and {r['cov']:.0%} coverage x {r['stories']} stories"
    u = math.floor(bsf / DIV)
    if r.get("sfdu"):
        net = lot * r.get("net", 1.0); per = r["sfdu_big"] if r.get("big") and lot > r["big"] else r["sfdu"]
        u2 = math.floor(net / per)
        bind = u2 < u
        if bind: u = u2   # Dec 20 ruling (a): the density rule limits units only; bsf stays the lawful envelope
        how += f"; units capped at {per:,} SF of {'net ' if r.get('net') else ''}land per unit"
        if bind: return u, bsf, f"{r['cite']}: {how}" + (f"; {r['note']}" if r.get("note") else "") + f"; LAWFUL COUNT: units = {'net ' if r.get('net') else ''}lot / {per:,} SF of land per unit ({r['cite']}); the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)"
        return u, bsf, f"{r['cite']}: {how}; BSF / 795 SF avg gross where no town rule sets the count" + (f"; {r['note']}" if r.get("note") else "") + f"; DENSITY ALLOWS: {u2} units at {per:,} SF of {'net ' if r.get('net') else ''}land per unit ({r['cite']})"
    return u, bsf, f"{r['cite']}: {how}; BSF / 795 SF avg gross where no town rule sets the count" + (f"; {r['note']}" if r.get("note") else "")
# Table 43-8 Note 4 tiers for lots of 1 acre or more in the Map B maximum height district (Muse item B, Dec 18). Walking distance is over public street sidewalks;
# straight-line distance (station point: MTA Rail Stations, data.ny.gov wxmd-5cpm, Yonkers 0YK, 40.936833 / -73.901741) is a lower bound on it, so it can rule a tier out, never in.
NOTE4 = {
 "1.-495-125": "1.45 acres; nearest lot line 2,040 ft straight-line from the station, so the walk exceeds 1/8 mile (660 ft) and tier a (435 ft, 1 acre) is out; tiers b (1.5 acres) and c (4 acres) need more lot area; Note 4 gives no height",
 "1.-485-1": "4.82 acres; tier a (435 ft, walk 1/8 mile) and tier b (300 ft, walk 1/3 mile) ruled out; Muse item E (Dec 18) measured the walk on the OpenStreetMap street network as the sidewalk proxy, station to the lot's nearest edge (straight line 1,675 ft): 2,680 ft (FOSSGIS routed-foot) and 2,972 ft (OSRM foot), both over the 2,640 ft half-mile line, the shorter by 40 ft, inside the 292 ft spread between the routers; tier c (400 ft, walk 1/3 to 1/2 mile): INDETERMINATE (hold closed Dec 18 on this basis); priced at the 66 ft base; resolving source: a field-measured walk or the City's sidewalk GIS; tower footprints would follow §43-221B(3)(a)[3] if tier c is ever shown",
}
def build(town):
    rows = []
    par = {p["printkey"]: p for p in csv.DictReader(open(P(f"snapshot/{town}/parcels.csv")))}
    if town in ("peekskill", "new-rochelle"):
        RULES = PEEK if town == "peekskill" else NR
        for d in csv.DictReader(open(P(f"snapshot/{town}/parcels_derived.csv"))):
            dist = (d.get("district") or "").strip(); p = par.get(d["printkey"])
            if dist not in RULES or not p: continue
            basis = d.get("basis") if town == "peekskill" else d.get("status")
            lot = float(p.get("lot_sf") or 0); u, bsf, how = env_far(RULES[dist], lot)
            flags = [f"district layer basis: {basis} ({'2009 City sheet + 9 filed amendments, derived' if town == 'peekskill' else 'adopted map PDF, derived'}; see the pack's parcel_source)"]
            if town == "new-rochelle" and (d.get("doz") or "").strip(): flags.append(f"Downtown Overlay Zone {d['doz']} ({d.get('doz_basis')}): opt-in overlay, not priced")
            rows.append(dict(printkey=d["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=basis, county_overlay="", lot_sf=int(lot),
                             units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(flags), owner=p.get("owner"), **{"class": p.get("class")}))
    elif town == "yonkers":
        GEOM = _geom("yonkers")
        RZ = {r["printkey"]: r for r in csv.DictReader(open(P("snapshot/yonkers/tmp0811_rezoned.csv")))}
        MB = {r["printkey"]: r for r in csv.DictReader(open(P("snapshot/yonkers/mapb_heights_tmp0811.csv")))}
        MG = {r["printkey"]: r for r in csv.DictReader(open(P("snapshot/yonkers/mapg_heights.csv")))}   # Map G traced onto the L-MX parcels (bounty/geo/trace/yonkers/yk_mapg.py)
        for p in par.values():
            dist = (p.get("district") or "").strip(); lot = float(p.get("lot_sf") or 0)
            fl = [f"district source: {p.get('district_source')} (City zoning layer, Muse-verified 2026-12-09)"]
            if p["printkey"] in RZ:
                z = RZ[p["printkey"]]
                fl = [f"district: {z['rezoned_to']} by General Ordinance TMP-0811 (adopted Dec 8, 2026, effective immediately), {z['schedule']} (listed current zoning {z['current_zoning_listed']}; City layer still shows {dist})"]
                dist = z["rezoned_to"]
            if dist in YK:
                u, bsf, how = env_far(YK[dist], lot)
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=p.get("district_source"), county_overlay="", lot_sf=int(lot),
                                 units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(fl + ["min apartment 350 SF (Table 43-3)"]), owner=p.get("owner"), **{"class": p.get("class")}))
            elif dist in FB_YK:
                r_ = FB_YK[dist]; st = stories_from_ft(r_["h"])
                mg = MG.get(p["printkey"]) if dist == "L-MX" else None
                if mg and mg["mapg_ft"] in ("35", "55"):   # Map G heights are TOTAL permitted heights (§43-238B; Muse item A, Dec 18): 35 / 55 ft areas sit below the 65 ft base
                    st = stories_from_ft(int(mg["mapg_ft"]))
                u, bsf, how = env_fb(r_, GEOM.get(p["printkey"]), lot, st)
                if mg and bsf is not None:
                    gft = int(mg["mapg_ft"] or mg["lowest_ft"])
                    if gft == 90 and mg["mapg_ft"]:
                        podium = bsf / st; tw = min(12000.0, podium); extra = stories_from_ft(90) - st
                        bsf = bsf + tw * extra; u = math.floor(bsf / DIV)
                        how += (f"; Map G (43 Attachment 19) reads 90 ft (a total permitted height, §43-238B) on {float(mg['share']):.0%} of the lot: first 65 ft at the base, one tower above it, footprint {tw:,.0f} SF "
                                f"(the lesser of the 12,000 SF residential tower cap, §43-238B(2)(a), and the podium) x {extra} more stories ({stories_from_ft(90)} stories at 90 ft by the same convention) = {bsf:,.0f} SF total; units at 795 SF/unit")
                    elif mg["mapg_ft"] in ("35", "55"):
                        how += f"; Map G (43 Attachment 19) reads {mg['mapg_ft']} ft on {float(mg['share']):.0%} of the lot: a TOTAL permitted height below the 65 ft base (§43-238B; Table 43-3 note 6), so {st} stories"
                    if mg["mix"].count(":") > 1: how += f"; Map G colours on this lot: {mg['mix']} (the area holding 80% or more governs, as for Map B)"
                mb = MB.get(p["printkey"]) if dist in ("D-MX", "UR-HD") else None
                if mb and bsf is not None:
                    hft = int(mb["mapb_ft"])
                    if hft in (100, 120, 150, 200):
                        podium = bsf / st; tw = min(12000.0, podium); extra = stories_from_ft(hft) - st
                        bsf = bsf + tw * extra; u = math.floor(bsf / DIV)
                        how += (f"; Map B (as amended by TMP-0811, Exhibit B) reads {hft} ft on {float(mb['share']):.0%} of the lot: one tower above 66 ft, footprint {tw:,.0f} SF (the lesser of the 12,000 SF residential tower cap, §43-221B, and the podium) x {extra} more stories "
                                f"({stories_from_ft(hft)} stories at {hft} ft by the same convention) = {bsf:,.0f} SF total; units at 795 SF/unit; second and further towers (60 ft apart) and the 5 ft upper-floor setback not priced")
                    elif hft in (250, 300):
                        ac = lot / 43560; nt = NOTE4.get(p["printkey"])
                        if ac < 1.0:
                            how += (f"; Map B reads {hft} ft* (maximum height district) on {float(mb['share']):.0%} of the lot: height there is set by Table 43-8 Note 4 (Ord. No. 4-2023), whose tiers need a lot of 1 acre or more "
                                    f"(435 ft within 1/8 mile walk of the Yonkers Metro-North station, 1 acre; 300 ft at 1/8 to 1/3 mile, 1.5 acres; 400 ft at 1/3 to 1/2 mile, 4 acres); this lot is {ac:.2f} acres, so Note 4 gives no height and the 66 ft base governs")
                        else:
                            how += f"; Map B reads {hft} ft* (maximum height district) on {float(mb['share']):.0%} of the lot ({ac:.2f} acres): Table 43-8 Note 4 (Ord. No. 4-2023) tiers apply; {nt}; the 66 ft base is priced (the floor in every case)"
                    else:
                        how += ("; Map B (as amended by TMP-0811) reads the 66 ft base here" if float(mb["share"]) >= 0.8 else f"; Map B colours on this lot are mixed ({mb['mix']}), under the 80% rule, so only the 66 ft base is priced")
                if dist == "L-MX" and r_.get("cov"): how = how  # coverage applied in env_fb
                fl2 = fl + ["min apartment 350 SF (Table 43-3)", f"stories read from the {r_['h']} ft base height at a 12 ft ground floor + 10 ft floors (convention)",
                            ("heights read from Map B as amended by TMP-0811 (Exhibit B, City Planning Bureau), traced onto the parcels" if dist != "L-MX" else "heights from Map G (43 Attachment 19; totals, §43-238B), traced onto the parcels; the Ludlow / Bridge Street 100 ft commuter-parking bonus (§43-238C) not priced"),
                            "Map C added sidewalk width and Map A key-street frontage rules are design constraints, not deducted"]
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=p.get("district_source"), county_overlay="", lot_sf=int(lot),
                                 units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(fl2), owner=p.get("owner"), **{"class": p.get("class")}))
            elif dist in YK_MISSING:
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=p.get("district_source"), county_overlay="", lot_sf=int(lot), units="", bsf="",
                                 envelope_basis=YK_MISSING[dist] + ": units MISSING until a massing convention or the per-parcel read is set", flags="; ".join(fl), owner=p.get("owner"), **{"class": p.get("class")}))
    elif town == "port-chester":
        GEOM = _geom("port-chester")
        for p in par.values():
            dist = (p.get("village_zoning_2025_03") or "").strip(); lot = float(p.get("lot_sf") or 0)
            fl = ["district layer basis: Village zoning layer (Mar 2025)" + ("" if p.get("layers_agree") == "Y" else "; the Mar 2025 and May 2024 village layers DISAGREE on this parcel")]
            if dist in FB_PC:
                r_ = FB_PC[dist]; u, bsf, how = env_fb(r_, GEOM.get(p["printkey"]), lot, r_["st"])
                fl2 = fl + ["building type: the Multi-Family Building type is permitted in this district and takes its height from the district standard (Tables 345.405.J-1 / J-2, Article 4); Mid-Rise (8 stories) and High-Rise (12 stories) caps do not bind it",
                            "district minimum stories and build-to ranges are design constraints, not deducted"]
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis="Village zoning layer 2025-03", county_overlay="", lot_sf=int(lot),
                                 units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(fl2), owner=p.get("owner"), **{"class": p.get("class")}))
            elif dist in PC:
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis="Village zoning layer 2025-03", county_overlay="", lot_sf=int(lot), units="", bsf="",
                                 envelope_basis=f"{PC[dist]}: form-based, no FAR, density or building coverage: units MISSING until a massing convention is set (same class as MVW)", flags="; ".join(fl), owner=p.get("owner"), **{"class": p.get("class")}))
            elif dist == "SD-PMU":
                bsf = 0.81 * lot
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis="Village zoning layer 2025-03", county_overlay="", lot_sf=int(lot), units=math.floor(bsf / DIV), bsf=int(bsf),
                                 envelope_basis="Table 345.405.A-11 (SD-PMU, site-specific former United Hospital site): FAR 0.81 (as-of-right); min nonresidential FAR 8% (L.L. 21-2026) not deducted; 8 stories; coverage 90%", flags="; ".join(fl + ["+0.8 FAR for a $3,000,000 Community Planning and Rehabilitation Fund contribution (cap 1.60) not priced", "Board of Trustees site plan approval"]), owner=p.get("owner"), **{"class": p.get("class")}))
    F = ["printkey", "sbl", "address", "district", "district_basis", "county_overlay", "lot_sf", "units", "bsf", "envelope_basis", "flags", "owner", "class"]
    with atomic_open(P(f"data/{town}_envelope.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, F); w.writeheader(); w.writerows(rows)
    from collections import Counter
    six = [r for r in rows if r["units"] != "" and r["units"] >= 6]
    print(f"{town}: {len(rows)} parcels in multifamily districts; 6+ units as-of-right {len(six)} {dict(Counter(r['district'] for r in six))}; units MISSING {sum(r['units'] == '' for r in rows)}")
for t in (sys.argv[1:] or ["peekskill", "new-rochelle", "port-chester", "yonkers"]): build(t)
