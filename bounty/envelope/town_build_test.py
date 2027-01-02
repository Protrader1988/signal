"""TB1-TB6: towns built Dec 13 (New Rochelle, Peekskill, Port Chester, Yonkers): own code, district by district, section-cited; Nikko's
pricing only; HELD for Muse. Reads the outputs written by this run's town_price.py (run by town_price_test.py)."""
import csv, glob, json, os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
for s in (["town_envelope.py"], ["town_price.py", "new-rochelle", "peekskill", "port-chester", "yonkers"]):
    subprocess.run([sys.executable, os.path.join(R, "engine", s[0])] + s[1:], check=True, capture_output=True)
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
T = ("new-rochelle", "peekskill", "port-chester", "yonkers")
B = {t: {os.path.basename(f): open(f).read() for f in glob.glob(os.path.join(R, "data", "town_briefs", t, "*.md"))} for t in T}
F = {t: list(csv.DictReader(open(os.path.join(R, "data", f"town_finder_{t}.csv")))) if os.path.exists(os.path.join(R, "data", f"town_finder_{t}.csv")) else [] for t in T}
CITED = {"new-rochelle": set(json.load(open(os.path.join(R, "rules/expansion/towns/new-rochelle_pack.json")))["district_ledger"]["read_and_cited"]),
         "peekskill": set(json.load(open(os.path.join(R, "rules/expansion/towns/peekskill_pack.json")))["district_ledger"]["read_and_cited"]),
         "port-chester": set(json.load(open(os.path.join(R, "rules/expansion/towns/port-chester_pack.json")))["district_ledger"]["read_and_cited"]),
         "yonkers": set(json.load(open(os.path.join(R, "rules/yonkers_draft.json")))["district_ledger"]["read_and_cited"])}
allb = [(t, x) for t in T for x in B[t].values()]
dist = lambda x: re.search(r"District (.+?); basis", x).group(1)
incited = lambda t, d: d in CITED[t] or any(re.search(rf"\({re.escape(d)}\)$", k) for k in CITED[t])
ok(all(B[t] for t in T) and all(incited(t, dist(x)) for t, x in allb), "TB1 every brief sits in a district the town's verified ledger reads and cites (" + ", ".join(f"{t} {len(B[t])}" for t in T) + ")")
ok(all(re.search(r"(§\s?\d|Table 3?4?5?\.?\d|Table 43-|331 Att\.)", x.split("## 2.")[1].split("## 3.")[0]) for t, x in allb), "TB2 every envelope line is section-cited to the town's own code")
def _acc(x):
    """The offer ladder (Nikko, Jan 2, 2027; no ceiling): offer range $80-$120 and every step $80-$150/BSF recomputed from the printed BSF."""
    c = re.search(r"- Offer range: \$([\d,]+)\u2013\$([\d,]+) \(([\d,]+) lawful BSF \u00d7 \$80\u2013\$120\)", x)
    if not c or "- Price lines: " not in x: return False
    b = float(c.group(3).replace(",", "")); v = lambda g: float(g.replace(",", ""))
    if abs(v(c.group(1)) - 80 * b) > 1 or abs(v(c.group(2)) - 120 * b) > 1: return False
    for k in (80, 90, 100, 110, 120, 130, 140, 150):
        s_ = re.search(rf"- Ladder · \${k}/BSF[^:]*: \$([\d,]+)", x)
        if not s_ or abs(v(s_.group(1)) - k * b) > 1: return False
    return not re.search(r"screen: (PASS|FAIL)|^- TDC|^- All-in|Acquisition|approvals (not )?in hand|- Offer: |standard offer|offers? at \$12[05]|Ceiling \(max\)|Opening offer", x, re.M) and ("- Active ask: $" in x or "- No active ask: off-market, no price input" in x)
ok(all(_acc(x) for t, x in allb) and not any(re.search("equaliz", x, re.I) for t, x in allb) and all("$200 is a floor" in x for t, x in allb), f"TB3 Nikko's offer ladder (Jan 2, 2027; no ceiling): offer range $80-$120 and every step $80-$150/BSF on every brief, recomputed; active asks only ({sum('- Active ask: $' in x for t, x in allb)}), recorded sales display-only ({sum('- Recorded sale ' in x for t, x in allb)}); no PASS/FAIL, TDC or all-in; no equalization")
X = json.load(open(os.path.join(R, "data", "town_exclusions.json")))
ok(all(not re.search(r"property class 411;", x) for t, x in allb) and all(t in X and "existing_apartment_buildings_411" in X[t] for t in T + ("white-plains", "mount-vernon")), "TB7 existing apartment buildings (class 411) excluded from every town universe (Nikko, Dec 13); excluded count per town: " + ", ".join(f"{t} {X[t]['existing_apartment_buildings_411']}" for t in ("white-plains", "mount-vernon") + T if t in X))
REL = json.load(open(os.path.join(R, "rules", "expansion", "towns", "town_release.json")))
FBH = {t: set(REL[t].get("form_based", {}).get("districts", [])) if REL[t].get("form_based", {}).get("held") else set() for t in T}
def _fb(t, r): return r["district"] in FBH[t]
ok(all(REL[t]["schema_conversion"].get("released") and not REL[t]["schema_conversion"].get("held") and REL[t]["schema_conversion"].get("released_by") == "Nikko" for t in T)
   and all(r["status"] == ("HELD for Muse verification (form-based massing)" if _fb(t, r) else "LIVE (released 2026-12-15)") for t in T for r in F[t])
   and all(("**HELD: not live until Muse verifies" in x and "form-based massing convention" in x) if "HELD" in x else ("**LIVE: released by Nikko on 2026-12-15" in x) for t, x in allb),
   "TB4 schema conversion released (Nikko, Dec 15): every New Rochelle, Yonkers, Peekskill and Port Chester brief and finder row LIVE, except the form-based rows of Dec 17 (Yonkers D-MX / UR-HD / L-MX, Port Chester CD), which are HELD for Muse's verification of the massing convention: " + ", ".join(f"{t} {sum(_fb(t, r) for r in F[t])} held" for t in T))
ok(all(re.search(r"- Parking: .*in spaces", x) and "$" not in [l for l in x.splitlines() if l.startswith("- Parking:")][0] for t, x in allb) and all("Inclusionary:" in x for t, x in allb), "TB5 parking in spaces only (no dollars); inclusionary rule (or its MISSING) printed")
env = {t: list(csv.DictReader(open(os.path.join(R, "data", f"{t}_envelope.csv")))) for t in T}
miss = {t: sum(1 for e in env[t] if e["units"] == "") for t in T}
ok(all(("units MISSING" in e["envelope_basis"] or "below the" in e["envelope_basis"]) for t in T for e in env[t] if e["units"] == ""), "TB6 parcels with no computable envelope are named, not priced: " + ", ".join(f"{t} {miss[t]}" for t in T) + " (form-based districts await a massing convention)")
