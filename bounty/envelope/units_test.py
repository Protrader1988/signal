#!/usr/bin/env python3
"""UV1-UV9: fail-closed unit-count validator (Nikko's ruling, Dec 17, 2026).
Every unit figure in an output file must equal its tier's BSF / 680 with a fraction of 0.75 or more rounding up (ZR §23-52)
and carry the §23-52 label; a §12-10 special density area prints "no §23-52 cap" instead of a count; a 795 SF figure may
appear only labeled as a design scenario; a modeled count only labeled as a design assumption. Each check is seeded with a
wrong figure (negative) that it must catch. Scope: NYC rows (ZR §23-52 does not reach the expansion towns, whose own codes
govern; those are named exclusions in the printout, not silent passes)."""
import csv, glob, io, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, "..")
sys.path.insert(0, os.path.join(B, "engine")); import units as U
NYC = {"bronx", "brooklyn", "queens", "manhattan", "new york", "staten island"}
fails = 0
def report(tag, desc, bad, total, neg_caught):
    global fails
    ok = not bad and total > 0 and neg_caught
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {tag} {desc}: {total} figures checked, {len(bad)} wrong{'' if neg_caught else ', NEGATIVE NOT CAUGHT'}" + (f"; first: {bad[0]}" if bad else ""))
def rows(p): return list(csv.DictReader(open(p, newline="")))
num = lambda s: float(str(s).replace(",", "")) if str(s).replace(",", "").replace(".", "", 1).isdigit() else None

# UV1 finder candidates: units_lawful = lawful(bsf_std), units_design_795 = design(bsf_std)
def uv1(R):
    bad, n = [], 0
    for r in R:
        b = num(r["bsf_std"])
        if not b: continue
        n += 1
        if int(r["units_lawful"]) != U.lawful_units(b) or int(r["units_design_795"]) != U.design_units(b): bad.append(f"{r['address']} {b:,.0f} SF -> {r['units_lawful']}/{r['units_design_795']}")
    return bad, n
F = rows(os.path.join(B, "data", "finder_candidates.csv"))
neg = [dict(F[0], units_lawful=str(int(F[0]["units_lawful"]) + 1))]
report("UV1", "finder_candidates.csv lawful max and design @795 per lot set", *uv1(F), bool(uv1(neg)[0]))

# UV2 low-density screen: both tiers from lot x FAR
def uv2(R):
    bad, n = [], 0
    for r in R:
        for t in ("std", "qrs"):
            far, u = num(r[f"far_{t}"]), r[f"units_{t}_lawful"]
            if far is None or u == "": continue
            n += 1; b = float(r["lot_sf"]) * far
            if int(u) != U.lawful_units(b) or int(r[f"units_{t}_design_795"]) != U.design_units(b): bad.append(f"{r['address']} {t} {b:,.0f} -> {u}")
    return bad, n
L = rows(os.path.join(B, "data", "finder_lowdensity.csv"))
neg = [dict(L[0], units_std_lawful=str(int(L[0]["units_std_lawful"]) - 1))]
report("UV2", "finder_lowdensity.csv standard and QRS tiers", *uv2(L), bool(uv2(neg)[0]))

# UV3 Bronx briefs: every '[unit basis: N = tier, X SF / 680 per ZR §23-52' and 'X SF -> N units lawful max' agrees; every 795 is labeled design
RX1 = re.compile(r"(\d[\d,]*) = (?:standard|qualifying affordable) tier, ([\d,]+) SF / 680 per ZR §23-52")
RX2 = re.compile(r"([\d,]+) SF → (\d[\d,]*) units lawful max \((?:ZR )?§23-52.{0,120}?(\d[\d,]*) design (?:scenario )?@795")
RX795 = re.compile(r"(@795|/ 795|(?<![\d,])795 SF)")
def uv3(texts):
    bad, n = [], 0
    for name, s in texts:
        for m in RX1.finditer(s):
            n += 1
            if int(m.group(1).replace(",", "")) != U.lawful_units(num(m.group(2))): bad.append(f"{name}: {m.group(0)[:70]}")
        for m in RX2.finditer(s):
            n += 1; b = num(m.group(1))
            if int(m.group(2).replace(",", "")) != U.lawful_units(b) or int(m.group(3).replace(",", "")) != U.design_units(b): bad.append(f"{name}: {m.group(0)[:90]}")
        for m in RX795.finditer(s):
            n += 1
            if "design" not in s[max(0, m.start() - 60): m.end() + 40]: bad.append(f"{name}: unlabeled 795 '{s[max(0, m.start() - 40): m.end() + 10]}'")
        if re.search(r"/ 680 SF per unit(?! per ZR)", s): bad.append(f"{name}: a /680 count without the §23-52 cite")
    return bad, n
