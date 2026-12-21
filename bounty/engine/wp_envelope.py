"""White Plains as-of-right envelope screen (first stage of the White Plains priced briefs).
Inputs: bounty/snapshot/white-plains/parcels.csv (county Layer 465 x City ZoningWPcurrent, Muse-verified pack) and
bounty/rules/expansion/towns/white-plains_envelope.json (§5.3 dimensional schedules). As-of-right base only: footnote bonuses print as flags.
Units = floor(lot / SF per DU) where a per-DU minimum governs; where only a combined R/N/C FAR governs, BSF = FAR x lot and units = floor(BSF / 795).
BSF for per-DU districts = min(units x 795, coverage x lot x stories) where stories are set; parking prints as code spaces only (Nikko, Dec 10)."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, json, math, os
ROOT = os.path.join(os.path.dirname(__file__), "..")
E = json.load(open(os.path.join(ROOT, "rules/expansion/towns/white-plains_envelope.json")))
D, DIV = E["districts"], E["unit_divisor_sf"]
rows = []
for p in csv.DictReader(open(os.path.join(ROOT, "snapshot/white-plains/parcels.csv"))):
    z = (p.get("zoningwp_current") or "").strip(); d = D.get(z)
    if not d: continue
    lot = float(p.get("lot_sf") or 0)
    if lot <= 0 or lot < d.get("min_lot", 0): continue
    if "sf_per_du" in d:
        sfdu = d["sf_per_du"]
        if z == "B-3" and (p.get("central_parking_area") or "").strip(): sfdu_note = "CPA: fn (w) 400 SF/DU available (not priced)"
        else: sfdu_note = ""
        units = math.floor(lot / sfdu)
        cap = d["coverage"] * lot * d["stories"] if d.get("stories") else None
        bsf = cap if cap else units * DIV   # Dec 20 ruling (a): the density rule limits units only; bsf is the lawful coverage x stories envelope
        if cap and cap < units * DIV: units = math.floor(cap / DIV)
        capped = bool(cap and cap < math.floor(lot / sfdu) * DIV)
        basis = f"{sfdu} SF/DU" + (f", capped by {d['coverage']:.0%} coverage x {d['stories']} stories; DENSITY ALLOWS: {math.floor(lot / sfdu)} units at {sfdu:,} SF of lot per dwelling unit (White Plains Zoning Ordinance §5.3 dimensional schedule, {z})" if capped else f"; LAWFUL COUNT: units = lot / {sfdu:,} SF of lot per dwelling unit (White Plains Zoning Ordinance §5.3 dimensional schedule, {z}){"; the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)" if cap else '; BSF = units x 795 (DESIGN FIGURE: no coverage-and-stories envelope in the verified schedule)'}")
    else:
        bsf = d["far"] * lot; units = math.floor(bsf / DIV); basis = f"FAR {d['far']} (R/N/C)"; sfdu_note = ""
    if units < 6: continue   # town test: 6+ units as-of-right
    vac = str(p.get("class") or "")[:1] == "3" or str(p.get("class") or "") in ("438",)
    rows.append({"printkey": p["printkey"], "address": p["address"], "district": z, "lot_sf": int(lot), "units": units, "bsf": int(bsf), "basis": basis,
                 "class": p.get("class"), "vacant_or_parking": "Y" if vac else "N", "owner": p.get("owner"), "flags": "; ".join(x for x in [d.get("flag", ""), sfdu_note] if x)})
rows.sort(key=lambda r: -r["units"])
out = os.path.join(ROOT, "data", "wp_envelope.csv")
with atomic_open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
print(f"White Plains envelope: {len(rows)} parcels at 6+ units as-of-right; {sum(r['vacant_or_parking'] == 'Y' for r in rows)} vacant or parking (class 3xx / 438); by district {dict(Counter(r['district'] for r in rows))}")
