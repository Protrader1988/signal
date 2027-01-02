# SC1: every standing correction holds in every stored copy of listing data.
import csv, json, os, re
ROOT = os.path.join(os.path.dirname(__file__), "..")
C = json.load(open(os.path.join(ROOT, "rules", "standing_corrections.json")))["corrections"]
L = list(csv.DictReader(open(os.path.join(ROOT, "inbox", "listings.csv"), encoding="utf-8")))
S = json.load(open(os.path.join(ROOT, "data", "feasibility_sites.json")))["sites"]
key = lambda a, t: re.sub(r"[^A-Z0-9]", "", f"{a}|{t}".upper())
bad = 0
for c in C:
    k = key(c["match"]["address"], c["match"].get("town", ""))
    rows = [r for r in L if key(r.get("address", ""), r.get("town", "")) == k]
    sites = [s for s in S if key(s.get("address", ""), s.get("muni", "")) == k]
    for f, v in c["set"].items():
        for r in rows:
            if str(r.get(f, "")).replace(",", "") != str(v):
                bad += 1; print(f"FAIL  SC1 {c['id']}: listings.csv {f}={r.get(f)} (correction {v})")
        if f == "price":
            for s in sites:
                if float(s.get("ask") or 0) != float(v):
                    bad += 1; print(f"FAIL  SC1 {c['id']}: feasibility_sites.json ask={s.get('ask')} (correction {v})")
    if c.get("verdict"):
        for r in rows:
            want = c["verdict"]
            if want in ("OVER-ASK", "PASS") and r.get("price_per_bsf"):   # a pre-Dec-18 verdict: the band now follows the $/BSF at ask against the offer range and screen (Jan 2, 2027)
                q = float(r["price_per_bsf"]); want = "OFFERABLE" if q <= 120 else "IN-SCREEN" if q <= 150 else "OVER-SCREEN"
            if r.get("screen") and not r["screen"].startswith(want):
                bad += 1; print(f"FAIL  SC1 {c['id']}: listings.csv screen={r['screen']} (correction verdict {c['verdict']})")
    if not bad: print(f"PASS  SC1 {c['id']}: {len(rows)} listings row(s), {len(sites)} site record(s) carry the correction")
