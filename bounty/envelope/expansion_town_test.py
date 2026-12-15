"""XT1-XT8 per town: acceptance for every town built by engine/expansion_town.py (Dec 14 all-towns build).
Recomputes each brief from the verified rules and the parcel snapshot; substance tests, not structure tests."""
import csv, glob, json, math, os, re, sys
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R0, "engine")); sys.path.insert(0, os.path.join(R0, "ui"))
from expansion_town import envelope, lot_of
REL = json.load(open(os.path.join(R0, "rules", "expansion", "towns", "town_release.json")))
def dist_of0(R, p):
    if p.get("printkey") in R.get("parcel_districts", {}): return R["parcel_districts"][p["printkey"]]
    d = R.get("district_constant") or (p.get(R["district_field"]) or "").strip()
    if R.get("district_split") and d: d = d.split(R["district_split"])[0].strip()   # layers whose code field joins code and name ("R-1 / Neighborhood Housing")
    d = R.get("district_alias", {}).get(d, d)   # assessor spellings mapped to the code's district names (RMF -> R-MF), each alias listed in the rules file
    return f"{(p.get(R['district_prefix_field']) or '').strip()}:{d}" if d and R.get("district_prefix_field") else d
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
towns = sorted(os.path.basename(p)[:-11] for p in glob.glob(os.path.join(R0, "rules", "expansion", "towns", "*_rules.json")))
for t in towns:
    R = json.load(open(os.path.join(R0, "rules", "expansion", "towns", f"{t}_rules.json")))
    fp = os.path.join(R0, "data", f"town_finder_{t}.csv")
    if not os.path.exists(fp): print(f"NOT YET  XT0 {t}: rules on file, build waiting on its parcel snapshot (bounty/snapshot/{t}/parcels.csv)"); continue
    fin = list(csv.DictReader(open(fp)))
    plist = list(csv.DictReader(open(os.path.join(R0, "snapshot", t, "parcels.csv"))))
    snap = {}
    for p in sorted(plist, key=lambda p: (dist_of0(R, p) in R["districts"], lot_of(p, R["backbone"]))): snap[p["printkey"]] = p     # as in the build: the largest polygon in a 6+ district per key
    bdir = os.path.join(R0, "data", "town_briefs", t)
    def dist_of(p): return dist_of0(R, p)
    bad1 = [x["printkey"] for x in fin if x["district"] not in R["districts"] or x["district"] in R.get("excluded", {})]
    ok(not bad1 and all(dist_of(snap[x["printkey"]]) == x["district"] for x in fin),
       f"XT1 {t}: every brief sits in a verified 6+ district of the town's own code and matches the parcel's district on the snapshot ({len(fin)} briefs; districts {sorted({x['district'] for x in fin})})")
    ENV = {}
    for r in csv.DictReader(open(os.path.join(R0, "data", f"{t}_envelope.csv"))):
        if r["printkey"] not in ENV or float(r["lot_sf"] or 0) > float(ENV[r["printkey"]]["lot_sf"] or 0): ENV[r["printkey"]] = r
    bad2 = []
    for x in fin:
        lot = lot_of(snap[x["printkey"]], R["backbone"])
        u, bsf, _ = envelope(dict(R["districts"][x["district"]], unit_divisor_override=R.get("unit_divisor")), lot)
        if R.get("abutting_cap") and ENV.get(x["printkey"], {}).get("abutting_cap"):
            cap = float(ENV[x["printkey"]]["abutting_cap"]); u2 = math.floor(lot / cap)
            if u is not None and u2 < u: u, bsf = u2, u2 * (R.get("unit_divisor") or 795)
        if u != int(x["units"]) or int(bsf) != int(x["bsf"]) or int(x["units"]) < 6: bad2.append(x["printkey"])
    ok(not bad2, f"XT2 {t}: units and BSF recompute from the verified figures and the parcel's lot area, every brief at 6+ units, unit ceilings applied ({len(fin) - len(bad2)}/{len(fin)})")
    B = R["backbone"]
    def dw(pk):
        try: return int(float(snap[pk].get(B["dwellings_field"]) or 0)) if B.get("dwellings_field") else 0
        except ValueError: return 0
    bad3 = [x["printkey"] for x in fin if re.search(B["existing_apartments"], x["class"] or "") or re.search(B["condo"], x["class"] or "") or re.search(B["public"], x["class"] or "")
            or (B.get("dwellings_field") and dw(x["printkey"]) >= B.get("dwellings_min", 4))
            or (B.get("condo_field") and re.search(B["condo_field_re"], str(snap[x["printkey"]].get(B["condo_field"]) or "")))]
    ok(not bad3, f"XT3 {t}: no existing apartment building (class-411 equivalent), condominium or public / institutional parcel is briefed")
    bad4 = []
    for x in fin:
        rate = 125 if "approvals in hand:" in x["ceiling_rate"] else 120
        if abs(int(x["ceiling"]) - int(x["bsf"]) * rate) > 1: bad4.append(x["printkey"]); continue
        if x["acq"]:
            psf = float(x["acq"]) / float(x["bsf"])
            pos = "at the ceiling" if abs(psf - rate) < 0.5 else "under the ceiling" if psf < rate else "over the ceiling"
            live = x["price_kind"] == "live"
            exp = f"LIVE PRICE {pos}" if live else f"CEILING-ONLY (recorded sale {pos}; reference only)"
            if abs(psf - float(x["acq_per_bsf"])) > 0.01 or x["screen"] != exp or x["position"] != pos or not re.match(r"(ask|recorded sale|broker) \d{4}-\d{2}-\d{2}$", x["acq_basis"]): bad4.append(x["printkey"])
        elif x["screen"] != "CEILING-ONLY" or x["position"] or x["price_kind"] != "off-market": bad4.append(x["printkey"])
    ok(not bad4, f"XT4 {t}: ceiling = BSF x $120 (x $125 only with approvals in hand) on every brief; a live price prints its $/BSF position beside the ceiling; a recorded sale is a reference line, never a verdict; off-market carries no price ({sum(1 for x in fin if x['price_kind'] == 'live')} live, {sum(1 for x in fin if x['price_kind'] == 'recorded sale reference')} recorded reference, {sum(1 for x in fin if x['price_kind'] == 'off-market')} off-market)")
    files = {os.path.basename(f)[:-3] for f in glob.glob(os.path.join(bdir, "*.md"))}
    want = {re.sub(r"[^A-Za-z0-9._-]+", "_", x["printkey"]) for x in fin}
    ok(files == want, f"XT5 {t}: one brief file per finder row and no orphan briefs ({len(files)} files, {len(want)} rows)")
    blanks = []
    for f in glob.glob(os.path.join(bdir, "*.md")):
        s = open(f).read()
        if re.search(r"owner of record ,|district ;|\bNone\b|\bnan\b|: \n|\(\)\s*,", s) or "Hard cost: $" not in s or "- Ceiling: " not in s or re.search(r"\bTDC\b|\brent\b|\bNOI\b|tax rate", s): blanks.append(os.path.basename(f))
    ok(not blanks, f"XT6 {t}: no blank, None or placeholder field in any brief; every brief carries the ceiling and the hard-cost band and no rent, tax or NOI input ({len(blanks)} defective)")
    rel = REL.get(t, {})
    held = all(("HELD" in x["status"]) != bool(rel.get("released")) for x in fin)
    ok(held, f"XT7 {t}: release state matches town_release.json ({'released' if rel.get('released') else 'HELD: not live until Muse verifies and Nikko releases'})")
    dkeys = {p["printkey"] for p in plist if dist_of0(R, p) in R['districts'] and (p["printkey"] or "").strip()}
    pk_par = len(dkeys)
    summ = json.load(open(os.path.join(R0, "data", f"town_build_{t}.json")))
    accounted = summ["briefs"] + sum(v for k, v in summ["set_aside"].items() if k != "no parcel key on the parcel layer")
    ok(accounted == pk_par,
       f"XT8 {t}: every parcel in a 6+ district is accounted for: {summ['briefs']} briefs + named set-asides {summ['set_aside']} = {accounted} of {pk_par} district parcels; {summ['parcels_without_district']} parcels without a district on the layer named")
    un = summ.get("unledgered_district_codes", {})
    ok(not un, f"XT9 {t}: every district code on the parcel join is ledgered (firm, excluded or held with a reason){'' if not un else ': unledgered ' + str(un)}; held: " + (", ".join(f"{d} {v['parcels']}" for d, v in summ.get('held_district_parcels', {}).items()) or "none"))
