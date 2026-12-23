#!/usr/bin/env python3
"""Nikko's Dec 15 doctrine (relayed by Muse), restated on the two lines Dec 18 ($150 screen / track; offers $120 standard, never above $125): the screen is a priority, not a discard rule; an ask is a starting
point, not a sale price. Two rules hold structurally on every BOUNTY path, each shown to bite on a seeded violation:

DR1 no code path treats a recorded sale as a verdict input. Bronx briefs price only from a broker-confirmed figure or an
    ask (brief.mjs); the Bronx finder's price is an ask or the DOF proxy, never a deed amount (finder.mjs); town briefs
    cannot take one at all (town_schema.price_fields has no recorded-sale parameter; schema_test TS10 proves the offer
    is identical with and without it).
DR2 no listed site is discarded on price without its offers. Every resolved Bronx listing in listings.csv, whatever
    its band, stays in the finder (listing band) carrying its ceilings (ceiling_125 max, ceiling_120 standard) and its
    opening offer (opening_low-opening_high, $80-$100); every town finder row carrying an ask carries the same and its band.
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
        if not f or any(not f.get(k) or float(f[k]) <= 0 for k in ("ceiling_125", "ceiling_120", "opening_low", "opening_high")): gaps.append(f"{r['address']} ({r.get('screen', '')})")
    return gaps
L = list(csv.DictReader(open(os.path.join(R, "inbox", "listings.csv"))))
F = list(csv.DictReader(open(os.path.join(R, "data", "finder_candidates.csv"))))
gaps = listing_gaps(L, F)
over = [r for r in L if (r.get("screen") or "").startswith(("IN-SCREEN", "OVER-SCREEN"))]
tgaps, tn = [], 0
for p in glob.glob(os.path.join(R, "data", "town_finder_*.csv")):
    for r in csv.DictReader(open(p)):
        if r.get("ask"):
            tn += 1
            if not (r.get("ceiling_125") and r.get("ceiling_120") and r.get("opening_low") and r.get("opening_high") and r.get("ask_band")): tgaps.append(f"{os.path.basename(p)}:{r.get('address')}")
ok(not gaps and not tgaps,
   f"DR2 no listed site is discarded on price: every priceable resolved Bronx listing, on its full lot set ({sum(1 for r in L if r.get('bbl_resolved'))} resolved, {len(over)} with an ask above the $125 ceiling) is in the finder with its ceilings ($125 max, $120 standard) and $80-$100 opening offer; "
   f"all {tn} town rows with an ask carry both ceilings, the opening band and a band (gaps: {(gaps + tgaps)[:3] or 'none'})")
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
    bad += [f"{b['key']} screen {b['screen']}" for b in briefs if (b.get("screen") or "").startswith(("FAIL", "PASS", "OVER-ASK"))]
    bad += [f"{b['key']} verdict {b['recommendation']}" for b in briefs if b.get("recommendation") == "OVER-ASK"]
    bad += [f"listing {r['address']} screen {r['screen']}" for r in listings if (r.get("town") or "").strip().lower() in ("bronx", "the bronx") and (r.get("screen") or "").startswith(("FAIL", "PASS", "OVER-ASK"))]
    bad += [f"{k}: HOLD verdict" for k, t in md.items() if re.search(r"^- HOLD:", t, re.M)]
    return bad
lb = label_bad(BR, MD, L)
ok(not lb, f"DR3 two-lines labels (Dec 18): no Bronx brief or listing carries HOLD, FAIL, PASS or OVER-ASK as its screen; bands are OFFERABLE / IN-SCREEN / OVER-SCREEN ({sum(1 for b in BR if b.get('screen') in ('IN-SCREEN', 'OVER-SCREEN'))} briefs above $125, {sum(1 for r in L if (r.get('screen') or '').startswith(('OFFERABLE', 'IN-SCREEN', 'OVER-SCREEN')))} banded listings) (bad: {lb[:3] or 'none'})")
ok(bool(label_bad(BR + [{"key": "seed", "recommendation": "OVER-ASK", "screen": "PASS"}], MD, L)), "DR3 negative: a seeded OVER-ASK verdict / PASS screen is caught")
RETIRED = TSC.RETIRED
def tier_bad(briefs, md, listings):
    """Dec 18: the $125-approvals tier and the $120 ceiling are retired everywhere: no brief field, brief text or listing screen states them."""
    bad = [f"{b['key']} {k}" for b in briefs for k in ("max_land_125", "offer_125", "offer_120") if b.get(k)]
    bad += [f"{b['key']} screen {b['screen']}" for b in briefs if RETIRED.search(b.get("screen") or "") or "WITH APPROVALS" in (b.get("screen") or "")]
    bad += [k for k, t in md.items() if RETIRED.search(t)]
    bad += [f"listing {r['address']}" for r in listings if "WITH APPROVALS" in (r.get("screen") or "")]
    return bad
tb = tier_bad(BR, MD, L)
ok(not tb, f"DR4 retired wording (Dec 18, as clarified): no Bronx brief, brief field or listing states the $125-approvals tier or presents $120 / $125 as an offer ({len(MD)} briefs read) (bad: {tb[:3] or 'none'})")
ok(bool(tier_bad(BR + [{"key": "2000000001", "max_land_125": "1", "screen": "PASS WITH APPROVALS IN HAND"}], {"seed.md": "Works at $120: approvals not in hand. Offer at $125: $1,000,000, with the $120 standard offer alongside"}, L)), "DR4 negative: a seeded $125-approvals figure and '$125 as an offer' text are caught")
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

# DR7 THE LADDER (Nikko, Dec 22; $10 steps the same day): every Bronx brief that prints a ceiling also prints the ladder: the ask (or none), the ceiling
# in dollars at $125 / $120, the $110, $100, $90 and $80/BSF rungs in dollars, each with its figure against the ask (% below ask, headroom where the ask
# is already under the rung, or no discount figure off-market), and the units with the ZR §23-52 basis; each figure recomputed from the brief's own BSF.
VS = r"(\d+\.\d% below ask|\$[\d,]+ headroom above ask[^;\n]*|no ask, no discount figure \(off-market\))"
def ladder_bad(md):
    bad = []
    for k, t in md.items():
        if "Ceiling (max)" not in t: continue
        b = re.search(r"Ceiling \(max\): ([\d,]+) lawful BSF", t)
        ce = re.search(r"Ladder · ceiling, our maximum \(not an opening offer\): \$([\d,]+) at \$125/BSF absolute, " + VS + r"; \$([\d,]+) at \$120/BSF standard, " + VS, t)
        rungs = {r: re.search(rf"Ladder · rung \${r}/BSF[^:]*: \$([\d,]+), " + VS, t) for r in (110, 100, 90, 80)}
        if not (b and ce and all(rungs.values()) and "Ladder · ask: " in t and re.search(r"Ladder · units: \d+ lawful as-of-right units \(standard-tier BSF [\d,]+ / 680 per ZR §23-52", t)): bad.append(f"{k}: ladder line missing (a blank rung is a defect)"); continue
        B = int(b.group(1).replace(",", "")); f = lambda x: int(x.replace(",", ""))
        if any(abs(f(m.group(1)) - B * r) > r / 2 + 1 for r, m in rungs.items()) or abs(f(ce.group(1)) - B * 125) > 63 or abs(f(ce.group(3)) - B * 120) > 60: bad.append(f"{k}: rung not BSF x rate")
        a = re.search(r"Ladder · ask: \$([\d,]+) = ", t)
        figs = [ce.group(2), ce.group(4)] + [m.group(2) for m in rungs.values()]
        if a:
            A = f(a.group(1)); vals = [f(ce.group(1)), f(ce.group(3))] + [f(m.group(1)) for m in rungs.values()]
            for v, g in zip(vals, figs):
                if (v < A) != g.endswith("below ask"): bad.append(f"{k}: a rung {'under' if v < A else 'at or over'} the ask prints {g!r}"); break
        elif any("off-market" not in g for g in figs): bad.append(f"{k}: off-market brief prints a discount figure")
    return bad
_lb = ladder_bad(MD)
ok(not _lb and ladder_bad({"seed.md": "- Ceiling (max): 1,000 lawful BSF x $125 = $125,000"}),
   f"DR7 the ladder (Dec 22): every Bronx brief with a ceiling prints the ask, the ceiling at $125 / $120 and the $110, $100, $90 and $80/BSF rungs, each against the ask (discount, headroom, or none off-market), and the ZR §23-52 units, recomputed from its own BSF ({sum(1 for t in MD.values() if 'Ceiling (max)' in t)} briefs; bad: {_lb[:3] or 'none'})")

print(f"DOCTRINE TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
