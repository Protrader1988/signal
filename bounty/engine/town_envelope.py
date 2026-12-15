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
        if u2 < u: u = u2; bsf = u * DIV
        how += f"; units capped at {per:,} SF of {'net ' if r.get('net') else ''}land per unit"
    return u, bsf, f"{r['cite']}: {how}" + (f"; {r['note']}" if r.get("note") else "")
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
        for p in par.values():
            dist = (p.get("district") or "").strip(); lot = float(p.get("lot_sf") or 0)
            fl = [f"district source: {p.get('district_source')} (City zoning layer, Muse-verified 2026-12-09)"]
            if dist in YK:
                u, bsf, how = env_far(YK[dist], lot)
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=p.get("district_source"), county_overlay="", lot_sf=int(lot),
                                 units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(fl + ["min apartment 350 SF (Table 43-3)"]), owner=p.get("owner"), **{"class": p.get("class")}))
            elif dist in YK_MISSING:
                rows.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=dist, district_basis=p.get("district_source"), county_overlay="", lot_sf=int(lot), units="", bsf="",
                                 envelope_basis=YK_MISSING[dist] + ": units MISSING until a massing convention or the per-parcel read is set", flags="; ".join(fl), owner=p.get("owner"), **{"class": p.get("class")}))
    elif town == "port-chester":
        for p in par.values():
            dist = (p.get("village_zoning_2025_03") or "").strip(); lot = float(p.get("lot_sf") or 0)
            fl = ["district layer basis: Village zoning layer (Mar 2025)" + ("" if p.get("layers_agree") == "Y" else "; the Mar 2025 and May 2024 village layers DISAGREE on this parcel")]
            if dist in PC:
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