T = [(os.path.basename(p), open(p).read()) for p in sorted(glob.glob(os.path.join(B, "data", "briefs", "*.md")))]
neg = [("seed", "[unit basis: 13 = standard tier, 8,122 SF / 680 per ZR §23-52 x] and 31 units @795")]
report("UV3", f"Bronx briefs ({len(T)}) unit-basis lines, tier lines and 795 labels", *uv3(T), len(uv3(neg)[0]) == 2)

EXEMPT = "§23-52 exempt (DOES NOT WORK basis)"   # Dec 26, 2026: marker renamed from "(FAIL-ZONING basis)" in Muse's evaluated text cleanup (fc01ab51f6, 20 rows); the old marker no longer exempts
# UV4 Muse's NYC records (offmarket.csv, evaluated.csv): computed_units = lawful(computed_bsf), labeled; special density prints no cap
def uv4(R, notecol, fname):
    bad, n = [], 0
    for r in R:
        note = r.get(notecol) or ""
        # FAIL-ZONING exemption: valid only on an evaluated.csv row whose verdict is DOES NOT WORK (the Dec 25 workability status that replaced FAIL-ZONING); anywhere else it is a false exemption
        exempt = EXEMPT in note
        if exempt and (fname != "evaluated.csv" or (r.get("verdict") or "").strip() != "DOES NOT WORK"):
            bad.append(f"{fname} {r['date']} {r['address']}: false exemption ('{EXEMPT}' on verdict {(r.get('verdict') or '').strip() or 'none'})"); continue
        if (r.get("town") or "").strip().lower() not in NYC: continue
        b, u = num(r.get("computed_bsf") or ""), (r.get("computed_units") or "").strip()
        if not b or not u.isdigit() or int(u) == 0: continue
        n += 1
        if "no §23-52 cap" in note: continue   # §12-10 special density area: no divisor count applies
        if exempt: continue                     # FAIL-ZONING row: multifamily not lawful as-of-right, §23-52 cap does not govern
        if int(u) != U.lawful_units(b): bad.append(f"{fname} {r['date']} {r['address']}: {b:,.0f} SF -> {u} (want {U.lawful_units(b)})")
        elif "§23-52" not in note: bad.append(f"{fname} {r['date']} {r['address']}: no §23-52 label")
    return bad, n
bad = n = 0; allbad = []
for f, col in (("offmarket.csv", "notes"), ("evaluated.csv", "reason")):
    b_, n_ = uv4(rows(os.path.join(B, "inbox", f)), col, f); allbad += b_; n += n_
seed = {"town": "Bronx", "computed_bsf": "113121", "computed_units": "142", "notes": "x", "date": "seed", "address": "seed"}
ex = dict(seed, computed_units="1", notes="x " + EXEMPT, verdict="DOES NOT WORK")
selftest = (len(uv4([seed, dict(seed, computed_units="166")], "notes", "seed")[0]) == 2
            and len(uv4([ex], "notes", "evaluated.csv")[0]) == 0               # valid exemption passes
            and len(uv4([dict(ex, verdict="WORKS AS-OF-RIGHT")], "notes", "evaluated.csv")[0]) == 1   # other verdict: false exemption
            and len(uv4([ex], "notes", "offmarket.csv")[0]) == 1)              # offmarket.csv: false exemption
report("UV4", "offmarket.csv + evaluated.csv NYC computed_units (lawful, labeled; FAIL-ZONING exemption guarded)", allbad, n, selftest)

# UV5 listings intake (Bronx): 'standard tier N u lawful max (ZR §23-52)' = lawful(bsf_governing)
RX5 = re.compile(r"standard tier (\d+) u lawful max \(ZR §23-52\) / (\d+) design @795")
def uv5(R):
    bad, n = [], 0
    for r in R:
        m = RX5.search(r.get("intake_note") or ""); b = num(r.get("bsf_governing"))
        if not b: continue
        n += 1
        if not m: bad.append(f"{r['address']}: no labeled lawful max in intake_note"); continue
        if int(m.group(1)) != U.lawful_units(b) or int(m.group(2)) != U.design_units(b): bad.append(f"{r['address']}: {b:,.0f} SF -> {m.group(1)}/{m.group(2)}")
    return bad, n
