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
    src = re.sub(r"//[^\n]*", "", src)   # line comments are not code
    m = re.search(r"const price = [^;]+;\s*const priceBasis = [^;]+;\s*const ref = [^;]+;", src)
    return (m is None) or bool(re.search(r"deed|lastDeed|amount|document_amt|sale", m.group(0), re.I))
bsrc = open(os.path.join(R, "engine", "brief.mjs")).read()
fsrc = open(os.path.join(R, "engine", "finder.mjs")).read()
kinds = price_kinds(bsrc)
sig = list(inspect.signature(TSC.price_fields).parameters)
ok(kinds == {"broker-confirmed", "ask"} and not deed_priced(fsrc) and not any(re.search("sale|recorded|deed", p) for p in sig),
   f"DR1 no recorded sale is a verdict input: Bronx brief price kinds {sorted(kinds)}; Bronx finder price = the ask alone, no deed amount and (Dec 17) no DOF proxy; "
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
over = [r for r in L if (r.get("screen") or "").startswith("OVER-ASK")]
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

# --------------------------------------------------------------------------------------------- DR3-DR6 (Nikko, Dec 17)
import json
BR = list(csv.DictReader(open(os.path.join(R, "data", "briefs", "briefs.csv"))))
MD = {os.path.basename(p): open(p).read() for p in glob.glob(os.path.join(R, "data", "briefs", "*.md"))}
APPR = {r["printkey"] for r in (csv.DictReader(open(os.path.join(R, "inbox", "approvals_in_hand.csv"))) if os.path.exists(os.path.join(R, "inbox", "approvals_in_hand.csv")) else []) if re.search("bronx", r.get("town", ""), re.I) and r.get("source", "").strip()}
def label_bad(briefs, md, listings):
    bad = [f"{b['key']} verdict {b['recommendation']}" for b in briefs if b.get("recommendation") == "HOLD"]
    bad += [f"{b['key']} screen {b['screen']}" for b in briefs if (b.get("screen") or "").startswith("FAIL")]
    bad += [f"listing {r['address']} screen FAIL" for r in listings if (r.get("screen") or "").startswith("FAIL")]
    bad += [f"{k}: HOLD verdict" for k, t in md.items() if re.search(r"^- HOLD:", t, re.M)]
    return bad
lb = label_bad(BR, MD, L)
ok(not lb, f"DR3 doctrine labels: no Bronx brief verdict HOLD and no FAIL screen in {len(BR)} briefs or {len(L)} listings; an over-ceiling site is OVER-ASK ({sum(1 for b in BR if b.get('recommendation') == 'OVER-ASK')} briefs) (bad: {lb[:3] or 'none'})")
ok(bool(label_bad(BR + [{"key": "seed", "recommendation": "HOLD", "screen": "FAIL"}], MD, L)), "DR3 negative: a seeded HOLD verdict / FAIL screen is caught")
def tier_bad(briefs, md, appr):
    bad = [f"{b['key']} max_land_125" for b in briefs if b.get("max_land_125") and not all(x in appr for x in b["key"].split("_"))]
    bad += [f"{b['key']} screen {b['screen']}" for b in briefs if "WITH APPROVALS" in (b.get("screen") or "") and not all(x in appr for x in b["key"].split("_"))]
    bad += [k for k, t in md.items() if re.search(r"x \$125 = .*maximum land", t) and not all(x in appr for x in k[:-3].split("_"))]
    return bad
tb = tier_bad(BR, MD, APPR)
lt = [r["address"] for r in L if "WITH APPROVALS" in (r.get("screen") or "") and not all(x in APPR for x in (r.get("bbl_resolved") or "-").split("+"))]
ok(not tb and not lt, f"DR4 the $125 tier and 'PASS WITH APPROVALS' print only with a sourced approvals_in_hand.csv row ({len(APPR)} Bronx rows on file) (bad: {(tb + lt)[:3] or 'none'})")
ok(bool(tier_bad(BR + [{"key": "2000000001", "max_land_125": "1", "screen": "PASS WITH APPROVALS IN HAND"}], MD, APPR)), "DR4 negative: a seeded unapproved $125 figure is caught")
FC = F
dofb = [r["bbls"] for r in FC if "DOF" in (r.get("price_basis") or "") or (r["kind"] == "off-market" and (r.get("price_per_bsf") or r.get("under_line_pct")))]
LD = list(csv.DictReader(open(os.path.join(R, "data", "finder_lowdensity.csv"))))
osrc = open(os.path.join(R, "engine", "offmarket_batch.mjs")).read()
ok(not dofb and "land_per_unit_std" not in LD[0] and "DOF market value (proxy)" not in osrc and "OM3" not in osrc,
   f"DR5 DOF assessed value is not a price input: no off-market finder row carries a price, $/BSF or under-line figure ({sum(1 for r in FC if r['kind'] == 'off-market'):,} rows); the R4A/R5 screen is ranked by units, not assessed value; the off-market batch neither filters nor ranks on it (bad: {dofb[:3] or 'none'})")
OMT = {}
for r in csv.DictReader(open(os.path.join(R, "inbox", "offmarket.csv"))):
    if (r.get("town") or "").strip().lower() != "bronx" or re.search("SOLD|KILLED|UNDER CONTRACT", r.get("status") or "", re.I): continue
    m = re.search(r"(?<!\d)2\d{9}(?!\d)", r.get("url", "")) or re.search(r"BBL (2\d{9})\b", r.get("notes", ""))
    if m: OMT[m.group(1) if m.lastindex else m.group(0)] = r["address"]
EX = {r["bbl"]: r for r in csv.DictReader(open(os.path.join(R, "data", "universe_exceptions.csv")))}
f3 = [f"{OMT[b]} ({b})" for b in OMT if EX.get(b, {}).get("filter", "").startswith("F3")]
shown = {b: r["shape"] for r in FC for b in r["bbls"].split("+") if "teardown target" in r.get("shape", "")}
ok(not f3 and {"2023080015", "2022830001"} <= set(shown) and all(re.search(r"built FAR [\d.]+ of standard [\d.]+ = \d+% built", v) for v in shown.values()),
   f"DR6 F3 admits filed teardown targets: no open offmarket.csv target is excluded for its built ratio; {len(shown)} enter as teardowns with the ratio printed (26 Bruckner: {shown.get('2023080015', 'MISSING')[-60:]}; 250 Willis: {shown.get('2022830001', 'MISSING')[-60:]}) (excluded: {f3[:3] or 'none'})")

print(f"DOCTRINE TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
