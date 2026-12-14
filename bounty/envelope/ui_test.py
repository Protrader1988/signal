"""UI1-UI4: BOUNTY Finder v1 interface acceptance (spec §6). Rebuilds data.json from the platform outputs, then checks it."""
import csv, json, os, re, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
subprocess.run([sys.executable, os.path.join(R, "ui", "build_ui.py")], check=True, capture_output=True)
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
D = json.load(open(os.path.join(R, "ui", "out", "data.json")))
for _f in D.get("xshards", []):
    _a = json.load(open(os.path.join(R, "ui", "out", _f)))
    D["lots"] += [{k: (_a["tab"][v["$"]] if isinstance(v, dict) and "$" in v else v) for k, v in l.items()} for l in _a["lots"]]
L = D["lots"]
T = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "yonkers": "Yonkers", "peekskill": "Peekskill", "port-chester": "Port Chester"}
import glob as _g
for _p in sorted(_g.glob(os.path.join(R, "data", "town_build_*.json"))): T[os.path.basename(_p)[11:-5]] = json.load(open(os.path.join(R, "rules", "expansion", "towns", os.path.basename(_p)[11:-5] + "_rules.json")))["town"]
rows = [(t, r) for t in T for r in csv.DictReader(open(os.path.join(R, "data", f"town_finder_{t}.csv")))]
by = {(l["tk"], l["key"]): l for l in L}
keys = {}
for l in L: keys.setdefault(l["key"].lower(), []).append(l)
ok(all((t, r["printkey"]) in by for t, r in rows) and all(len(v) == 1 for v in keys.values()), f"UI1 every finder row is reachable from search by its print key ({len(rows)} town rows + {sum(1 for l in L if l['tk'] == 'bronx')} Bronx briefs; print keys unique across towns)")
ok(all(by[(t, r["printkey"])]["units"] == int(r["units"]) and by[(t, r["printkey"])]["bsf"] == int(r["bsf"]) and by[(t, r["printkey"])]["status"] == r["status"] for t, r in rows), "UI2 every lot page carries its finder row's units, BSF and status unchanged")
page = open(os.path.join(R, "ui", "out", "index.html")).read()
ok("!/HELD/.test(l.status)" in page and "/^READ/.test(l.gate||'')" in page, "UI3 Decide excludes HELD sites and NYC lots without a live map read (rule in the page's Decide filter)")
ok("Not in the platform's searchable files: nothing matches" in page and "fetch('tracked.json')" in page and "fetch('data.json')" in page and "fetch('dev_names.json')" in page and not re.search(r"https?://(?!github\.com/Protrader1988|fonts\.g)", re.sub(r"\$\{esc\(x\.link\)\}", "", page)), "UI4 the helper answers only from data.json and the owner / developer index files (the platform's own outputs) and says 'Not in the platform' otherwise; no outside data source")
# UI5-UI6 (Dec 13 rebuild): owner / developer index and address normalization
import glob, subprocess as sp
sys.path.insert(0, os.path.join(R, "ui"))
from names_addr import CASES, MATCH_CASES, NAME_CASES, addr_match, name_match, norm_addr, norm_name
N = json.load(open(os.path.join(R, "ui", "out", "dev_names.json"))); NN = [norm_name(x) for x in N["names"]]
recs = [r for f in glob.glob(os.path.join(R, "ui", "out", "dev_r*.json")) for r in json.load(open(f))]
cnt = {k: sum(1 for r in recs if k in NN[r[0]]) for k in ("LUMAJ", "TINAJ", "RROKU", "WESTORCHARD")}
ok(all(cnt.values()) and len(N["src"]) >= 5, f"UI5 owner / developer index: {len(NN):,} names, {len(recs):,} records from {len(N['src'])} sources; the best-known names return records: " + ", ".join(f"{k} {v}" for k, v in cnt.items()))
js = re.search(r"(const ORD=.*?const normName=[^\n]*\n)", page, re.S).group(1)
addrs = [c[0] for c in CASES] + [l["addr"] for l in L[::25]]
outj = json.loads(sp.run(["node", "-e", js + "\nconsole.log(JSON.stringify(" + json.dumps(addrs) + ".map(normAddr)))"], capture_output=True, text=True).stdout)
ok(all(norm_addr(a) == b for a, b in CASES) and outj == [norm_addr(a) for a in addrs] and all(l["na"] == norm_addr(l["addr"]) for l in L), f"UI6 address normalization: the fixed cases pass, and the page's JS gives the same result as the builder on {len(addrs)} addresses (MV ',E' style, ordinals, SO/SOUTH, AV/AVENUE)")
js2 = re.search(r"(const addrMatch=.*?\nconst nameMatch=[^\n]*\n)", page, re.S).group(1)
mj = json.loads(sp.run(["node", "-e", js + js2 + "\nconsole.log(JSON.stringify([" + json.dumps(MATCH_CASES) + ".map(([q,l])=>addrMatch(normAddr(q),normAddr(l)))," + json.dumps(NAME_CASES) + ".map(([q,x])=>nameMatch(q,x))]))"], capture_output=True, text=True).stdout)
py = [[addr_match(norm_addr(q), norm_addr(l)) for q, l, _ in MATCH_CASES], [name_match(q, x) for q, x, _ in NAME_CASES]]
want = [[e for *_, e in MATCH_CASES], [e for *_, e in NAME_CASES]]
ok(py == want and mj == want, f"UI7 address and name matching: {len(MATCH_CASES)} address cases ('8 First Ave' finds the roll's '8 FIRST AV ,S'; a wrong house number does not) and {len(NAME_CASES)} name cases ('Marsha Jackson' finds 'JACKSON, MARSHA') give the expected result in the builder and identically in the page's JS")