LI = [r for r in rows(os.path.join(B, "inbox", "listings.csv")) if (r.get("town") or "").strip().lower() == "bronx"]   # intake engine is Bronx-only; other-borough rows print no unit figure
report("UV5", "listings.csv intake notes (lawful max on governing BSF)", *uv5(LI), bool(uv5([{"address": "seed", "bsf_governing": "8122", "intake_note": "standard tier 11 u lawful max (ZR §23-52) / 10 design @795"}])[0]))

# UV6 zoning.csv envelope notes: 'governing X SF std (N u lawful max, ZR §23-52 / M design @795)'
RX6 = re.compile(r"governing (\d+) SF std \((\d+) u lawful max, ZR §23-52 / (\d+) design @795\)")
def uv6(R):
    bad, n = [], 0
    for r in R:
        note = r.get("envelope_note") or ""   # a newly supplied row may stop short of the envelope columns
        for m in RX6.finditer(note):
            n += 1; b = float(m.group(1))
            if int(m.group(2)) != U.lawful_units(b) or int(m.group(3)) != U.design_units(b): bad.append(f"{r['id']}: {m.group(0)}")
        if re.search(r"\d+ u @795|\d+ u @680", note): bad.append(f"{r['id']}: retired unlabeled count")
    return bad, n
Z = rows(os.path.join(B, "inbox", "zoning.csv"))
report("UV6", "zoning.csv envelope notes", *uv6(Z), bool(uv6([{"id": "seed", "envelope_note": "governing 8122 SF std (11 u lawful max, ZR §23-52 / 10 design @795)"}])[0]))

# UV7 big-site re-issue: both tiers lawful, land $/unit on the lawful count
def uv7(R):
    bad, n = [], 0
    for r in R:
        n += 1; b = float(r["bsf_std"])
        if int(r["lawful_units_std"]) != U.lawful_units(b) or int(r["land_per_unit_125"]) != round(int(r["ceiling_125"]) / U.lawful_units(b)) or int(r["ceiling_125"]) != round(b * 125) or int(r["ceiling_120"]) != round(b * 120) or int(r["opening_low"]) != round(b * 80) or int(r["opening_high"]) != round(b * 100): bad.append(r["address"])
        if r["bsf_aff"]:
            n += 1
            if int(r["lawful_units_aff"]) != U.lawful_units(float(r["bsf_aff"])): bad.append(r["address"] + " (aff)")
        if "§23-52" not in r["cite"]: bad.append(r["address"] + " (no cite)")
    return bad, n
G = rows(os.path.join(B, "data", "big_sites_lawful.csv"))
report("UV7", "big_sites_lawful.csv (standard and affordable tiers, ceiling, land $/unit)", *uv7(G), bool(uv7([dict(G[0], lawful_units_std=str(int(G[0]["lawful_units_std"]) - 1))])[0]))

# UV8 modeled counts: a deal_inputs row carrying a design-model count is labeled a design assumption, never the as-of-right count
def uv8(R):
    bad, n = [], 0
    for r in R:
        if r.get("case") != "design-model": continue
        n += 1
        if "design assumption" not in (r.get("checked", "") + r.get("notes", "") + ",".join(str(v) for v in r.values())): bad.append(r["address"])
    return bad, n
D = rows(os.path.join(B, "inbox", "deal_inputs.csv"))
report("UV8", "deal_inputs.csv modeled design counts labeled", *uv8(D), bool(uv8([{"case": "design-model", "address": "seed", "notes": "18 units"}])[0]))

# UV9 special density (§12-10): the shared rule refuses a count in Manhattan CDs 1-8 and the Special Downtown Brooklyn District
sd = [U.special_density(bbl="1000010001", cd="101"), U.special_density(bbl="3001230001", spdist="DB"), not U.special_density(bbl="2025260048", cd="205")]
ok = all(sd); fails += not ok
print(f"{'PASS' if ok else 'FAIL'}  UV9 §12-10 special density areas print 'no §23-52 cap' (Manhattan CD 1-8, Special Downtown Brooklyn District; a Bronx lot is not one)")


# UV10 wide-street ruling (Nikko, Dec 17): the ZR §23-22 fn 1 row only on a VERIFIED wide street (75 ft+ mapped, DCM) within
# 100 ft, base row on the remainder, narrow-assumed where width is not verified; every envelope figure names its FAR row.
import json as _json, subprocess as _sp
E = _json.loads(_sp.run(["node", os.path.join(H, "far_row_check.mjs")], capture_output=True, text=True, check=True).stdout)
def uv10a(E):
    bad = [f"{k}: {v['zfa']:,} SF, want {v['want']:,}" for k, v in E.items() if abs(v["zfa"] - v["want"]) > 1]
    bad += [f"{k}: no FAR-row label" for k, v in E.items() if "FAR row:" not in v["basis"] or not re.search(r"\[(front|cross|rear)", v["row"])]
    return bad, len(E)
