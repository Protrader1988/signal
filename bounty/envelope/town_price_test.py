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
ok(mv and all(re.search(r"District (.+?); basis: ", t) and re.search(r"District (.+?); basis", t).group(1) in FIRM + ("MVW-H", "MVW-H (NC)", "MVW-C", "MVW-T", "MVW-T (NC)") for t in mv.values()), f"TP1 Mount Vernon: {len(mv)} briefs, all in the firm set, each printing its district basis")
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
    bsf = float(re.search(r"([\d,]+) SF buildable", t).group(1).replace(",", ""))
    m = re.search(r"Acquisition per buildable SF: \$([\d,]+)/BSF; screen: (.+)", t)
    if m:   # a verdict only on an actual recorded price
        v = float(m.group(1).replace(",", "")); sc = m.group(2)
        return "Acquisition (actual): $" in t and ("recorded arm's-length sale" in t or "(listing ask" in t) and ((v <= 120 and sc.startswith("PASS at $120")) or (120 < v <= 125 and "approvals" in sc) or (v > 125 and sc.startswith("FAIL")) or round(v) in (120, 125))
    c = re.search(r"Ceiling the site can pay: ([\d,]+) lawful BSF x \$125 = \$([\d,]+) maximum land", t)
    return bool(c) and abs(float(c.group(2).replace(",", "")) - 125 * float(c.group(1).replace(",", ""))) < 1 and "Acquisition: NO ACTUAL PRICE" in t and "screen:" not in t
allb = [t for b in B.values() for t in b.values()]
ok(all(acc(t) for t in allb) and not any(re.search(r"equaliz", t, re.I) for t in allb) and not any("Property class 411" in t or "property class 411;" in t for t in allb) and all(re.search(r"- Assessed value: (assessed total \$[\d,]+ on the NYS .* \(reference only; not a price; no verdict rests on it\)|assessed value not on the roll)", t) for t in allb), f"TP7 pricing on Nikko's numbers only: verdicts only on actual recorded prices ({sum('Acquisition (actual)' in t for t in allb)}), ceiling math (lawful BSF x $125) on the rest ({sum('Ceiling the site can pay' in t for t in allb)}); no equalization proxy; assessed value a labeled reference line only")
ok(all("$200 is a floor" in t and "($350 to $400/SF)" in t for t in allb), "TP7b hard cost $200-250/SF with the $200 floor and TDC $350-400/SF on every brief")
pub = re.compile(r"owner of record (CITY OF|COUNTY OF|STATE OF|DORMITORY|HOUSING AUTH|(THE )?(CITY|WHITE PLAINS|MOUNT VERNON|MT VERNON)( CITY)? \()", re.I)
ok(not any(pub.search(t) for b in B.values() for t in b.values()) and not any(".." in f for f in wp) , f"TP8 owner filter and condominium set-aside applied (WP {len(wp)} briefs)")
REL = json.load(open(os.path.join(R, "rules", "expansion", "towns", "town_release.json")))
isw = lambda t: bool(re.search(r"District MVW", t))
nonw = [t for t in allb if not isw(t)]
ok(all(REL[t].get("released") for t in B) and all("**LIVE: released by Nikko on 2026-12-13 after Muse's verification.**" in t and (("Re-pricing 2026-12-13" in t and "HELD for Muse's verification" in t) if REL[tw]["repricing"].get("held") else "HELD" not in t) for tw in B for t in B[tw].values() if not isw(t)) and all(r["status"].startswith("LIVE (released 2026-12-13)") for f in F.values() for r in f if not r["district"].startswith("MVW")), f"TP9 towns' release stands ({len(nonw)} non-MVW briefs LIVE); the Dec 13 re-pricing (recorded sales, class-411 exclusion) follows town_release.json: released LIVE, or marked HELD while held")
mxb = [t for t in mv.values() if "District MX-1" in t]; mxr = [r for r in F["mount-vernon"] if r["district"] == "MX-1"]
ok(len(mxb) == len(mxr) and len(mxb) > 0 and REL["mount-vernon"].get("mx1_release", {}).get("released") and all("**LIVE:" in t for t in mxb), f"TP10 MX-1 release recorded and standing ({len(mxb)} briefs, {len(mxr)} rows LIVE)")
wb = [t for t in mv.values() if isw(t)]; wr = [r for r in F["mount-vernon"] if r["district"].startswith("MVW")]
we = [e for e in csv.DictReader(open(os.path.join(R, "data", "mv_envelope.csv"))) if e["district"].startswith("MVW") and e["units"]]
perm = {"MVW-H": ("mixed-use", "tower"), "MVW-H (NC)": ("multifamily apartment", "tower"), "MVW-C": ("mixed-use",), "MVW-T": ("multifamily apartment",), "MVW-T (NC)": ("multifamily apartment", "tower")}
okf = all(any(f"§267-19B(5)" in e["envelope_basis"] and p in e["envelope_basis"].split(":")[0] for p in perm[e["district"]]) for e in we)
okcaps = all("floor-area cap at the" in e["envelope_basis"] and "open-space cap at that plate" in e["envelope_basis"] for e in we)
okcode = all(("tower on podium: 15 stories" in e["envelope_basis"] and "130 SF/unit" in e["envelope_basis"]) or ("multifamily apartment: 6 stories" in e["envelope_basis"]) or ("mixed-use building: 5 stories" in e["envelope_basis"]) for e in we)
ok(wb and len(wb) == len(wr) and okf and okcaps and okcode and REL["mount-vernon"]["mvw"].get("held") is False and not REL["mount-vernon"]["held_districts"] and all("**LIVE:" in t and "HELD" not in t for t in wb) and all(r["status"] == "LIVE (released 2026-12-13)" for r in wr) and all("§267-19.B(8)" in t for t in wb), f"TP11 MVW on the §267-19B code text: only permitted forms per district, both caps printed, tower 15 st / 85% / 130 SF open space ({sum('tower on podium:' in e['envelope_basis'] for e in we)} tower-governed), MFA 6 st, mixed-use 5 st; {len(wb)} briefs released LIVE")
