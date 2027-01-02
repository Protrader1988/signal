#!/usr/bin/env python3
"""Nikko's Dec 15 doctrine (relayed by Muse), restated on the offer ladder Jan 2, 2027 ($150 screen / track; offer range $80-$120; no ceiling): the screen is a priority, not a discard rule; an ask is a starting
point, not a sale price. Two rules hold structurally on every BOUNTY path, each shown to bite on a seeded violation:

DR1 no code path treats a recorded sale as a verdict input. Bronx briefs price only from a broker-confirmed figure or an
    ask (brief.mjs); the Bronx finder's price is an ask or the DOF proxy, never a deed amount (finder.mjs); town briefs
    cannot take one at all (town_schema.price_fields has no recorded-sale parameter; schema_test TS10 proves the offer
    is identical with and without it).
DR2 no listed site is discarded on price without its offers. Every resolved Bronx listing in listings.csv, whatever
    its band, stays in the finder (listing band) carrying its offer ladder (at_80 ... at_150, the offer range $80-$120 and
    the $150 screen line; Nikko, Jan 2, 2027, no ceiling); every town finder row carrying an ask carries the same and its band.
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
        if not f or any(not f.get(k) or float(f[k]) <= 0 for k in ("at_80", "at_100", "at_120", "at_150")): gaps.append(f"{r['address']} ({r.get('screen', '')})")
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
            if not (all(r.get(f"at_{k}") for k in (80, 90, 100, 110, 120, 130, 140, 150)) and r.get("ask_band")): tgaps.append(f"{os.path.basename(p)}:{r.get('address')}")
ok(not gaps and not tgaps,
   f"DR2 no listed site is discarded on price: every priceable resolved Bronx listing, on its full lot set ({sum(1 for r in L if r.get('bbl_resolved'))} resolved, {len(over)} with an ask above the $120 top of the offer range) is in the finder with its offer ladder ($80-$150/BSF); "
   f"all {tn} town rows with an ask carry the full offer ladder and a band (gaps: {(gaps + tgaps)[:3] or 'none'})")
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
ok(not lb, f"DR3 two-lines labels (Dec 18): no Bronx brief or listing carries HOLD, FAIL, PASS or OVER-ASK as its screen; bands are OFFERABLE / IN-SCREEN / OVER-SCREEN ({sum(1 for b in BR if b.get('screen') in ('IN-SCREEN', 'OVER-SCREEN'))} briefs above $120, {sum(1 for r in L if (r.get('screen') or '').startswith(('OFFERABLE', 'IN-SCREEN', 'OVER-SCREEN')))} banded listings) (bad: {lb[:3] or 'none'})")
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

# DR7 THE OFFER LADDER (Nikko, Jan 2, 2027; no ceiling): every Bronx brief that prints the price lines also prints the ladder: the ask (or none), every step
# from $80 to $150/BSF in dollars, each against the ask where there is one (% below ask, or headroom where the ask is already under the step; nothing
# off-market), and the units with the ZR §23-52 basis; each figure recomputed from the brief's own BSF. No ceiling or opening-band line remains.
VS = r"(\d+\.\d% below ask|\$[\d,]+ headroom above ask[^;\n]*)"
STEPS = (80, 90, 100, 110, 120, 130, 140, 150)
def ladder_bad(md):
    bad = []
    for k, t in md.items():
        if "Ceiling (max)" in t or "Opening offer:" in t: bad.append(f"{k}: retired ceiling or opening-band line"); continue
        if "Price lines: " not in t: continue
        b = re.search(r"Offer range: ([\d,]+) lawful BSF x \$80-\$120 = ", t)
        steps = {r: re.search(rf"Ladder · \${r}/BSF[^:]*: \$([\d,]*\d)(, {VS})?", t) for r in STEPS}
        if not (b and all(steps.values()) and "Ladder · ask: " in t and re.search(r"Ladder · units: \d+ lawful as-of-right units \(standard-tier BSF [\d,]+ / 680 per ZR §23-52", t)): bad.append(f"{k}: ladder line missing (a blank step is a defect)"); continue
        B = int(b.group(1).replace(",", "")); f = lambda x: int(x.replace(",", ""))
        if any(abs(f(m.group(1)) - B * r) > r / 2 + 1 for r, m in steps.items()): bad.append(f"{k}: step not BSF x rate")
        a = re.search(r"Ladder · ask: \$([\d,]+) = ", t)
        if a:
            A = f(a.group(1))
            for r, m in steps.items():
                g = m.group(3) or ""
                if not g or (f(m.group(1)) < A) != g.endswith("below ask"): bad.append(f"{k}: the ${r} step against the ask prints {g!r}"); break
        elif any(m.group(3) for m in steps.values()): bad.append(f"{k}: off-market brief prints a discount figure")
    return bad
_lb = ladder_bad(MD)
ok(not _lb and ladder_bad({"seed.md": "- Ceiling (max): 1,000 lawful BSF x $125 = $125,000"}) and ladder_bad({"seed2.md": "Price lines: x. Offer range: 1,000 lawful BSF x $80-$120 = $80,000"}),
   f"DR7 the offer ladder (Jan 2, 2027; no ceiling): every Bronx brief prints the ask and each offer from $80 to $150/BSF, each against the ask (discount or headroom; nothing off-market), and the ZR §23-52 units, recomputed from its own BSF ({sum(1 for t in MD.values() if 'Price lines: ' in t)} briefs; bad: {_lb[:3] or 'none'})")

print(f"DOCTRINE TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