negE = {"seed": {"zfa": 160000, "want": 154400, "basis": "FAR row: x", "row": "FAR row: x"}}   # a corner overlap counted twice
report("UV10a", "engine seeds: wide strips on every verified-wide frontage (front, corner cross street, through-lot rear), overlap once, no strip for an unverified width; every tier names each frontage", *uv10a(E), len(uv10a(negE)[0]) == 2)
RXROW = re.compile(r"FAR row: (wide-street \(ZR §23-22 fn 1\) on \d+% of the lot \(union of the 100 ft strips, overlap once\)|base \(no verified-wide frontage\)|base, narrow-assumed|single row)[^\[]{0,120}\[front ")
def uv10(items):
    bad, n = [], 0
    for name, text in items:
        n += 1
        if not RXROW.search(text): bad.append(f"{name}: no FAR-row label")
        if re.search(r"upside: [^|\n]*wide-street FAR", text): bad.append(f"{name}: wide-street FAR printed as upside (it is included in governing)")
    return bad, n
# closed/killed briefs carry no envelope, so only briefs with a zoning floor area figure are checked
items = [(f"brief {n}", t) for n, t in T if "zoning floor area" in t] + [(f"zoning {r['id']}", r.get("envelope_note") or "") for r in Z if "governing" in (r.get("envelope_note") or "")] + \
        [(f"listing {r['address']}", r.get("intake_note") or "") for r in LI if num(r.get("bsf_governing") or "")]
report("UV10b", "every Bronx brief, zoning.csv envelope note and Bronx intake note names the FAR row that governed; no wide-street FAR as upside", *uv10(items), len(uv10([("seed", "governing 1 SF std | upside: wide-street FAR +3052")])[0]) == 2)
# UV11 design counts never sit in computed_units (Nikko, Dec 26, 2026): where the district states no lawful density count, computed_units is 0
# and the design count (795 SF, 1,000 gross SF or any other divisor) lives in the reason, labeled. All towns, NYC and outside.
UV11_DESIGN = re.compile(r"not a lawful count|design scenario only|labeled design scenario|labeled convention|design figure|labeled 795 SF design scenario", re.I)
UV11_STRONG = re.compile(r"Units are a design scenario only", re.I)
UV11_LAWFUL = re.compile(r"(?<!not a )(?<!the )lawful count(?! open)(?!, open)|the lawful count:|lawful max|lawful prorated|lawful units|units? per ZR §23-52|/ 680 per ZR §23-52|APPROVED count|approval-route count|approved \d+|units = lot /|lot area per (dwelling )?unit|du/ac|units per acre|per dwelling unit|DU per acre|§23-52 exempt|district use rule|SF of lot per unit|of land per unit", re.I)
def uv11(R, fname):
    bad = []
    for r in R:
        u = (r.get("computed_units") or "").strip()
        if not u.isdigit() or int(u) == 0: continue
        rs = r.get("reason") or r.get("notes") or ""
        if UV11_STRONG.search(rs) or (UV11_DESIGN.search(rs) and not UV11_LAWFUL.search(rs)): bad.append(f"{fname} {r.get('date')} {r.get('address')}: computed_units {u} is a design or route figure, not a lawful count")
    return bad
bad11, n11 = [], 0
for f in ("evaluated.csv", "offmarket.csv"):
    R11 = rows(os.path.join(B, "inbox", f)); n11 += len(R11); bad11 += uv11(R11, f)
neg11 = len(uv11([{"computed_units": "19", "reason": "units print as a labeled design scenario at 1,000 gross SF per unit (19 units)"}], "seed")) == 1 \
        and len(uv11([{"computed_units": "7", "reason": "lawful max 7 units per ZR §23-52"}], "seed")) == 0
report("UV11", "evaluated.csv + offmarket.csv: no design-scenario or route-cap figure sits in computed_units (Dec 26 ruling)", bad11, n11, neg11)
print("EXCLUDED, named: expansion-town outputs (ZR §23-52 is New York City law; each town's code governs its count and rounding: held for a ruling); "
      "underwriting.csv / screen.csv / comps.csv / precedents.csv carry Muse's modeled or third-party counts with no BSF column to check against")
print(f"units_test: {'FAILED' if fails else 'all passed'} ({fails} failing)")
sys.exit(1 if fails else 0)
