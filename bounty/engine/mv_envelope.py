"""Mount Vernon as-of-right envelope on Muse's parcel-district layer (bounty/inbox/mount-vernon-geography-2026-12-13, commit 10ad73c).
Firm set only (pack bounty/rules/expansion/towns/mount-vernon_pack.json): RMF-10, RMF-15, TOD-1, DTOAD, MVW, MX-1 (mixed-use form).
Lot area: planar area of the delivered parcel polygon (NY State Plane East, feet). Unit divisor: the White Plains envelope's 795 SF (same convention).
Frontage for MX-1 tiers: NYS roll 'front' (7vem-aaz7) when the roll snapshot is present, else MISSING. Bonuses are flagged, never priced."""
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
def env(d, lot, pk):
    """returns (units, bsf, basis, flags) or (None, None, reason, flags)"""
    if d == "RMF-10":
        if lot < 10000: return None, None, "below RMF-10 10,000 SF minimum lot", ""
        u = math.floor(lot / 1200); cap = 0.40 * lot * 3
        if u * DIV > cap: u = math.floor(cap / DIV)
        return u, u * DIV, "Att. 1: 1,200 SF/DU; 3 stories / 42 ft; 40% coverage", ""
    if d == "RMF-15":
        if lot < 15000: return None, None, "below RMF-15 15,000 SF minimum lot", ""
        u = 2 + math.floor((lot - 4500) / 660); cap = 0.40 * lot * 7
        if u * DIV > cap: u = math.floor(cap / DIV)
        return u, u * DIV, "Att. 1: 2,250 SF/DU for the first two units + 660 SF/DU after; 70 ft (read as 7 stories, inference); 40% coverage", ""
    if d == "TOD-1":
        bsf = 8.0 * lot
        fl = "below the 15,000 SF / 100 ft TOD-1 minimum: as-of-right only as part of an assembly on the block" if lot < 15000 else ""
        return math.floor(bsf / DIV), bsf, "§267-27.2C: FAR 8.0; 18 st / 220 ft (Elm Ave frontage 9 st / 110 ft)", "bonus to 21 st discretionary, not priced" + ("; " + fl if fl else "")
    if d == "DTOAD":
        if lot < 5000: return None, None, "below DTOAD 5,000 SF building-type minimum", ""
        return math.floor(7.5 * lot / DIV), 7.5 * lot, "§267-27.3C: FAR 7.5 (Medium-High Mixed Use / Multi-Family Apartments; the four High-Density parcels' FAR 8.0 not assigned per parcel)", "+3-story Council bonus discretionary, not priced" + ("; Multi-Family Apartments type needs 7,500 SF" if lot < 7500 else "")
    if d == "MX-1":
        f = front.get(pk)
        try: f = float(f); assert f > 0
        except (TypeError, ValueError, AssertionError): return None, None, "MX-1 tier needs lot frontage: MISSING (the 2025 NYS roll carries front = 0 for Mt Vernon parcels)", "§267-19.A(10)(g): no less than 50% of residential units market rate"
        if f >= 90: st, cov, t = 6, 0.90, "Tier 1"
        elif f >= 65: st, cov, t = 5, 0.90, "Tier 2"
        elif f >= 45: st, cov, t = 3, 1.00, "Tier 3"
        else: return None, None, f"MX-1 frontage {f:g} ft below the 45 ft Tier 3 minimum", "§267-19.A(10)(g): no less than 50% of residential units market rate"
        bsf = cov * lot * (st - 1)   # mixed-use form: ground floor commercial, residential above
        return math.floor(bsf / DIV), bsf, f"§267-19.A {t} (frontage {f:g} ft, NYS roll): {st} stories, {cov:.0%} coverage; residential on floors 2-{st} (ground floor commercial)", "§267-19.A(10)(g): no less than 50% of residential units market rate; Planning Board story bonus discretionary, not priced"
    if d.startswith("MVW"):
        return None, None, "MVW is form-based (§267-19.B): no FAR or density figure; unit count MISSING until a massing convention is set", ""
    return None, None, "not in the firm set", ""
FIRM = ("RMF-10", "RMF-15", "TOD-1", "DTOAD", "MX-1")
rows = []
for f in json.load(open(G))["features"]:
    p = f["properties"]; d = (p.get("district_final") or "").strip()
    if not (d in FIRM or d.startswith("MVW")): continue
    lot = area(f["geometry"]); u, bsf, basis, flags = env(d, lot, p["PRINTKEY"])
    rows.append({"printkey": p["PRINTKEY"], "sbl": p["SBL"], "address": p["address"], "district": d, "district_basis": p["district_basis"],
                 "county_overlay": p.get("county_overlay") or "", "lot_sf": int(lot), "units": "" if u is None else u, "bsf": "" if bsf is None else int(bsf),
                 "envelope_basis": basis, "flags": flags})
out = os.path.join(ROOT, "data", "mv_envelope.csv")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
ok = [r for r in rows if r["units"] != "" and r["units"] >= 6]
print(f"Mount Vernon firm-set parcels {len(rows)}; 6+ units as-of-right {len(ok)} by district {dict(Counter(r['district'] for r in ok))}; units MISSING {sum(r['units'] == '' for r in rows)} ({dict(Counter(r['district'] for r in rows if r['units'] == ''))})")
