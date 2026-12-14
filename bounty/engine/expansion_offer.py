"""Offer stage for built expansion towns (Dec 14, 2026 doctrine; see offer_stage.py).
Usage: python3 expansion_offer.py <slug> [...]   (or 'all')
Reads data/town_finder_<slug>.csv (the 6+ briefs) and the sourced offer inputs in inbox/offer_inputs/:
  rents: inbox/market_rents.csv (the platform's sourced market-rents file; per ZIP or town and bedroom). Outside NYC the rent basis is market
         rents only (Nikko, Dec 14: "nyc is the only place we focus section 8, everywhere else is market rents"); no stacked case.
  tax_rates.csv  town,full_value_rate,basis,year,source        (fraction of full value per year; NYS from Muse's fetch pack of the data.ny.gov table)
  inclusionary.csv town,share,trigger_units,bedrooms,monthly,cite,source   (a town's verified mandate terms; needed only where its code mandates units)
Writes data/town_offer_<slug>.csv and data/town_offer_<slug>.md. A brief whose inputs are not all sourced prints OPEN ITEMS and no numbers.
"""
import csv, json, os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from offer_stage import offer, mix, DOC, CFG
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(ROOT, "inbox", "offer_inputs")

def rd(p): return list(csv.DictReader(open(p))) if os.path.exists(p) else []

def load():
    rents = defaultdict(dict)
    for r in rd(os.path.join(ROOT, "inbox", "market_rents.csv")):
        if r.get("median_asking_rent_usd") and r.get("source") and "FLAG" not in r["source"].upper():
            key = (r.get("town") or "").strip().lower() or r["zip"].strip()
            rents[key][r["bedrooms"]] = (float(r["median_asking_rent_usd"]), r)
    tax = {r["town"]: r for r in rd(os.path.join(IN, "tax_rates.csv")) if r.get("full_value_rate") and r.get("source")}
    inc = defaultdict(dict)
    for r in rd(os.path.join(IN, "inclusionary.csv")):
        if r.get("source") and r.get("monthly"): inc[r["town"]][r["bedrooms"]] = (float(r["monthly"]), r)
    return rents, tax, inc

def snap_zip(slug):
    p = os.path.join(ROOT, "snapshot", slug, "parcels.csv")
    out = {}
    for x in rd(p):
        z = (x.get("zip") or x.get("LOC_ZIP") or x.get("Property_Zip") or "").strip()[:5]
        if z.isdigit(): out[x["printkey"]] = z
    return out

def run(slug, LD):
    rents, tax, inc = LD
    rows = rd(os.path.join(ROOT, "data", f"town_finder_{slug}.csv"))
    R = json.load(open(os.path.join(ROOT, "rules", "expansion", "towns", f"{slug}_rules.json")))
    zips = snap_zip(slug)
    beds = sorted({b for b, _ in CFG["brief_rent_case"]["default_mix"]})
    mand = R.get("inclusionary")   # {"share":, "trigger_units":, "cite":} from the town's verified code, where it mandates units
    out, md = [], [f"# {R['name']}: offer stage (HELD)", "", "Doctrine: Nikko, Dec 14, 2026. A verdict rests only on a live ask or a broker-confirmed figure; off-market briefs print a ceiling price and a great-deal price; a recorded sale is a dated reference line only. Outside NYC: market rents, full taxes, no stacked case.", ""]
    stats = defaultdict(int)
    for x in rows:
        units, bsf = int(float(x["units"])), float(x["bsf"])
        opens = []
        z = zips.get(x["printkey"], "")
        sched = rents.get(R["town"].lower()) or (rents.get(z) if z else None)
        if not sched: opens.append(f"market rents: no sourced market-rent rows for {R['town']}" + (f" or ZIP {z}" if z else " (no ZIP on the parcel record)") + " in the platform's market-rents file")
        else:
            miss = [b for b in beds if b not in sched]
            if miss: opens.append(f"market rents: sourced rows lack {', '.join(miss)}")
        tx = tax.get(slug)
        if not tx: opens.append("property tax: no sourced full-value (equalized / effective) tax rate for this municipality")
        aff, share = None, 0.0
        if mand and units >= mand.get("trigger_units", 0) and (not mand.get("districts") or x["district"] in mand["districts"]):
            if not inc.get(slug): opens.append(f"inclusionary mandate ({mand['cite']}): the mandated units' verified rent terms are not sourced")
            elif mand.get("share") is None: opens.append(f"inclusionary mandate ({mand['cite']}): the set-aside share is not a single verified figure")
            else: aff, share = {b: v[0] for b, v in inc[slug].items()}, float(mand.get("district_shares", {}).get(x["district"], mand["share"]))
        ab = (x.get("acq_basis") or "").lower()
        ask = float(x["acq"]) if x.get("acq") and (ab.startswith("ask") or "listing" in ab) else None
        broker = float(x["acq"]) if x.get("acq") and "broker" in (x.get("acq_basis") or "").lower() else None
        recorded = (float(x["acq"]), (x.get("acq_basis") or "").replace("recorded sale ", "")) if x.get("acq") and "recorded sale" in (x.get("acq_basis") or "") else None
        base = {"town": slug, "printkey": x["printkey"], "address": x["address"], "district": x["district"], "units": units, "bsf": int(bsf)}
        if opens:
            stats["OPEN"] += 1
            out.append({**base, "stage": "OPEN ITEMS", "open_items": " | ".join(opens), "verdict": "", "ceiling": "", "ceiling_binds": "", "great": "", "great_psf": "", "great_per_unit": "",
                        "ceiling_psf": "", "ceiling_per_unit": "", "recorded_line": (f"Recorded sale {recorded[1]}: ${recorded[0]:,.0f} (reference only)" if recorded else ""), "price_basis": ""})
            continue
        o = offer(bsf, units, {b: v[0] for b, v in sched.items()}, float(tx["full_value_rate"]), aff=aff, aff_share=share, ask=ask, broker=broker, recorded=recorded)
        stats[o["verdict"].split(":")[0].split(" at ")[0]] += 1
        f = lambda v: "" if v is None else round(v)
        out.append({**base, "stage": "PRICED", "open_items": "", "verdict": o["verdict"], "ceiling": f(o["ceiling"]), "ceiling_binds": o["ceiling_binds"],
                    "ceiling_psf": "" if o["ceiling_psf"] is None else round(o["ceiling_psf"], 2), "ceiling_per_unit": f(o["ceiling_per_unit"]),
                    "great": f(o["great"]), "great_psf": "" if o["great_psf"] is None else round(o["great_psf"], 2), "great_per_unit": f(o["great_per_unit"]),
                    "recorded_line": o.get("recorded_line", ""), "price_basis": o["basis"]})
    if out:
        with open(os.path.join(ROOT, "data", f"town_offer_{slug}.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    md.append(f"Briefs: {len(rows)}; " + "; ".join(f"{k}: {v}" for k, v in sorted(stats.items())))
    open(os.path.join(ROOT, "data", f"town_offer_{slug}.md"), "w").write("\n".join(md) + "\n")
    return dict(stats), len(rows)

if __name__ == "__main__":
    LD = load()
    import glob
    slugs = sys.argv[1:]
    if slugs == ["all"]: slugs = sorted(os.path.basename(p)[11:-5] for p in glob.glob(os.path.join(ROOT, "data", "town_build_*.json")))
    for s in slugs: print(s, *run(s, LD))
