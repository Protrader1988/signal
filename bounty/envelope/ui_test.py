"""UI1-UI4: BOUNTY Finder v1 interface acceptance (spec §6). Rebuilds data.json from the platform outputs, then checks it."""
import csv, json, os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
subprocess.run([sys.executable, os.path.join(R, "ui", "build_ui.py")], check=True, capture_output=True)
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
D = json.load(open(os.path.join(R, "ui", "out", "data.json")))
L = D["lots"]
T = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "yonkers": "Yonkers", "peekskill": "Peekskill", "port-chester": "Port Chester"}
rows = [(t, r) for t in T for r in csv.DictReader(open(os.path.join(R, "data", f"town_finder_{t}.csv")))]
by = {(l["tk"], l["key"]): l for l in L}
keys = {}
for l in L: keys.setdefault(l["key"].lower(), []).append(l)
ok(all((t, r["printkey"]) in by for t, r in rows) and all(len(v) == 1 for v in keys.values()), f"UI1 every finder row is reachable from search by its print key ({len(rows)} town rows + {sum(1 for l in L if l['tk'] == 'bronx')} Bronx briefs; print keys unique across towns)")
ok(all(by[(t, r["printkey"])]["units"] == int(r["units"]) and by[(t, r["printkey"])]["bsf"] == int(r["bsf"]) and by[(t, r["printkey"])]["status"] == r["status"] for t, r in rows), "UI2 every lot page carries its finder row's units, BSF and status unchanged")
page = open(os.path.join(R, "ui", "out", "index.html")).read()
ok("!/HELD/.test(l.status)" in page and "/^READ/.test(l.gate||'')" in page, "UI3 Decide excludes HELD sites and NYC lots without a live map read (rule in the page's Decide filter)")
ok("Not in the platform: nothing in the finder files, briefs, release record or leads matches" in page and "fetch('data.json')" in page and not re.search(r"https?://(?!github\.com/Protrader1988|fonts\.g)", re.sub(r"\$\{esc\(x\.link\)\}", "", page)), "UI4 the helper answers only from data.json (the platform's own outputs) and says 'Not in the platform' otherwise; no outside data source")
