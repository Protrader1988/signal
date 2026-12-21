"""Mount Vernon as-of-right envelope on Muse's parcel-district layer (bounty/inbox/mount-vernon-geography-2026-12-13, commit 10ad73c).
Firm set only (pack bounty/rules/expansion/towns/mount-vernon_pack.json): RMF-10, RMF-15, TOD-1, DTOAD, MVW, MX-1 (mixed-use form).
Lot area: planar area of the delivered parcel polygon (NY State Plane East, feet). Unit divisor: the White Plains envelope's 795 SF (same convention).
Frontage for MX-1 tiers: NYS roll 'front' (7vem-aaz7) when the roll snapshot is present, else MISSING. Bonuses are flagged, never priced."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, json, math, os
ROOT = os.path.join(os.path.dirname(__file__), "..")
G = os.path.join(ROOT, "inbox/mount-vernon-geography-2026-12-13/mv_parcel_zoning.geojson")
DIV = json.load(open(os.path.join(ROOT, "rules/expansion/towns/white-plains_envelope.json")))["unit_divisor_sf"]
def area(geom):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    a = 0.0
    for p in polys:
        for k, ring in enumerate(p):
            s = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1])) / 2
            a += abs(s) if k == 0 else -abs(s)
    return a
front = {}
rp = os.path.join(ROOT, "snapshot/mount-vernon/roll.csv.gz")
if os.path.exists(rp):
    import gzip
    for r in csv.DictReader(gzip.open(rp, "rt")): front[r.get("print_key_code", "").strip()] = r.get("front")
# MX-1 frontage convention (Nikko, Dec 13): lot width = short side of the parcel polygon's minimum-area rectangle, State Plane feet,
# printed as GEOMETRY-MEASURED width. Muse's per-parcel file is the source when present; the same measurement is computed here as a cross-check.
from shapely.geometry import shape as _shape
WD = os.path.join(ROOT, "inbox/mount-vernon-geography-2026-12-13/mx1-geometry-widths-2026-12-13.csv")
MW, MFLAG, MROW = {}, {}, {}
if os.path.exists(WD):
    for r in csv.DictReader(open(WD)):
        k = next((r[c] for c in r if c.lower() in ("printkey", "print_key", "print_key_code", "parcel")), None)
        wv = next((r[c] for c in r if "width" in c.lower() and "flag" not in c.lower()), None)
        fl = []
        if (r.get("near_threshold") or "").strip(): fl.append(f"near tier threshold ({r['near_threshold'].strip()})")
        try:
            if float(r.get("rect_fill") or 1) < 0.70: fl.append(f"irregular parcel (rect_fill {float(r['rect_fill']):.2f} < 0.70): width proxy weak")
        except ValueError: pass
        if k and wv: MW[k.strip()] = float(wv); MFLAG[k.strip()] = "; ".join(fl); MROW[k.strip()] = r
def mrr_width(geom):
    c = list(_shape(geom).minimum_rotated_rectangle.exterior.coords)
    return min(math.dist(c[0], c[1]), math.dist(c[1], c[2]))
def env(d, lot, pk, geom=None):
    """returns (units, bsf, basis, flags) or (None, None, reason, flags)"""
    if d == "RMF-10":
        if lot < 10000: return None, None, "below RMF-10 10,000 SF minimum lot", ""
        u = math.floor(lot / 1200); cap = 0.40 * lot * 3; lc = f"; LAWFUL COUNT: units = lot / 1,200 SF/DU (Att. 1, RMF-10)"
        if u * DIV > cap: lc = f"; DENSITY ALLOWS: {u} units at 1,200 SF/DU (Att. 1, RMF-10)"; u = math.floor(cap / DIV)
        return u, cap, "Att. 1: 1,200 SF/DU; 3 stories / 42 ft; 40% coverage; BSF = 40% coverage x lot x stories (lawful envelope)" + lc + ("; the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)" if "LAWFUL COUNT" in lc else ""), ""   # Dec 20 ruling (a)
    if d == "RMF-15":
        if lot < 15000: return None, None, "below RMF-15 15,000 SF minimum lot", ""
        u = 2 + math.floor((lot - 4500) / 660); cap = 0.40 * lot * 7; lc = "; LAWFUL COUNT: units = 2 + (lot - 4,500 SF) / 660 SF/DU (Att. 1, RMF-15: 2,250 SF/DU for the first two units, 660 SF/DU after)"
        if u * DIV > cap: lc = f"; DENSITY ALLOWS: {u} units at 2,250 SF/DU for the first two + 660 SF/DU after (Att. 1, RMF-15)"; u = math.floor(cap / DIV)
        return u, cap, "Att. 1: 2,250 SF/DU for the first two units + 660 SF/DU after; 70 ft (read as 7 stories, inference); 40% coverage; BSF = 40% coverage x lot x stories (lawful envelope)" + lc + ("; the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)" if "LAWFUL COUNT" in lc else ""), ""   # Dec 20 ruling (a)
    if d == "TOD-1":
        bsf = 8.0 * lot
        fl = "below the 15,000 SF / 100 ft TOD-1 minimum: as-of-right only as part of an assembly on the block" if lot < 15000 else ""
        return math.floor(bsf / DIV), bsf, "§267-27.2C: FAR 8.0; 18 st / 220 ft (Elm Ave frontage 9 st / 110 ft)", "bonus to 21 st discretionary, not priced" + ("; " + fl if fl else "")
    if d == "DTOAD":
        if lot < 5000: return None, None, "below DTOAD 5,000 SF building-type minimum", ""
        return math.floor(7.5 * lot / DIV), 7.5 * lot, "§267-27.3C: FAR 7.5 (Medium-High Mixed Use / Multi-Family Apartments; the four High-Density parcels' FAR 8.0 not assigned per parcel)", "+3-story Council bonus discretionary, not priced" + ("; Multi-Family Apartments type needs 7,500 SF" if lot < 7500 else "")
    if d == "MX-1":
        mine = mrr_width(geom)
        f = MW.get(pk, mine); src = "Muse file mx1-geometry-widths-2026-12-13.csv" if pk in MW else "computed here by the adopted method (Muse's file not yet in the repo)"
        xf = [f"GEOMETRY-MEASURED width {f:.1f} ft (short side of the parcel's minimum-area rectangle, State Plane feet; not surveyed or roll frontage; {src})"]
        if pk in MW and abs(MW[pk] - mine) > 0.5: xf.append(f"cross-check: computed width {mine:.1f} ft differs from Muse's {MW[pk]:.1f} ft")
        if pk not in MW and any(abs(f - k) <= 5 for k in (45, 65, 90)): xf.append("within 5 ft of a tier threshold")
        if MFLAG.get(pk): xf.append(MFLAG[pk])
        cond = "§267-19.A(10)(g): no less than 50% of residential units market rate"
        if f < 45: return None, None, f"MX-1 GEOMETRY-MEASURED width {f:.1f} ft is under the 45 ft Tier 3 minimum: assembly-scale, unpriced", cond + "; " + "; ".join(xf)
        if f >= 90: st, cov, t = 6, 0.90, "Tier 1"
        elif f >= 65: st, cov, t = 5, 0.90, "Tier 2"
        elif f >= 45: st, cov, t = 3, 1.00, "Tier 3"
        else: return None, None, f"MX-1 frontage {f:g} ft below the 45 ft Tier 3 minimum", "§267-19.A(10)(g): no less than 50% of residential units market rate"
        bsf = cov * lot * (st - 1)   # mixed-use form: ground floor commercial, residential above
        mr = MROW.get(pk)
        if mr and (mr.get("res_gsf") or "").strip():   # Muse's verified envelope: residential GSF = min(coverage x lot, plate cap) x (stories - 1)
            bsf = float(mr["res_gsf"]); u = int(float(mr["units_795"]))   # the White Plains envelope file's own column (a town design count, not ZR §23-52)
            return u, bsf, f"§267-19.A {t} (GEOMETRY-MEASURED width {f:.1f} ft): {st} stories, {cov:.0%} coverage with the tier plate cap ({int(float(mr['plate_sf'])):,} SF plate); residential on floors 2-{st} (ground floor commercial); envelope per Muse's mx1-geometry-widths file", cond + "; Planning Board story bonus discretionary, not priced; " + "; ".join(xf)
        return math.floor(bsf / DIV), bsf, f"§267-19.A {t} (GEOMETRY-MEASURED width {f:.1f} ft): {st} stories, {cov:.0%} coverage; residential on floors 2-{st} (ground floor commercial)", cond + "; Planning Board story bonus discretionary, not priced; " + "; ".join(xf)
    if d.startswith("MVW"):
        # §267-19B read firsthand on eCode360 MO0742 (ecode360.com/39302605, 2026-12-13): (4) permitted building types by district;
        # (5)(a) mixed-use building, (5)(d) tower on podium, (5)(f) multifamily apartment. Width minimums use the GEOMETRY-MEASURED width convention.
        # Units: the most units that satisfy BOTH the floor-area cap and the usable-open-space cap; each cap printed.
        bonus = "§267-21 / §267-19B(7) height bonus to 20 stories discretionary, not priced; no affordability mandate in §267-19B"
        wv = mrr_width(geom)
        PERMIT = {"MVW-H": ("mixed", "tower"), "MVW-H (NC)": ("mfa", "tower"), "MVW-C": ("mixed",), "MVW-T": ("mfa",), "MVW-T (NC)": ("mfa", "tower")}
        FORMS = {"mixed": ("§267-19B(5)(a) mixed-use building", 5000, 50, 0.60, 5, 1, 200),     # 5 stories / 60 ft; ground story commercial
                 "mfa": ("§267-19B(5)(f) multifamily apartment", 7500, 75, 0.60, 6, 0, 200),     # 6 stories / 70 ft
                 "tower": ("§267-19B(5)(d) tower on podium", 15000, 100, 0.85, 15, 1, 130)}     # 15 stories / 150 ft incl. podium; podium wraps parking with ground commercial
        best, notes = None, []
        for f in PERMIT.get(d, ()):
            name, mlot, mw, cov, st, nonres, os_ = FORMS[f]
            if lot < mlot or wv < mw:
                notes.append(f"{name}: not met (lot {int(lot):,} SF vs {mlot:,}; GEOMETRY-MEASURED width {wv:.1f} ft vs {mw})"); continue
            res = st - nonres
            plate_u = math.floor(cov * lot * res / DIV)                      # floor-area cap at the coverage ceiling
            os_at_plate = math.floor(lot * (1 - cov) / os_)                  # open-space cap if the full plate is built
            F = lot * (1 / os_) / (res / DIV + 1 / os_)                      # footprint where both caps meet
            F = min(F, cov * lot)
            u = min(math.floor(F * res / DIV), math.floor((lot - F) / os_))
            txt = (f"{name}: {st} stories ({res} residential{' above a ground story of commercial' if nonres else ''}), coverage max {cov:.0%}, usable open space {os_} SF/unit; "
                   f"floor-area cap at the {cov:.0%} plate {plate_u} units; open-space cap at that plate {os_at_plate} units; both caps met at a {F:,.0f} SF footprint: {u} units")
            if best is None or u > best[0]: best = (u, u * DIV, txt)
            notes.append(txt)
        if not PERMIT.get(d): return None, None, f"{d}: no residential building type permitted by §267-19B(4)", bonus
        if best is None: return None, None, "; ".join(notes) + " (no permitted residential form fits this lot)", bonus
        fl = [bonus, "usable open space counted as unbuilt lot area plus, for the tower, the podium roof outside the tower; surface parking would lower the open-space cap",
              "permitted building types per §267-19B(4): " + "/".join(PERMIT[d])]
        if d.startswith("MVW-H"): fl.append("MVW-H Hub: building entrances must sit within 1,500 ft of the Mount Vernon West station (§267-19B); not measured here")
        if len(notes) > 1: fl.append("other permitted forms: " + " | ".join(n for n in notes if n != best[2]))
        return best[0], best[1], best[2] + " (form giving the most units governs; read firsthand on eCode360 2026-12-13)", "; ".join(fl)
    return None, None, "not in the firm set", ""
FIRM = ("RMF-10", "RMF-15", "TOD-1", "DTOAD", "MX-1")
rows = []
for f in json.load(open(G))["features"]:
    p = f["properties"]; d = (p.get("district_final") or "").strip()
    if not (d in FIRM or d.startswith("MVW")): continue
    lot = area(f["geometry"]); u, bsf, basis, flags = env(d, lot, p["PRINTKEY"], f["geometry"])
    rows.append({"printkey": p["PRINTKEY"], "sbl": p["SBL"], "address": p["address"], "district": d, "district_basis": p["district_basis"],
                 "county_overlay": p.get("county_overlay") or "", "lot_sf": int(lot), "units": "" if u is None else u, "bsf": "" if bsf is None else int(bsf),
                 "envelope_basis": basis, "flags": flags})
out = os.path.join(ROOT, "data", "mv_envelope.csv")
with atomic_open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
ok = [r for r in rows if r["units"] != "" and r["units"] >= 6]
print(f"Mount Vernon firm-set parcels {len(rows)}; 6+ units as-of-right {len(ok)} by district {dict(Counter(r['district'] for r in ok))}; units MISSING {sum(r['units'] == '' for r in rows)} ({dict(Counter(r['district'] for r in rows if r['units'] == ''))})")
