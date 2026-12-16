#!/usr/bin/env python3
"""Nikko's Dec 15 doctrine (relayed by Muse): the $120/$125 screen is a priority, not a discard rule; an ask is a starting
point, not a sale price. Two rules hold structurally on every BOUNTY path, each shown to bite on a seeded violation:

DR1 no code path treats a recorded sale as a verdict input. Bronx briefs price only from a broker-confirmed figure or an
    ask (brief.mjs); the Bronx finder's price is an ask or the DOF proxy, never a deed amount (finder.mjs); town briefs
    cannot take one at all (town_schema.price_fields has no recorded-sale parameter; schema_test TS10 proves the offer
    is identical with and without it).
DR2 no listed site is discarded on price without a works-at figure. Every resolved Bronx listing in listings.csv, whatever
    its screen, stays in the finder (listing band) carrying its $120 works-at figure (ceiling_120); every town finder
    row carrying an ask carries its ceiling and offer.
"""
import csv, glob, inspect, os, re, sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(R, "engine"))
import town_schema as TSC

FAILS = 0
def ok(c, m):
    global FAILS
    print(("PASS  " if c else "FAIL  ") + m); FAILS += 0 if c else 1

# ---------------------------------------------------------------------------------------------------------------- DR1
def price_kinds(src):
    return set(re.findall(r"prices\.push\(\{\s*kind:\s*\"([^\"]+)\"", src))
def deed_priced(src):
    """A finder whose price or reference value reads a deed amount."""
    m = re.search(r"const price = [^;]+;\s*const priceBasis = [^;]+;\s*const ref = [^;]+;", src)
    return (m is None) or bool(re.search(r"deed|lastDeed|amount|document_amt|sale", m.group(0), re.I))
bsrc = open(os.path.join(R, "engine", "brief.mjs")).read()
fsrc = open(os.path.join(R, "engine", "finder.mjs")).read()
kinds = price_kinds(bsrc)
sig = list(inspect.signature(TSC.price_fields).parameters)
ok(kinds == {"broker-confirmed", "ask"} and not deed_priced(fsrc) and not any(re.search("sale|recorded|deed", p) for p in sig),
   f"DR1 no recorded sale is a verdict input: Bronx brief price kinds {sorted(kinds)}; Bronx finder price = ask or DOF proxy, no deed amount; "
   f"town price_fields({', '.join(sig)}) takes no sale")
seeded = bsrc.replace('prices.push({ kind: "ask"', 'prices.push({ kind: "recorded sale", v: 1 }); prices.push({ kind: "ask"', 1)
seeded_f = re.sub(r"const ref = [^;]+;", "const ref = price || deedInfo[0]?.amount || dofTot;", fsrc, count=1)
ok(price_kinds(seeded) != {"broker-confirmed", "ask"} and deed_priced(seeded_f),
   "DR1 negative: a seeded recorded-sale price in the Bronx brief and a seeded deed-amount reference in the finder are both caught")

# ---------------------------------------------------------------------------------------------------------------- DR2
def listing_gaps(listings, finder):
    have = {r["bbls"]: r for r in finder if r["kind"] == "on-market"}
    gaps = []
    for r in listings:
        if (r.get("town") or "").strip().lower() not in ("bronx", "the bronx") or not r.get("bbl_resolved"): continue
        if r.get("screen", "").startswith(("NO RESIDENTIAL", "UNRESOLVED")): continue          # no lawful residential BSF: nothing to price
        f = have.get(r["bbl_resolved"])                     # exact lot set: a package priced as one lot is a gap too
        if not f or not f.get("ceiling_120") or float(f["ceiling_120"]) <= 0: gaps.append(f"{r['address']} ({r.get('screen', '')})")
    return gaps
L = list(csv.DictReader(open(os.path.join(R, "inbox", "listings.csv"))))
F = list(csv.DictReader(open(os.path.join(R, "data", "finder_candidates.csv"))))
gaps = listing_gaps(L, F)
over = [r for r in L if (r.get("screen") or "").startswith("FAIL")]
tgaps, tn = [], 0
for p in glob.glob(os.path.join(R, "data", "town_finder_*.csv")):
    for r in csv.DictReader(open(p)):
        if r.get("ask"):
            tn += 1
            if not (r.get("ceiling") and r.get("offer")): tgaps.append(f"{os.path.basename(p)}:{r.get('address')}")
ok(not gaps and not tgaps,
   f"DR2 no listed site is discarded on price: every priceable resolved Bronx listing, on its full lot set ({sum(1 for r in L if r.get('bbl_resolved'))} resolved, {len(over)} screening over $125) is in the finder with its $120 works-at figure; "
   f"all {tn} town rows with an ask carry ceiling and offer (gaps: {(gaps + tgaps)[:3] or 'none'})")
drop = next((r["bbl_resolved"] for r in over), None) or next(r["bbl_resolved"] for r in L if r.get("bbl_resolved") and not r.get("screen", "").startswith(("NO RESIDENTIAL", "UNRESOLVED")))
ok(bool(listing_gaps(L, [r for r in F if r["bbls"] != drop])),
   f"DR2 negative: a seeded finder that drops one over-screen listing ({drop}) is caught")

print(f"DOCTRINE TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
