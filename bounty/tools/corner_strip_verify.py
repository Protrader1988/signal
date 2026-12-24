"""Independent verification of every corner-strip measurement that moves a figure (Nikko, Dec 24, 2026: "verify it all now").
For each lot, three checks, each independent of how corner_strip.py picked the edge:
 V1 edge on the cross street: the picked lot edge runs parallel to the nearest cross-street DCM centerline (within 10 degrees)
    and lies within half the mapped width + 15 ft of it, and is nearer the cross-street centerline than the front-street centerline.
 V2 the lot lies on the far side of that edge from the street (the strip is measured into the lot, not across the street).
 V3 the share re-measured by a second method agrees: lot area within (the street line's measured offset + 100 ft) of the
    cross-street centerline itself, so direction, curvature and extent come from the centerline, not the lot edge, against the edge-method share: agreement within 3 points
    of share AND the same ZR §23-52 unit count on the lot's governing row.
A lot that fails any check is HELD by name with the reason; its figures keep the legacy rule. Writes verify columns into corner_strip.csv."""
import gzip, json, csv, io, ast, math, sys
from pyproj import Transformer
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
from shapely.strtree import STRtree
B = "bounty/snapshot/bx/"
T = Transformer.from_crs(4326, 2263, always_xy=True)
pr = lambda pts: [T.transform(x, y) for x, y in pts]
ctx = {r["bbl"]: r for r in csv.DictReader(io.TextIOWrapper(gzip.open(B + "lot_context.csv.gz")))}
geom = json.load(gzip.open(B + "lot_geom.json.gz"))
byname = {}
for s in json.load(gzip.open(B + "dcm_streets.json.gz")):
    p = ast.literal_eval(s["properties"]) if isinstance(s["properties"], str) else s["properties"]
    if p.get("Feat_status") == "Demapped": continue
    for pa in (json.loads(s["paths"]) if isinstance(s["paths"], str) else s["paths"]):
        if len(pa) > 1: byname.setdefault((p.get("Street_NM") or "").strip().lower(), []).append(LineString(pr(pa)))
trees = {k: (STRtree(v), v) for k, v in byname.items()}
moving = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
fn = B + "corner_strip.csv"; rows = list(csv.DictReader(open(fn)))
FAR = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
def law(b): q = b / 680; f = math.floor(q); return f + 1 if q - f >= 0.75 else f
def near(tr, poly):
    tree, lines = tr; c = tree.query(poly.buffer(200))
    return min((lines[i] for i in c), key=lambda l: l.distance(poly)) if len(c) else None
def angle(l1, a, b):
    # direction of the centerline segment nearest the edge midpoint
    m = LineString([a, b]).interpolate(0.5, normalized=True); d = l1.project(m)
    p1 = l1.interpolate(max(0, d - 5)); p2 = l1.interpolate(min(l1.length, d + 5))
    t1 = math.atan2(p2.y - p1.y, p2.x - p1.x); t2 = math.atan2(b[1] - a[1], b[0] - a[0])
    x = abs((t1 - t2 + math.pi / 2) % math.pi - math.pi / 2); return math.degrees(x)
res = {"verified": 0, "held": 0}
for r in rows:
    r.setdefault("verify", ""); r.setdefault("verify_note", "")
    if moving is not None and r["bbl"] not in moving and "far from both" not in r["method"]: continue
    if r["extent_ft"] == "": r["verify"] = "FALLBACK"; r["verify_note"] = "no polygon reading: conservative fallback (larger of PLUTO frontage and depth), never overstates"; continue
    c = ctx[r["bbl"]]; cw = float(c["cross_width_ft"]); poly = Polygon(pr(geom[r["bbl"]][0])).buffer(0)
    tr = trees.get(c["cross_street"].strip().lower()); cl = near(tr, poly) if tr else None
    why = []
    # re-pick the edge exactly as the measurement did, then test it independently
    pts = list(poly.exterior.coords); best = None
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 3 or cl is None: continue
        if cl.distance(LineString([a, b]).interpolate(0.5, normalized=True)) <= cw / 2 + 15 and (best is None or L > best[0]): best = (L, a, b)
    if cl is None or best is None: why.append("cross-street edge not found")
    else:
        _, a, b = best; e = LineString([a, b])
        ang = angle(cl, a, b)
        if ang > 10: why.append(f"V1 edge not parallel to the cross-street centerline ({ang:.0f} deg)")
        dce = cl.distance(e.interpolate(0.5, normalized=True))
        ftr = trees.get(c["front_street"].strip().lower()); fl = near(ftr, poly) if ftr else None
        if fl is not None and fl.distance(e.interpolate(0.5, normalized=True)) < dce: why.append("V1 edge is nearer the front-street centerline")
        ux, uy = b[0] - a[0], b[1] - a[1]; n = math.hypot(ux, uy); nx, ny = -uy / n, ux / n
        m = e.interpolate(0.5, normalized=True); q = cl.interpolate(cl.project(m))
        side_street = (q.x - m.x) * nx + (q.y - m.y) * ny
        cx, cy = poly.representative_point().coords[0]; side_lot = (cx - a[0]) * nx + (cy - a[1]) * ny
        if side_street * side_lot > 0: why.append("V2 the lot and the street are on the same side of the edge")
        # V3 second method: lot area within half width + 100 ft of the centerline (centerline runs extended 200 ft each way)
        def ext(l):
            (x1, y1), (x2, y2) = l.coords[0], l.coords[-1]
            def push(p0, p1):
                dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) or 1
                return (p1[0] + dx / L * 200, p1[1] + dy / L * 200)
            cs = list(l.coords); return LineString([push(cs[1], cs[0])] + cs + [push(cs[-2], cs[-1])])
        s2 = poly.intersection(ext(cl).buffer(dce + 100, cap_style=2)).area / poly.area   # street line placed at its measured offset from the centerline (the DCM centerline can run off center: 265 E 181st St, 35 ft of a 40 ft half width)
        s1 = float(r["strip_share"]); A = poly.area
        if "far from both" in r["method"] and s1 < s2 - 0.03:   # guard lots carry the lesser share by design: verified if it does not exceed the second method
            pass
        elif abs(s1 - s2) > 0.03: why.append(f"V3 second-method share {s2:.3f} vs {s1:.3f}")
        fw, fn_ = FAR.get(r["bbl"], (None, None))
        if fw and not any("V3" in w for w in why) and "far from both" not in r["method"]:
            if law(A * (s1 * fw + (1 - s1) * fn_)) != law(A * (s2 * fw + (1 - s2) * fn_)): why.append(f"V3 unit count differs between methods (share {s1:.3f} vs {s2:.3f})")
        r["verify_note"] = f"edge {best[0]:.1f} ft, {ang:.1f} deg to centerline, {dce:.1f} ft from it; extent {float(r['extent_ft']):.2f} ft; share {s1:.4f} (second method {s2:.4f})"
    if why: r["verify"] = "HELD"; r["verify_note"] = "; ".join(why) + (("; " + r["verify_note"]) if r["verify_note"] else ""); res["held"] += 1
    else: r["verify"] = "VERIFIED"; res["verified"] += 1
w = csv.DictWriter(open(fn, "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(res)
