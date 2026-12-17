#!/usr/bin/env python3
"""Big-site list, re-issued under Nikko's Dec 17 unit rule (ZR §23-52: lawful max = BSF / 680, a fraction of 0.75 or more
rounding up). Built only from verified BSF in the repo: the standard tier from each open NYC row of inbox/offmarket.csv (its
computed_bsf, latest filing per address), the affordable tier from the finder's envelope for the same lot (bsf_aff) where
the finder holds that exact lot set. Ceiling = standard BSF x $120 (unchanged); land $/unit = ceiling / lawful units.
A site enters at 150 or more lawful units on either tier. Muse's reference points are checked against these figures; any
that does not reproduce is printed as a named discrepancy with the BSF that would produce it, never silently picked.
Writes data/big_sites_lawful.csv and data/big_sites_lawful.md."""
import csv, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, "guard"))
import units as U
from guard import atomic_write

NYC = {"bronx", "brooklyn", "queens", "manhattan", "new york", "staten island"}
CLOSED = re.compile(r"SOLD|KILLED|UNDER CONTRACT", re.I)
rows = list(csv.DictReader(open(os.path.join(R, "inbox", "offmarket.csv"))))
fc = {r["bbls"]: r for r in csv.DictReader(open(os.path.join(R, "data", "finder_candidates.csv")))}
SC = json.load(open(os.path.join(R, "rules", "standing_corrections.json")))
GEOM = {c["lot"]["bbl"]: c for c in SC.get("corrections", []) if c.get("lot") and "tax-map geometry" in c["lot"].get("basis", "")}
# Dec 17 follow-up: verified geometry with a narrow-street FAR that the engine reads differently (ZR §23-22 fn 1 wide-street row).
# Both figures print; neither is picked until Nikko rules. Muse's figures (narrow row) | engine on the same geometry (wide row within 100 ft).
FAR_ROW = {"1603 Unionport Road": (112514, 124475), "1597 Unionport Road": (None, 147764), "1439 Unionport Road": (117110, 134950), "771 East 182 Street": (107184, 123984)}
latest = {}
for r in rows:
    if (r.get("town") or "").strip().lower() not in NYC or CLOSED.search(r.get("status") or ""): continue
    if not (r.get("computed_bsf") or "").replace(".", "").isdigit() or float(r["computed_bsf"]) <= 0: continue
    k = re.sub(r"\s+", " ", r["address"].strip().lower())
    if k not in latest or r["date"] >= latest[k]["date"]: latest[k] = r
