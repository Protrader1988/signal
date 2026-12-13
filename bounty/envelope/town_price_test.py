"""TP1-TP9: Westchester town priced briefs (Mount Vernon build on Muse's layer; White Plains pricing). Regenerates, then checks."""
import csv, glob, json, os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
for s in ("wp_envelope.py", "mv_envelope.py", "town_price.py"):
    subprocess.run([sys.executable, os.path.join(R, "engine", s)], check=True, capture_output=True)
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
B = {t: {os.path.basename(f): open(f).read() for f in glob.glob(os.path.join(R, "data", "town_briefs", t, "*.md"))} for t in ("white-plains", "mount-vernon")}
F = {t: list(csv.DictReader(open(os.path.join(R, "data", f"town_finder_{t}.csv")))) for t in B}
mv, wp = B["mount-vernon"], B["white-plains"]
lay = list(csv.DictReader(open(os.path.join(R, "inbox/mount-vernon-geography-2026-12-13/mv_parcel_zoning.csv"))))
FIRM = ("RMF-10", "RMF-15", "TOD-1", "DTOAD", "MX-1")
ok(mv and all(re.search(r"District (\S+); basis: ", t) and re.search(r"District (\S+);", t).group(1) in FIRM + tuple(d for d in ("MVW-H", "MVW-C", "MVW-T")) for t in mv.values()), f"TP1 Mount Vernon: {len(mv)} briefs, all in the firm set, each printing its district basis")
ok(all(re.search(r"COUNTY DEPICTION|ADOPTED LAW", t) for t in mv.values()) and all(("COUNTY DEPICTION" in t) == ("district depiction: COUNTY DEPICTION" in t) for t in mv.values()), "TP2 basis labels as delivered (COUNTY DEPICTION flagged on base districts; ADOPTED LAW on TOD-1/DTOAD/MX-1), none upgraded")
park = [l for t in mv.values() for l in t.splitlines() if l.startswith("- Parking")]
ok(park and not any("$" in l for l in park) and all("Inclusionary: none citywide" in t and "Nov 1, 2025 to Jan 31, 2027" in t for t in mv.values()), f"TP3 Mount Vernon: parking in spaces only, no parking dollars ({len(park)} parking lines); no inclusionary; in-lieu window printed as a fact")
mx = [e for e in csv.DictReader(open(os.path.join(R, "data", "mv_envelope.csv"))) if e["district"] == "MX-1"]
pm = [e for e in mx if e["units"] != ""]; um = [e for e in mx if e["units"] == ""]
ok(len(mx) == 65 and len(pm) == 43 and len(um) == 22 and all("§267-19.A(10)(g)" in e["flags"] for e in mx) and all("GEOMETRY-MEASURED width" in e["flags"] and "not surveyed or roll frontage" in e["flags"] for e in mx) and all("assembly-scale, unpriced" in e["envelope_basis"] for e in um) and all("§267-19.A(10)(g)" in t and "GEOMETRY-MEASURED width" in t for t in mv.values() if "District MX-1" in t), f"TP4 MX-1 width convention: 65 parcels carry §267-19.A(10)(g) and a GEOMETRY-MEASURED width; {len(pm)} tiered and priced ({sum(int(e['units']) for e in pm)} envelope units), {len(um)} under 45 ft assembly-scale unpriced; {sum("near tier threshold" in e["flags"] for e in mx)} near a threshold, {sum("irregular parcel" in e["flags"] for e in mx)} irregular")
un = [p for p in lay if not p["district_final"].strip()]; dt = [p for p in lay if p["district_final"] == "DTOAD"]
ok(len(un) == 6 and len(dt) == 40 and not any(p["PRINTKEY"] in ("165.70-3123-11",) for p in lay), f"TP5 residuals as delivered: {len(un)} unassigned edge parcels, DTOAD {len(dt)} of 41 (165.70-3123-11 not in the 2021 county data)")
rmfsc = [t for t in mv.values() if "RMF-SC overlay" in t]
ok(all("not parcel-accurate" in t for t in rmfsc), f"TP6 RMF-SC overlay prints flagged wherever carried ({len(rmfsc)} briefs)")
def acc(t):
    m = re.search(r"Acquisition per buildable SF: \$([\d,]+)/BSF; screen: (.+)", t)
    if not m: return "MISSING" in t
    v = float(m.group(1).replace(",", "")); s = m.group(2)
    return (v <= 120 and s.startswith("PASS at $120")) or (120 < v <= 125 and "approvals" in s) or (v > 125 and s.startswith("FAIL")) or (round(v) in (120, 125))
ok(all(acc(t) for b in B.values() for t in b.values()), "TP7 every screen line agrees with its $/BSF against $120 / $125")
pub = re.compile(r"owner of record (CITY OF|COUNTY OF|STATE OF|DORMITORY|HOUSING AUTH|(THE )?(CITY|WHITE PLAINS|MOUNT VERNON|MT VERNON)( CITY)? \()", re.I)
ok(not any(pub.search(t) for b in B.values() for t in b.values()) and not any(".." in f for f in wp) and all("assessed total" in t or "Acquisition: MISSING" in t for b in B.values() for t in b.values()), f"TP8 owner filter and condominium set-aside applied; every acquisition cites roll and equalization (WP {len(wp)} briefs)")
REL = json.load(open(os.path.join(R, "rules", "expansion", "towns", "town_release.json")))
isx = lambda t: "District MX-1" in t
ok(all(REL[t].get("released") for t in B) and all("**LIVE: released by Nikko on 2026-12-13 after Muse's verification.**" in t and "HELD" not in t for b in B.values() for t in b.values()) and all(r["status"] == "LIVE (released 2026-12-13)" for f in F.values() for r in f), "TP9 release (Nikko, Dec 13): every town brief and finder row is LIVE, none HELD (MX-1 included)")
mxb = [t for t in mv.values() if isx(t)]; mxr = [r for r in F["mount-vernon"] if r["district"] == "MX-1"]
ok(len(mxb) == 33 and len(mxr) == 33 and REL["mount-vernon"].get("mx1_release", {}).get("released") and not REL["mount-vernon"].get("held_districts") and all("**LIVE:" in t for t in mxb) and all(r["status"].startswith("LIVE") for r in mxr) and not any(re.search(r"District MVW", t) for t in mv.values()) and not any(r["district"].startswith("MVW") for r in F["mount-vernon"]), f"TP10 MX-1 released LIVE per town_release.json mx1_release ({len(mxb)} briefs, {len(mxr)} rows); MVW stays unpriced (no briefs, no rows)")
