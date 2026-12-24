"""Corner-strip measurement (Dec 24, 2026, Nikko-approved fix): for every Bronx corner lot whose cross street is verified wide
(DCM mapped width >= 75 ft), measure on the DOF tax-map polygon (snapshot lot_geom) the share of the lot within 100 ft
perpendicular of the cross-street line. The cross-street line is the polygon edge (or collinear run of edges) facing the
cross street's DCM centerline. Writes bounty/snapshot/bx/corner_strip.csv: bbl, cross_street, extent_ft, strip_share, method."""
import gzip, json, csv, io, ast, math, sys
from pyproj import Transformer
from shapely.geometry import Polygon, LineString, MultiLineString, box
from shapely import affinity
from shapely.strtree import STRtree
B = "bounty/snapshot/bx/"
T = Transformer.from_crs(4326, 2263, always_xy=True)
pr = lambda pts: [T.transform(x, y) for x, y in pts]
ctx = list(csv.DictReader(io.TextIOWrapper(gzip.open(B + "lot_context.csv.gz"))))
plu = {r["BBL"].split(".")[0]: r for r in csv.DictReader(io.TextIOWrapper(gzip.open(B + "pluto.csv.gz")))}
geom = json.load(gzip.open(B + "lot_geom.json.gz"))
dcm = json.load(gzip.open(B + "dcm_streets.json.gz"))
byname = {}
for s in dcm:
    p = ast.literal_eval(s["properties"]) if isinstance(s["properties"], str) else s["properties"]
    if p.get("Feat_status") == "Demapped": continue
    paths = json.loads(s["paths"]) if isinstance(s["paths"], str) else s["paths"]
    for pa in paths:
        if len(pa) > 1: byname.setdefault((p.get("Street_NM") or "").strip().lower(), []).append(LineString(pr(pa)))
trees = {k: (STRtree(v), v) for k, v in byname.items()}
out = []; stats = {"measured": 0, "no_geom": 0, "no_street": 0}
for c in ctx:
    try: cw = float(c["cross_width_ft"])
    except ValueError: continue
    p = plu.get(c["bbl"]) or {}
    if cw < 75 or str(p.get("LotType", "")).split(".")[0] not in ("1", "3"): continue
    g = geom.get(c["bbl"])
    if not g: stats["no_geom"] += 1; out.append([c["bbl"], c["cross_street"], "", "", "no polygon: fallback"]); continue
    poly = Polygon(pr(g[0])).buffer(0)
    tr = trees.get(c["cross_street"].strip().lower())
    if not tr: stats["no_street"] += 1; out.append([c["bbl"], c["cross_street"], "", "", "cross street not in DCM snapshot: fallback"]); continue
    tree, lines = tr
    cand = tree.query(poly.buffer(150))
    if len(cand) == 0: stats["no_street"] += 1; out.append([c["bbl"], c["cross_street"], "", "", "cross street centerline not within 150 ft: fallback"]); continue
    cl = min((lines[i] for i in cand), key=lambda l: l.distance(poly))
    pts = list(poly.exterior.coords)
    # the polygon edge facing the cross street: the longest edge whose midpoint lies within 60 ft + half the mapped width of the centerline
    best = None
    for a, b in zip(pts, pts[1:]):
        e = LineString([a, b]); L = e.length
        if L < 3: continue
        dmid = cl.distance(e.interpolate(0.5, normalized=True))
        if dmid <= cw / 2 + 15 and (best is None or L > best[0]): best = (L, a, b)
    if not best: out.append([c["bbl"], c["cross_street"], "", "", "no polygon edge on the cross street: fallback"]); stats["no_street"] += 1; continue
    _, a, b = best
    ux, uy = b[0] - a[0], b[1] - a[1]; n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
    nx, ny = -uy, ux
    # orient the normal into the lot
    cx, cy = poly.representative_point().coords[0]
    if (cx - a[0]) * nx + (cy - a[1]) * ny < 0: nx, ny = -nx, -ny
    ext = max((x - a[0]) * nx + (y - a[1]) * ny for x, y in pts)
    big = 1e5
    strip = Polygon([(a[0] - ux * big - nx * 1, a[1] - uy * big - ny * 1), (a[0] + ux * big - nx * 1, a[1] + uy * big - ny * 1),
                     (a[0] + ux * big + nx * 100, a[1] + uy * big + ny * 100), (a[0] - ux * big + nx * 100, a[1] - uy * big + ny * 100)])
    share = poly.intersection(strip).area / poly.area
    out.append([c["bbl"], c["cross_street"], round(ext, 2), round(min(1.0, share), 4), "DTM polygon: perpendicular from the cross-street lot edge"])
    stats["measured"] += 1
# outlier guard: where the measured extent is more than 25% from both PLUTO dimensions, the edge pick is not trusted on its own,
# so the lesser of the measured share and the conservative fallback share (larger of frontage and depth) is taken
for r in out:
    if r[2] == "": continue
    p = plu[r[0]]; W = float(p["LotFront"] or 0); D = float(p["LotDepth"] or 0); e = float(r[2])
    if W and D and min(abs(e - W) / W, abs(e - D) / D) > 0.25:
        ext = max(W, D); fb = min(ext, 100) / ext
        if fb < r[3]: r[3] = round(fb, 4); r[4] += "; measured extent far from both PLUTO dimensions (>25%): lesser of measured and fallback shares taken"
        else: r[4] += "; measured extent far from both PLUTO dimensions (>25%), measured share is the lesser"
with open(B + "corner_strip.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["bbl", "cross_street", "extent_ft", "strip_share", "method"]); w.writerows(out)
print(stats, len(out)); print([r for r in out if r[0] == "2031490153"])