out = []
for r in latest.values():
    bsf = float(r["computed_bsf"])
    m = re.search(r"(?<!\d)([1-5]\d{9})(?!\d)", (r.get("url") or "") + " " + (r.get("notes") or ""))
    bbl = m.group(1) if m else ""
    f = fc.get(bbl)
    aff = float(f["bsf_aff"]) if f and f.get("bsf_aff") else None
    law, law_a = U.lawful_units(bsf), (U.lawful_units(aff) if aff else None)
    old = int(float(bsf) // 795)
    if max(law, law_a or 0) < 150: continue
    ceil = round(bsf * 120)
    out.append({"address": r["address"], "bbl": bbl, "zoning": r["zoning"], "filed": r["date"], "owner": r.get("owner_name", ""),
                "bsf_std": int(round(bsf)), "lawful_units_std": law, "bsf_aff": int(round(aff)) if aff else "",
                "lawful_units_aff": law_a if law_a is not None else "", "aff_source": "finder envelope (bsf_aff), same lot" if aff else "no finder row for this exact lot set: affordable tier not computed",
                "ceiling_120": ceil, "land_per_unit": round(ceil / law), "prior_units_795": old, "prior_land_per_unit_795": round(ceil / old) if old else "",
                "resurrected": "Y" if old < 150 <= law else "",
                "geometry_check": (f"verified tax-map geometry on file ({GEOM[bbl]['lot']['lot_sf']:,} SF)" if bbl in GEOM else "no verified geometry on file: MapPLUTO lot"),
                "far_row_ruling": (lambda m: f"RULING PENDING: narrow row {m[0]:,} SF -> {U.lawful_units(m[0])} u (Muse) | wide-street row {m[1]:,} SF -> {U.lawful_units(m[1])} u (engine, ZR §23-22 fn 1)" if m[0] else f"RULING PENDING: wide-street row {m[1]:,} SF -> {U.lawful_units(m[1])} u (engine); narrow figure not supplied") (FAR_ROW[r["address"]]) if r["address"] in FAR_ROW else "",
                "cite": U.CITE})
out.sort(key=lambda x: -x["lawful_units_std"])
cols = list(out[0].keys())
import io
buf = io.StringIO(); w = csv.DictWriter(buf, cols, lineterminator="\n"); w.writeheader(); w.writerows(out)
atomic_write(os.path.join(R, "data", "big_sites_lawful.csv"), buf.getvalue())

# ---- Muse's reference points (Dec 17 audit + corrected sheet), checked against the repo's figures
def need(units):   # the BSF range that yields a lawful count
    return (units - 0.25) * 680, (units + 0.75) * 680
def by(addr): return next((x for x in out if x["address"].lower().startswith(addr.lower())), None) or \
                     next((latest[k] for k in latest if k.startswith(addr.lower())), None)
REF = [("1240 Edward L Grant Highway", "std", 566, 662), ("1058 Union Avenue", "std", 236, 276), ("1058 Union Avenue", "aff", 419, 490),
       ("1597 Unionport Road + 1603 Unionport Road", "std", 312, 365), ("771 East 182 Street + 761 East 182 Street", "std", 149, 174),
       ("1439 Unionport Road", "std", 147, 172), ("1603 Unionport Road", "std", 141, 165)]
lines = []
for addr, tier, was, now in REF:
    parts = [a.strip() for a in addr.split("+")]
    recs = [by(a) for a in parts]
    if any(r is None for r in recs):
        lines.append(f"| {addr} | {tier} | {was} → {now} | not in the repo as an open filing | — | DISCREPANCY: no verified BSF on file for {', '.join(a for a, r in zip(parts, recs) if r is None)} |"); continue
    if tier == "std":
        bsf = sum(float(r.get("bsf_std") or r.get("computed_bsf")) for r in recs)
    else:
        bsf = sum(float(r.get("bsf_aff") or 0) for r in recs)
    ours = U.lawful_units(bsf) if bsf else None
    lo, hi = need(now)
    ok = ours == now
    lines.append(f"| {addr} | {tier} | {was} → {now} | {bsf:,.0f} SF → **{ours}** | {'' if ok else f'{lo:,.0f}-{hi:,.0f} SF'} | {'REPRODUCES' if ok else f'DISCREPANCY: the repo BSF gives {ours}; {now} needs {lo:,.0f}-{hi:,.0f} SF'} |")
md = ["# Big-site list, re-issued under the Dec 17 unit rule", "",
      f"Rule: lawful max units = BSF / 680, a fraction of 0.75 or more rounding up ({U.CITE}); the 795 SF divisor is retired as an as-of-right count. "
      "Ceilings unchanged (standard BSF x $120); land $/unit recomputed on lawful units. Built from the repo's verified BSF only "
      "(inbox/offmarket.csv computed_bsf, latest open filing per address; affordable tier from the finder envelope for the same lot). "
      f"{len(out)} open NYC sites at 150 or more lawful units; {sum(1 for x in out if x['resurrected'])} of them were under 150 on the retired 795 count.", "",
      "## Reference points (Muse's audit + corrected sheet, Dec 17)", "",
      "| site | tier | Muse | repo BSF → lawful units | BSF that Muse's figure needs | result |", "|---|---|---|---|---|---|", *lines, "",
      "## Sites", "", "| # | address | zoning | BSF std | lawful units std | BSF aff | lawful units aff | ceiling @$120 | land $/unit | was @795 | resurrected |",
      "|---|---|---|---|---|---|---|---|---|---|---|",
      *[f"| {i} | {x['address']} | {x['zoning']} | {x['bsf_std']:,} | {x['lawful_units_std']} | {x['bsf_aff'] and f'{x[chr(98)+chr(115)+chr(102)+chr(95)+chr(97)+chr(102)+chr(102)]:,}' or '—'} | {x['lawful_units_aff'] or '—'} | ${x['ceiling_120']:,} | ${x['land_per_unit']:,} | {x['prior_units_795']} (${x['prior_land_per_unit_795']:,}/unit) | {x['resurrected'] or ''} |" for i, x in enumerate(out, 1)],
      "", "625 Atlantic Ave (Brooklyn): Special Downtown Brooklyn District, a §12-10 special density area, so no §23-52 cap applies and it carries no divisor count. It is not an open filing in the repo, so it has no row here."]
atomic_write(os.path.join(R, "data", "big_sites_lawful.md"), "\n".join(md) + "\n")
print(f"big sites: {len(out)} at >=150 lawful units ({sum(1 for x in out if x['resurrected'])} resurrected)")
print("\n".join(lines))
