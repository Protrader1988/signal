"""Ledger key test: every status.csv BBL must be the BBL of record for its address, i.e. agree with
  (1) the Bronx snapshot address index (MapPLUTO exact address or DOF house-number range), and
  (2) any BBL that listings.csv / offmarket.csv / zoning.csv carry for the same address.
A key error (right evidence, wrong BBL) fails the workflow instead of shipping. Run: python bounty/envelope/ledger_test.py"""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "snapshot"))
from lookup import Resolver, split_address  # noqa: E402
R = Resolver()
key = lambda a: (lambda n, s: (n[0], s) if n else None)(*split_address(a))
records = {}
for fn, bcols in (("listings.csv", ("url", "notes", "bbl_resolved")), ("offmarket.csv", ("url",)), ("zoning.csv", ("parcel_id",))):
    for r in csv.DictReader(open(os.path.join(ROOT, "inbox", fn), encoding="utf-8")):
        k = key(r.get("address"))
        bb = sorted({b for c in bcols for b in re.findall(r"(?<!\d)2\d{9}(?!\d)", r.get(c) or "")})
        if k and bb: records.setdefault(k, []).append((fn, bb))
fails = 0
for i, r in enumerate(csv.DictReader(open(os.path.join(ROOT, "inbox", "status.csv"), encoding="utf-8")), start=2):
    b, a = r["bbl"], r["address"]
    probs = []
    if not re.fullmatch(r"2\d{9}", b or ""): probs.append(f"BBL '{b}' is not a Bronx BBL")
    hit = R.resolve(a)
    if hit and hit["method"] in ("exact", "dof-range") and hit["bbl"] != b and b not in (records.get(key(a)) or [("", [])])[0][1]:
        probs.append(f"address resolves to {hit['bbl']} ({hit['matched']})")
    for fn, bb in records.get(key(a), []):
        if b not in bb: probs.append(f"{fn} carries {', '.join(bb)} for this address")
    if b in R.pluto and key(a) and key(R.pluto[b]["Address"]) and key(R.pluto[b]["Address"])[1] != key(a)[1] and not records.get(key(a)):
        probs.append(f"BBL {b} is {R.pluto[b]['Address']} in MapPLUTO")
    print(("FAIL  " if probs else "PASS  ") + f"status.csv line {i}: {a} -> {b}" + (f"  — {'; '.join(probs)}" if probs else ""))
    fails += bool(probs)
print("\nLEDGER KEYS " + ("PASS" if not fails else f"FAIL ({fails})"))
sys.exit(1 if fails else 0)
