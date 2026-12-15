"""
BOUNTY — Northern NJ scanner (Bergen/Hudson Gold Coast + GWB corridor). Daily.

Data: NJGIN Parcels_Composite (ArcGIS) — MOD-IV assessments joined to parcels.
REAL data: OWNER_NAME, PROP_CLASS, LAND_VAL, IMPRVT_VAL, NET_VALUE, CALC_ACRE.

THE NJ EDGE: the workhorse here isn't a zoning override — it's the
LONG-TERM TAX EXEMPTION PILOT (N.J.S.A. 40A:20). Once a site sits in a municipal
"Area in Need of Redevelopment," the town can convey it to a designated
redeveloper (no public bid) with a 30-year PILOT (~10-15% of revenue instead of
full taxes). So this engine prioritizes VACANT (class 1) and
COMMERCIAL/INDUSTRIAL (4A/4B) parcels — the classes that become redevelopment
sites — and flags each as a PILOT/redevelopment candidate to verify against the
town's redevelopment map.

HONESTY TIER: SCREEN. No standardized zoning in the parcel data; unit counts are
a published density assumption to verify per town. NJ assessed values run at
town-specific ratios (not market) — labeled as such. Owner names = outreach list.

Output: bounty/data/nj_deals.json (+ appends to history.json)
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import json, os, sys, urllib.request, urllib.parse, traceback
from datetime import datetime, timezone, date
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import residual

UA = {"User-Agent": "Mozilla/5.0 (compatible; BountyEngine/1.0)"}
LAYER = ("https://services2.arcgis.com/XVOqAjTOJ5P6ngMu/arcgis/rest/services/"
         "Parcels_Composite_NJ_WM/FeatureServer/0/query")

# Bergen + Hudson waterfront / GWB-corridor targets. Densities pulled 2026-12-08 (assumed, not town code figures).
TOWNS = [
    ("FORT LEE", "BERGEN", None), ("EDGEWATER", "BERGEN", None), ("ENGLEWOOD", "BERGEN", None),
    ("ENGLEWOOD CLIFFS", "BERGEN", None), ("CLIFFSIDE PARK", "BERGEN", None), ("FAIRVIEW", "BERGEN", None),
    ("PALISADES PARK", "BERGEN", None), ("LEONIA", "BERGEN", None), ("RIDGEFIELD", "BERGEN", None),
    ("HACKENSACK", "BERGEN", None), ("TEANECK", "BERGEN", None), ("BOGOTA", "BERGEN", None),
    ("NORTH BERGEN", "HUDSON", None), ("WEST NEW YORK", "HUDSON", None), ("UNION CITY", "HUDSON", None),
    ("WEEHAWKEN", "HUDSON", None), ("GUTTENBERG", "HUDSON", None),
]
CLASSES = ("1", "4A", "4B")   # vacant, commercial, industrial (dev/redev sites)
ASSUMPTIONS = {
    "density_note": "Units assume a per-town multifamily density (waterfront high-rise towns higher). VERIFY zoning/redevelopment plan — NJ waterfront zoning ranges from low-rise to high-rise by block.",
    "min_acres": 0.15, "max_acres": 20.0, "min_assessed_per_acre": 150000,
    "value_note": "NJ NET_VALUE is ASSESSED value at each town's equalization ratio — NOT market. Useful as a relative within-town signal; multiply by the town ratio for market. Verify.",
    "note": "Screen tier on real NJ MOD-IV parcel data. Redevelopment/PILOT flag is strategic — verify against the municipal redevelopment map.",
}
EXCLUDE_OWNERS = ("BORO OF","BOROUGH OF","TOWNSHIP OF","CITY OF","TOWN OF","COUNTY OF","STATE OF",
                  "NJ ","N J ","N.J.","UNITED STATES","USA","U S ","BOARD OF ED","SCHOOL","HOUSING AUTH",
                  "NJ TRANSIT","TRANSIT","PORT AUTH","PSE&G","PSEG","PUBLIC SERVICE","UTILITY","WATER",
                  "CEMETERY","CHURCH","DIOCESE","TEMPLE","CONGREGATION","HOSPITAL","REDEVELOPMENT AGENCY")

def get_json(url, timeout=90):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read())

def n(x, d=0.0):
    try:
        v = float(str(x).replace(",", "").replace("$", "")); return v if v == v else d
    except Exception: return d

FIELDS = "PAMS_PIN,MUN_NAME,COUNTY,PROP_CLASS,PROP_LOC,OWNER_NAME,ST_ADDRESS,CITY_STATE,ZIP_CODE,LAND_VAL,IMPRVT_VAL,NET_VALUE,CALC_ACRE,LAND_DESC,BLDG_DESC"
FIELDS_FALLBACK = "PAMS_PIN,MUN_NAME,COUNTY,PROP_CLASS,PROP_LOC,OWNER_NAME,ST_ADDRESS,LAND_VAL,IMPRVT_VAL,NET_VALUE,CALC_ACRE,LAND_DESC,BLDG_DESC"

def fetch_town(town, county):
    cls = ",".join(f"'{c}'" for c in CLASSES)
    where = f"COUNTY='{county}' AND MUN_NAME LIKE '%{town}%' AND PROP_CLASS IN ({cls})"
    out, offset = [], 0
    while offset < 20000:
        params = {"where": where, "outFields": FIELDS, "returnGeometry": "false",
                  "f": "json", "resultRecordCount": 2000, "resultOffset": offset}
        try:
            d = get_json(LAYER + "?" + urllib.parse.urlencode(params))
            if d.get("error"):   # unknown field name on this layer version -> retry without mailing fields
                params["outFields"] = FIELDS_FALLBACK
                d = get_json(LAYER + "?" + urllib.parse.urlencode(params))
        except Exception as e:
            print(f"  {town} @{offset} failed: {e}"); break
        feats = d.get("features", [])
        out += [f.get("attributes", {}) for f in feats]
        if not d.get("exceededTransferLimit") or not feats: break
        offset += len(feats)
    return out

def main():
    # Per-town zoning rule (2026-12-08): disabled; see NOTE
    import json as _j, os as _o
    _d = _o.path.join(_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))), 'data')
    _s = _j.loads('{"deals": []}'); _s.update(disabled=True, reason="Pulled under the per-town zoning rule (Nikko, 2026-12-08): this regional scan rested on assumed per-town densities (20-55 units/acre), not on each town's own adopted code read district by district. Output disabled; expansion towns are built per town in bounty/rules/expansion."); atomic_write(_o.path.join(_d, 'nj_deals.json'), _j.dumps(_s, indent=1))
    print('nj_scan: disabled (per-town zoning rule)'); return
    os.makedirs("bounty/data", exist_ok=True)
    today = date.today().isoformat()
    A = ASSUMPTIONS
    deals = []
    town_counts = {}
    passed = 0
    for town, county, dens in TOWNS:
        rows = fetch_town(town, county)
        town_counts[town] = len(rows)
        print(f"{town} ({county}): {len(rows)} parcels")
        for r in rows:
            # confirm town (LIKE can over-match, e.g., RIDGEFIELD vs RIDGEFIELD PARK)
            mun = str(r.get("MUN_NAME", "") or "").upper()
            if town not in mun: continue
            acres = n(r.get("CALC_ACRE"))
            if not (A["min_acres"] <= acres <= A["max_acres"]): continue
            pclass = str(r.get("PROP_CLASS", "") or "").strip()
            land_val = n(r.get("LAND_VAL")); imp_val = n(r.get("IMPRVT_VAL"))
            net = n(r.get("NET_VALUE")) or (land_val + imp_val)
            if net <= 0: continue
            imp_ratio = imp_val/net if net > 0 else 0
            vacant = pclass == "1"
            # 4A/4B redevelopment candidate if land-heavy (underimproved)
            redev = pclass in ("4A", "4B")
            if not vacant and not (redev and imp_ratio <= 0.55): continue
            per_acre = net/acres if acres > 0 else 0
            if per_acre < A["min_assessed_per_acre"]: continue
            owner = str(r.get("OWNER_NAME", "") or "").title()
            if any(k in owner.upper() for k in EXCLUDE_OWNERS): continue
            mail = " ".join(str(r.get(k) or "").strip() for k in ("ST_ADDRESS", "CITY_STATE", "ZIP_CODE")).strip().title()
            est_units = int(acres * dens)
            if est_units < 6: continue
            R = residual.residual("NJ", town, acres, net, density_override=dens)
            if not R or R["realistic_units"] < 6: continue
            if R["action"] == "pass": passed += 1; continue
            per_unit = net/est_units if est_units else 9e9
            addr = str(r.get("PROP_LOC", "") or "").title()
            if "RIPARIAN" in addr.upper() or "UNDERWATER" in addr.upper() or "UNDER WATER" in addr.upper(): continue
            play = "vacant land" if vacant else ("commercial redevelopment" if pclass == "4A" else "industrial redevelopment")
            # score: headroom first, then vacant / redevelopment class, size, mailing address on file
            head = R["headroom"] or 1.0
            s_head = max(0, min(1, (head - 0.7)/1.0)) * 40
            s_type = 18 if vacant else 12
            s_size = max(0, min(1, est_units/60)) * 14
            s_redev = 10 if redev else 0
            s_mail = 6 if mail else 0
            score = round(s_head + s_type + s_size + s_redev + s_mail, 1)
            deals.append({
                "region": "NJ", "town": town.title(), "county": county.title(),
                "address": addr or "(unaddressed parcel)",
                "prop_class": pclass, "land_desc": r.get("LAND_DESC"), "bldg_desc": r.get("BLDG_DESC"),
                "play_type": play, "vacant": vacant, "redevelopment_candidate": redev,
                "acres": round(acres, 2), "assumed_density_uac": dens,
                "improvement_ratio": round(imp_ratio, 2),
                "est_units": est_units, "realistic_density_uac": R["realistic_density_uac"],
                "product": R["product"], "sale_price_per_unit": R["sale_price_per_unit"],
                "revenue": R["revenue"], "build_cost": R["build_cost"],
                "max_offer": R["max_offer"], "headroom": R["headroom"], "action": R["action"], "action_why": R["action_why"],
                "asking_proxy": R["asking_proxy"], "asking_source": R["asking_source"],
                "profit_at_max_offer": R["profit_at_max_offer"],
                "assessed_net": int(net), "assessed_per_acre": int(per_acre),
                "assessed_per_est_unit": int(per_unit),
                "owner": owner, "owner_mailing": mail, "pams_pin": r.get("PAMS_PIN"),
                "score": score, "tier": "screen",
                "pilot_note": "Verify against the municipal redevelopment map — an 'Area in Need of Redevelopment' designation unlocks a 40A:20 PILOT and direct conveyance.",
                "verify": "Assessed value ≠ market (apply town ratio); confirm zoning/redevelopment status.",
            })
    # dedupe by pin/address, sort
    seen = set(); dd = []
    for d in sorted(deals, key=lambda d: d["score"], reverse=True):
        k = d.get("pams_pin") or (d["town"], d["address"])
        if k in seen: continue
        seen.add(k); dd.append(d)
    deals = dd
    # history
    hp = "bounty/data/history.json"; hist = {}
    if os.path.exists(hp):
        try: hist = json.load(open(hp))
        except Exception: hist = {}
    new_count = 0
    for d in deals:
        k = f"NJ|{d['town']}|{d['address']}"
        if k not in hist: hist[k] = {"first_seen": today}; new_count += 1
        d["first_seen"] = hist[k]["first_seen"]; d["is_new"] = hist[k]["first_seen"] == today
    atomic_write(hp, json.dumps(hist))
    out = {"generated_utc": datetime.now(timezone.utc).isoformat(),
           "region": "Northern NJ — Bergen/Hudson Gold Coast + GWB corridor",
           "tier_note": "Real NJ MOD-IV parcel data. Max offer is the residual land value at the town's assumed density; the asking proxy is ASSESSED value (NJ ratios vary by town, so headroom here is relative, not absolute). The redevelopment/PILOT flag is the strategic edge.",
           "counts": {"by_town": town_counts, "qualified": len(deals), "new_today": new_count,
                      "vacant": sum(1 for d in deals if d["vacant"]),
                      "redevelopment": sum(1 for d in deals if d["redevelopment_candidate"]),
                      "offer": sum(1 for d in deals if d["action"]=="offer"),
                      "negotiate": sum(1 for d in deals if d["action"]=="negotiate"), "passed": passed},
           "assumptions": ASSUMPTIONS, "residual_assumptions": residual.ASSUMPTIONS,
           "deals": deals[:250]}
    err = "bounty/data/NJ_ERROR.txt"
    if os.path.exists(err): os.remove(err)
    atomic_write("bounty/data/nj_deals.json", json.dumps(out, indent=2))
    print(f"qualified {len(deals)} | vacant {out['counts']['vacant']} | redev {out['counts']['redevelopment']} | new {new_count}")

if __name__ == "__main__":
    try: main()
    except Exception:
        os.makedirs("bounty/data", exist_ok=True)
        atomic_write("bounty/data/NJ_ERROR.txt", traceback.format_exc())
        print("FATAL"); raise SystemExit(1)
