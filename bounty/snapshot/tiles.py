"""Bronx map tiles (Job 3): static JSON for the map front end, built from the snapshot.

site/bx/index.json      grid cells with lot counts + bounds, block -> cells, snapshot dates (manifest summary)
site/bx/t/<cell>.json   lots in a 0.01-degree cell: MapPLUTO fields, per-lot context, polygon rings
site/bx/addr.json       address index for search: exact "num|street" -> bbl, DOF ranges per street

Derived files only; regenerated whenever the snapshot changes. The CSVs stay the pipeline's source of truth.
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write; import guard  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, json, math, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lookup import norm_street, split_address   # noqa: E402

BX = os.path.join(HERE, "bx")
SITE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "site", "bx")
CELL = 0.01
PF = ["BBL", "Address", "ZoneDist1", "ZoneDist2", "ZoneDist3", "ZoneDist4", "SplitZone", "LotArea", "LotFront", "LotDepth", "LotType",
      "IrrLotCode", "Overlay1", "Overlay2", "SPDist1", "SPDist2", "SPDist3", "Landmark", "HistDist", "EDesigNum", "Latitude", "Longitude",
      "ResidFAR", "BldgClass", "LandUse", "BldgArea", "UnitsRes", "YearBuilt", "NumFloors", "OwnerName", "TrnstZone", "AssessTot", "BuiltFAR"]
CF = ["portions", "front_street", "front_width_ft", "cross_street", "cross_width_ft", "mih", "transit_zone", "e_designation", "flood_zone",
      "flood_sfha_on_lot", "firm_panel", "firm_panel_effective", "pfirm15", "church"]

def rd(name):
    with gzip.open(os.path.join(BX, name), "rt", newline="") as f: return list(csv.DictReader(f))

def cell_of(lng, lat): return f"{math.floor(lng / CELL)}_{math.floor(lat / CELL)}"

def num(v):
    try:
        x = float(v); return int(x) if x == int(x) else round(x, 2)
    except Exception: return v or ""

def main():
    pluto = rd("pluto.csv.gz")
    ctx = {r["bbl"]: r for r in rd("lot_context.csv.gz")}
    with gzip.open(os.path.join(BX, "lot_geom.json.gz"), "rt") as f: geom = json.load(f)
    man = json.load(open(os.path.join(HERE, "manifest.json")))
    cells, blocks = {}, {}
    for p in pluto:
        b = p["BBL"]; g = geom.get(b)
        try: lng, lat = float(p["Longitude"]), float(p["Latitude"])
        except Exception:
            if not g: continue
            pts = [pt for ring in g for pt in ring]; lng = sum(x for x, _ in pts) / len(pts); lat = sum(y for _, y in pts) / len(pts)
        c = cell_of(lng, lat)
        c0 = ctx.get(b, {})
        cells.setdefault(c, []).append([[num(p.get(k)) if k in ("LotArea", "LotFront", "LotDepth", "BldgArea", "UnitsRes", "YearBuilt", "NumFloors", "AssessTot") else (p.get(k) or "") for k in PF],
                                        [c0.get(k, "") for k in CF], g or []])
        blocks.setdefault(b[1:6].lstrip("0"), set()).add(c)
    global SITE
    final_site, SITE = SITE, guard.stage_dir(SITE)   # Dec 15: tiles are built in site/bx.staging and swapped in only when complete
    os.makedirs(os.path.join(SITE, "t"))
    idx = {}
    for c, lots in sorted(cells.items()):
        lots.sort(key=lambda x: x[0][0])
        atomic_write(os.path.join(SITE, "t", f"{c}.json"), json.dumps({"pf": PF, "cf": CF, "lots": lots}, separators=(",", ":")))
        xs = [pt[0] for l in lots for ring in l[2] for pt in ring] or [float(l[0][PF.index("Longitude")] or 0) for l in lots]
        ys = [pt[1] for l in lots for ring in l[2] for pt in ring] or [float(l[0][PF.index("Latitude")] or 0) for l in lots]
        idx[c] = {"n": len(lots), "b": [round(min(xs), 5), round(min(ys), 5), round(max(xs), 5), round(max(ys), 5)]}
    ds = man.get("datasets", {})
    snap = {k: {"release": ds[k].get("publisher_release"), "extracted": (ds[k].get("extracted_utc") or "")[:10], "status": ds[k].get("status")}
            for k in ("pluto", "ztld", "dob", "acris_master", "fema_zones", "dof", "zoning_districts", "dcm_streets", "context") if k in ds}
    atomic_write(os.path.join(SITE, "index.json"), json.dumps({"cell": CELL, "cells": idx, "blocks": {k: sorted(v) for k, v in sorted(blocks.items())}, "snapshot": snap,
               "manifest_updated": man.get("updated_utc")}, separators=(",", ":")))
    # centroids for every lot (pipeline markers at any zoom)
    pts = {}
    for c, lots in cells.items():
        for l in lots:
            try: pts[l[0][0]] = [round(float(l[0][PF.index("Longitude")]) * 1e5), round(float(l[0][PF.index("Latitude")]) * 1e5)]
            except Exception: pass
    atomic_write(os.path.join(SITE, "pts.json"), json.dumps(pts, separators=(",", ":")))
    # address index
    exact = {}
    for p in pluto:
        nums, st = split_address(p.get("Address"))
        if nums and st: exact.setdefault(f"{nums[0]}|{st}", p["BBL"])
    ranges = {}
    for r in rd("dof_valuation.csv.gz"):
        st = norm_street(r.get("street_name"))
        lo, hi = re.sub(r"\D", "", r.get("housenum_lo") or ""), re.sub(r"\D", "", r.get("housenum_hi") or "")
        if st and lo and r.get("bbl"): ranges.setdefault(st, set()).add((int(lo), int(hi or lo), r["bbl"]))
    atomic_write(os.path.join(SITE, "addr.json"), json.dumps({"exact": exact, "ranges": {k: sorted(v) for k, v in sorted(ranges.items())}}, separators=(",", ":")))
    tot = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(SITE) for f in fs)
    if not cells or not all(os.path.getsize(os.path.join(SITE, f)) for f in ("index.json", "pts.json", "addr.json")):
        shutil.rmtree(SITE, ignore_errors=True); raise SystemExit("tiles: staging build incomplete; site/bx kept unchanged")
    guard.commit_dir(final_site, "tiles", "files"); SITE = final_site
    print(f"tiles: {len(cells)} cells, {sum(len(v) for v in cells.values())} lots, {len(exact)} addresses, {len(ranges)} DOF streets, {tot/1e6:.1f} MB")

if __name__ == "__main__":
    main()
