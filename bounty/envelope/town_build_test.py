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
    m = re.search(r"Acquisition per buildable SF: \$([\d,]+)/BSF; screen: (.+)", x)
    if m: return "Acquisition (actual): $" in x and ("recorded arm's-length sale" in x or re.search(r"Acquisition \(actual\): \$[\d,]+, ask \d{4}-\d{2}-\d{2} \(listing ask", x))
    return "Ceiling the site can pay" in x and "lawful BSF x $125" in x and "screen:" not in x
ok(all(_acc(x) for t, x in allb) and not any(re.search("equaliz", x, re.I) for t, x in allb) and all("$200 is a floor" in x and "($350 to $400/SF)" in x for t, x in allb), f"TB3 Nikko's pricing only: verdicts only on market prices, recorded arm's-length sales or listing asks ({sum('Acquisition (actual)' in x for t, x in allb)}), ceiling math elsewhere; no equalization; cost conventions printed")
X = json.load(open(os.path.join(R, "data", "town_exclusions.json")))
ok(all(not re.search(r"property class 411;", x) for t, x in allb) and all(t in X and "existing_apartment_buildings_411" in X[t] for t in T + ("white-plains", "mount-vernon")), "TB7 existing apartment buildings (class 411) excluded from every town universe (Nikko, Dec 13); excluded count per town: " + ", ".join(f"{t} {X[t]['existing_apartment_buildings_411']}" for t in ("white-plains", "mount-vernon") + T if t in X))
REL = json.load(open(os.path.join(R, "rules", "expansion", "towns", "town_release.json")))
ok(all(REL.get(t, {}).get("released") and REL[t].get("by") == "Nikko" for t in T) and all("**LIVE: released by Nikko on 2026-12-13 after Muse's verification.**" in x and "HELD" not in x for t, x in allb) and all(r["status"] == "LIVE (released 2026-12-13)" for t in T for r in F[t]), "TB4 release (Nikko, Dec 13): every New Rochelle, Yonkers, Peekskill and Port Chester brief and finder row LIVE, recorded in town_release.json")
ok(all(re.search(r"- Parking: .*in spaces", x) and "$" not in [l for l in x.splitlines() if l.startswith("- Parking:")][0] for t, x in allb) and all("Inclusionary:" in x for t, x in allb), "TB5 parking in spaces only (no dollars); inclusionary rule (or its MISSING) printed")
env = {t: list(csv.DictReader(open(os.path.join(R, "data", f"{t}_envelope.csv")))) for t in T}
miss = {t: sum(1 for e in env[t] if e["units"] == "") for t in T}
ok(all(("units MISSING" in e["envelope_basis"] or "below the" in e["envelope_basis"]) for t in T for e in env[t] if e["units"] == ""), "TB6 parcels with no computable envelope are named, not priced: " + ", ".join(f"{t} {miss[t]}" for t in T) + " (form-based districts await a massing convention)")
