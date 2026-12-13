"""BOUNTY Finder v1 (usability build, spec bounty/docs/usability_spec.md; decisions Dec 13: hosted private page, plain search + fixed
question patterns, audience Nikko and Muse only). Reads only the platform's own outputs and writes bounty/ui/out/data.json for the page.
No new data paths: every figure comes from a finder file, a brief index, the release record, the YIMBY leads or the acceptance file."""
import csv, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
GH = "https://github.com/Protrader1988/signal/blob/main/bounty/"
TOWNS = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "yonkers": "Yonkers", "peekskill": "Peekskill", "port-chester": "Port Chester"}
ENV = {"white-plains": "wp_envelope.csv", "mount-vernon": "mv_envelope.csv"}
def rd(p): return list(csv.DictReader(open(os.path.join(R, p))))
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
lots = []
for t, name in TOWNS.items():
    env = {e["printkey"]: e for e in rd("data/" + ENV.get(t, f"{t}_envelope.csv"))}
    for r in rd(f"data/town_finder_{t}.csv"):
        e = env.get(r["printkey"], {})
        lots.append({"id": f"{t}:{r['printkey']}", "town": name, "tk": t, "key": r["printkey"], "addr": r["address"].strip(), "dist": r["district"], "basis": e.get("district_basis", ""),
                     "units": int(r["units"]), "bsf": int(r["bsf"]), "lot": int(float(r["lot_sf"] or 0)), "acq": num(r["acq"]), "acqb": r.get("acq_basis", ""), "psf": num(r["acq_per_bsf"]),
                     "ceil": num(r.get("max_land_125")), "screen": r["screen"], "status": r["status"], "owner": r["owner"], "cls": r["class"],
                     "env": e.get("envelope_basis", ""), "flags": e.get("flags", ""), "brief": GH + f"data/town_briefs/{t}/{r['printkey'].replace('/', '_')}.md"})
idx = json.load(open(os.path.join(R, "data/briefs/index.json")))
for b in idx.values():
    if not b.get("recommendation"): continue
    lots.append({"id": f"bronx:{b['key']}", "town": "Bronx", "tk": "bronx", "key": b["key"], "addr": (b.get("address") or "").strip(), "dist": b.get("tier_basis", ""), "basis": b.get("snapshot", ""),
                 "units": int(num(b.get("units_795")) or 0), "bsf": int(num(b.get("bsf_std")) or 0), "lot": None, "acq": num(b.get("price")), "acqb": b.get("price_basis", ""), "psf": num(b.get("price_per_bsf")),
                 "ceil": num(b.get("ceiling_120")), "screen": b.get("screen", ""), "status": b.get("state") or "candidate", "owner": b.get("deed_owner", ""), "cls": "",
                 "rec": b["recommendation"], "gate": b.get("live_map_read", ""), "env": b.get("fit_verdict", ""), "flags": b.get("status_provenance", ""),
                 "brief": GH + f"data/briefs/{b['key'].replace('+', '_')}.md"})
leads = rd("snapshot/yimby_leads.csv") if os.path.exists(os.path.join(R, "snapshot/yimby_leads.csv")) else []
devs = {}
for l in leads:
    for role, k in (("developer", "developer_reported"), ("architect", "architect_reported")):
        n = (l.get(k) or "").strip()
        if n: devs.setdefault(n, []).append({"role": role, "date": l["date"], "addr": l["address"] or l["title"][:70], "boro": l["borough"], "units": l["units_reported"] or l["units_dob"],
                                             "state": l["verification"], "link": l["link"]})
rel = json.load(open(os.path.join(R, "rules/expansion/towns/town_release.json")))
held = [x for x in lots if x["status"].startswith("HELD")]
gate = [x for x in lots if x["tk"] == "bronx" and x.get("rec") in ("PURSUE", "HOLD") and x.get("gate") == "NOT READ"]
scope = json.load(open(os.path.join(R, "rules/expansion/town_scope_draft.json")))
layerless = [t["town"] for g in scope["sequence"] for t in g["towns"] if "VERIFIED by Muse against own live code" in str(t.get("zoning")) and not t.get("pack")]
acc = open(os.path.join(R, "data/acceptance_run.md")).read().strip().splitlines()[-1]
waiting = [{"what": f"{len(held)} briefs HELD for Muse's verification", "n": len(held)},
           {"what": f"{len(gate)} Bronx decision-stage lots await a live map read", "n": len(gate)},
           {"what": "Towns with verified code but no parcel-district layer: " + ", ".join(layerless), "n": len(layerless)},
           {"what": "Massing conventions for form-based districts (Port Chester CD, Yonkers D-MX / UR-HD / L-MX / SB)", "n": 1},
           {"what": "Fetch items: New Rochelle DOZ remainder (481), Peekskill remainder (84), New Rochelle remainder (42), 10 assessments, New Rochelle parking schedule, Port Chester roll keys, final K/L/M OS and HDC construction rate", "n": 1}]
data = {"built": acc, "release": rel.get("_note", ""), "lots": lots, "devs": devs, "leads": leads[:400], "waiting": waiting,
        "towns": {name: {"n": sum(1 for x in lots if x["town"] == name)} for name in list(TOWNS.values()) + ["Bronx"]}}
os.makedirs(OUT, exist_ok=True)
json.dump(data, open(os.path.join(OUT, "data.json"), "w"), separators=(",", ":"))
print(f"data.json: {len(lots)} lots, {len(devs)} developers/architects, {len(leads)} leads; {os.path.getsize(os.path.join(OUT, 'data.json')) / 1e6:.1f} MB; {acc[:60]}")
