"""BOUNTY Finder v1 (usability build, spec bounty/docs/usability_spec.md; decisions Dec 13: hosted private page, plain search + fixed
question patterns, audience Nikko and Muse only). Reads only the platform's own outputs and writes bounty/ui/out/data.json for the page.
No new data paths: every figure comes from a finder file, a brief index, the release record, the YIMBY leads or the acceptance file."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from names_addr import norm_addr, norm_name
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FINAL_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
import guard as _guard, shutil as _sh   # Dec 15: the Finder folder is rebuilt in out.staging (seeded with the live files) and swapped in at the end;
OUT = _guard.stage_dir(FINAL_OUT)          # stale shards are pruned inside the staging copy, never in the live folder
if os.path.isdir(FINAL_OUT): _sh.copytree(FINAL_OUT, OUT, dirs_exist_ok=True)
GH = "https://github.com/Protrader1988/signal/blob/main/bounty/"
TOWNS = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "yonkers": "Yonkers", "peekskill": "Peekskill", "port-chester": "Port Chester"}
import glob as _g
for _p in sorted(_g.glob(os.path.join(R, "data", "town_build_*.json"))):   # Dec 14 expansion towns built by engine/expansion_town.py
    _s = os.path.basename(_p)[11:-5]
    TOWNS[_s] = json.load(open(os.path.join(R, "rules", "expansion", "towns", f"{_s}_rules.json")))["town"]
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
        basis = e.get("district_basis") or ("City zoning layer ZoningWPcurrent joined to Westchester County parcels (Layer 465); Muse-verified pack, bf097f0" if t == "white-plains" else "")
        addr, owner = r["address"].strip(), r["owner"].strip()
        lots.append({"id": f"{t}:{r['printkey']}", "town": name, "tk": t, "key": r["printkey"], "addr": addr or f"Print key {r['printkey']} (no street address on record)", "dist": r["district"], "basis": basis,
                     "nosearch": "" if (addr and owner) else "Searchable by print key only: " + ("no street address" if not addr else "") + (" and " if not addr and not owner else "") + ("no owner" if not owner else "") + " on the county parcel layer or the NYS 2025 roll for this print key",
                     "units": int(r["units"]), "bsf": int(r["bsf"]), "lot": int(float(r["lot_sf"] or 0)), "acq": num(r["ask"]), "acqb": r.get("ask_basis", ""), "psf": num(r["ask_per_bsf"]),
                     "c125": num(r["ceiling_125"]), "c120": num(r["ceiling_120"]), "olo": num(r["opening_low"]), "ohi": num(r["opening_high"]), "r110": num(r.get("rung_110")), "r90": num(r.get("rung_90")), "band": r["ask_band"], "mkt": r["market"], "pkind": "live" if r["ask"] else "off-market", "rctx": r["recorded_sale_context"], "pref": "", "screen": r["screen"], "status": r["status"], "owner": r["owner"], "cls": r["class"],
                     "env": e.get("envelope_basis") or e.get("basis") or "", "flags": e.get("flags", ""), "brief": GH + f"data/town_briefs/{t}/{r['printkey'].replace('/', '_')}.md",
                     "ub": "lawful" if "; LAWFUL COUNT: " in (e.get("envelope_basis") or e.get("basis") or "") else "design"})   # Dec 18: a count no town rule sets shows as a design scenario @795, never as the count
for t, name in TOWNS.items():   # Dec 27 (D-21 answer): yield-only lots (a unit count, no floor-area envelope) are on the platform with their lawful count and no price math
    if not os.path.exists(os.path.join(R, f"data/town_yield_{t}.csv")): continue
    env = {e["printkey"]: e for e in rd("data/" + ENV.get(t, f"{t}_envelope.csv"))}
    for r in rd(f"data/town_yield_{t}.csv"):
        e = env.get(r["printkey"], {}); addr = r["address"].strip()
        lots.append({"id": f"{t}:{r['printkey']}", "town": name, "tk": t, "key": r["printkey"], "addr": addr or f"Print key {r['printkey']} (no street address on record)", "dist": r["district"], "basis": e.get("district_basis", ""),
                     "nosearch": "", "units": int(r["lawful_units"]), "bsf": 0, "lot": int(float(r["lot_sf"] or 0)), "acq": num(r["ask"]), "acqb": r.get("ask_basis", ""), "psf": None,
                     "c125": None, "c120": None, "olo": None, "ohi": None, "r110": None, "r90": None, "band": "", "mkt": "", "pkind": "", "rctx": "", "pref": "", "screen": r["price_form"], "status": r["status"], "owner": r["owner"], "cls": r["class"],
                     "env": e.get("envelope_basis", ""), "flags": e.get("flags", ""), "brief": GH + f"data/town_yield_briefs/{t}/{r['printkey'].replace('/', '_')}.md", "ub": "lawful",
                     "yo": 1, "dfa": int(r["design_floor_area"]), "route": r["route"], "pform": r["price_form"]})
idx = json.load(open(os.path.join(R, "data/briefs/index.json")))
LOTFIX = {str(c["lot"]["bbl"]): float(c["lot"]["lot_sf"]) for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rules", "standing_corrections.json"))).get("corrections", []) if c.get("lot")}
PL = {str(x["BBL"]).split(".")[0]: x for x in csv.DictReader(gzip.open(os.path.join(R, "snapshot", "bx", "pluto.csv.gz"), "rt"))}
LIVE_READS = json.load(open(os.path.join(R, "rules", "live_map_reads.json")))["reads"]
def GATE_NA(b):
    keys = b["key"].split("+")
    if all(k in LIVE_READS for k in keys): return "READ (logged session; not decision-stage)"
    return f"NOT REQUIRED YET: {b['recommendation']} is not a decision-stage verdict (the gate applies to PURSUE, IN-SCREEN, OVER-SCREEN, PASS and UNVERIFIABLE); not read"
for b in idx.values():
    if not b.get("recommendation"): continue
    pl = [PL.get(x) for x in b["key"].split("+")]
    dist = "; ".join(sorted({"/".join(z for z in (x.get("ZoneDist1"), x.get("ZoneDist2")) if z) for x in pl if x})) or "MISSING (BBL not in MapPLUTO)"
    # Dec 18 two lines: "c125" the ceiling (max) at $125/BSF, "c120" the standard ceiling at $120 (most payable, not offers); "olo"/"ohi" the $80-$100 opening offer; "band" the ask's band;
    # a lot with a verified area in standing_corrections.json shows that area, not MapPLUTO's
    lot = sum(int(LOTFIX.get(k, float(x.get("LotArea") or 0))) for k, x in zip(b["key"].split("+"), pl) if x) or None
    cls = "; ".join(sorted({x.get("BldgClass") for x in pl if x and x.get("BldgClass")}))
    lots.append({"id": f"bronx:{b['key']}", "town": "Bronx", "tk": "bronx", "key": b["key"], "addr": (b.get("address") or "").strip(), "dist": dist, "basis": f"MapPLUTO ({b.get('snapshot', '')}); envelope tier {b.get('tier_basis', '')}",
                 "units": int(num(b.get("units_lawful")) or 0), "ub": "lawful", "bsf": int(num(b.get("bsf_std")) or 0), "lot": lot, "acq": num(b.get("price")), "acqb": b.get("price_basis", ""), "psf": num(b.get("price_per_bsf")),
                 "c125": num(b.get("ceiling_125")) or 0, "c120": num(b.get("ceiling_120")) or 0, "olo": num(b.get("opening_low")) or 0, "ohi": num(b.get("opening_high")) or 0, "r110": num(b.get("rung_110")) or 0, "r90": num(b.get("rung_90")) or 0, "band": b.get("screen", "") if b.get("screen", "") in ("OFFERABLE", "IN-SCREEN", "OVER-SCREEN") else "", "mkt": b.get("market", ""), "screen": b.get("screen", ""), "status": b.get("state") or "candidate", "owner": b.get("deed_owner", ""), "cls": cls or "MISSING: no building class in MapPLUTO for this BBL (route: DOF property record)", "offer": b.get("offer_reference", ""),
                 "rec": b["recommendation"], "gate": b.get("live_map_read") or GATE_NA(b), "env": b.get("fit_verdict", ""), "flags": b.get("status_provenance", ""),
                 "brief": GH + f"data/briefs/{b['key'].replace('+', '_')}.md"})
for l in lots:
    l["na"] = norm_addr(l["addr"])
    # no blanks (Nikko's standard, Dec 13): every field is from its source or a named open item with its route
    if not l["flags"]: l["flags"] = "No flags: no bonus, overlay, footnote or special condition applies under the cited rule"
    if not l["owner"] and l["tk"] == "bronx":
        l["owner"] = "; ".join(sorted({x.get("OwnerName") for x in (PL.get(k) for k in l["key"].split("+")) if x and x.get("OwnerName")})) or "MISSING: no owner in MapPLUTO for this BBL (route: ACRIS deed search by BBL)"
    if not l["owner"]: l["owner"] = f"MISSING: print key {l['key']} is not on the NYS 2025 roll (route: {l['town']} assessor's roll by print key)"
    if not l.get("cls"): l["cls"] = f"MISSING: no roll record for print key {l['key']} (route: {l['town']} assessor's roll by print key)"
leads = rd("snapshot/yimby_leads.csv") if os.path.exists(os.path.join(R, "snapshot/yimby_leads.csv")) else []
devs = {}
for l in leads:
    for role, k in (("developer", "developer_reported"), ("architect", "architect_reported")):
        n = (l.get(k) or "").strip()
        if n: devs.setdefault(n, []).append({"role": role, "date": l["date"], "addr": l["address"] or l["title"][:70], "boro": l["borough"], "units": l["units_reported"] or l["units_dob"],
                                             "state": l["verification"], "link": l["link"]})
rel = json.load(open(os.path.join(R, "rules/expansion/towns/town_release.json")))
held = [x for x in lots if x["status"].startswith("HELD")]
gate = [x for x in lots if x["tk"] == "bronx" and x.get("rec") in ("PURSUE", "IN-SCREEN", "OVER-SCREEN", "PASS", "UNVERIFIABLE") and x.get("gate") == "NOT READ"]
scope = json.load(open(os.path.join(R, "rules/expansion/town_scope_draft.json")))
layerless = [t["town"] for g in scope["sequence"] for t in g["towns"] if "VERIFIED by Muse against own live code" in str(t.get("zoning")) and not t.get("pack")]
# build stamp: the aggregate line of the last COMMITTED acceptance run (the working file may be mid-run)
import subprocess, sys
_txt = subprocess.run(["git", "-C", os.path.join(R, ".."), "show", "HEAD:bounty/data/acceptance_run.md"], capture_output=True, text=True).stdout or open(os.path.join(R, "data/acceptance_run.md")).read()
_m = re.findall(r"^TOTAL: .*$", _txt, re.M)
acc = _m[-1] if _m else "acceptance aggregate not found in the committed acceptance_run.md"
waiting = [{"what": f"{len(held)} briefs HELD for Muse's verification", "n": len(held)},
           {"what": f"{len(gate)} Bronx decision-stage lots await a live map read", "n": len(gate)},
           {"what": "Towns with verified code but no parcel-district layer: " + ", ".join(layerless), "n": len(layerless)},
           {"what": "Massing conventions for form-based districts (Port Chester CD, Yonkers D-MX / UR-HD / L-MX / SB)", "n": 1},
           {"what": "Fetch items: New Rochelle DOZ remainder (481), Peekskill remainder (84), New Rochelle remainder (42), 10 assessments, New Rochelle parking schedule, Port Chester roll keys, final K/L/M OS and HDC construction rate", "n": 1}]
bx_pursue = [x for x in lots if x["tk"] == "bronx" and x.get("rec") == "PURSUE"]
bx_dec = [x for x in bx_pursue if (x.get("gate") or "").startswith("READ")]
read = [x for x in lots if x["tk"] == "bronx" and (x.get("gate") or "").startswith("READ")]
decide_note = (f"Bronx: {len(bx_dec)} of {len(bx_pursue)} PURSUE lots can be decided today. " + ("All of them still need a live map read. " if not bx_dec else "") +
               (f"The only lot read live so far ({', '.join(x['addr'] for x in read)}) is {', '.join(x.get('rec', '') for x in read)}." if read else "No lot has been read live yet."))
data = {"built": acc, "decide_note": decide_note, "release": rel.get("_note", ""), "lots": lots, "devs": devs, "leads": leads[:400], "waiting": waiting,
        "towns": {name: {"n": sum(1 for x in lots if x["town"] == name), "priced": sum(1 for x in lots if x["town"] == name and x.get("psf") is not None)} for name in list(TOWNS.values()) + ["Bronx"]}}
# ---- developer / owner index (rebuilt Dec 13): every name with its real records, from the platform's own source snapshots ----
NAMES, RECS, NIX, SRC, SIX, SEEN = [], [], {}, [], {}, set()
def add(name, src, key, addr, date, detail, link=""):
    nn = norm_name(name)
    if len(nn) < 3: return
    if nn not in NIX: NIX[nn] = len(NAMES); NAMES.append(name.strip())
    if src not in SIX: SIX[src] = len(SRC); SRC.append(src)
    sig = (NIX[nn], SIX[src], key, detail[:60])
    if sig in SEEN: return            # one record per name, source, parcel and filing (DOB repeats a job once per document)
    SEEN.add(sig); RECS.append([NIX[nn], SIX[src], key, addr, date, detail, link])
BX = os.path.join(R, "snapshot", "bx")
lotix = {(l["tk"], l["key"]): i for i, l in enumerate(lots)}
DEVJOB = re.compile(r"^(NB|DM|A1|New Building|Full Demolition|ALT-CO)", re.I)
for r in csv.DictReader(gzip.open(os.path.join(BX, "dob_filings.csv.gz"), "rt")):
    if not DEVJOB.match(r.get("job_type") or ""): continue
    job = r.get("job__") or r.get("job_filing_number") or ""
    addr = f"{(r.get('house__') or r.get('house_no') or '').strip()} {(r.get('street_name') or '').strip()}".strip()
    date = (r.get("pre__filing_date") or r.get("filing_date") or r.get("latest_action_date") or "")[:10]
    det = f"DOB {r.get('system')} {r.get('job_type')} job {job} · {r.get('job_status_descrp') or r.get('filing_status') or ''} · units {r.get('proposed_dwelling_units') or 'n/a'}"
    bbl = (r.get("bbl") or "").split(".")[0]
    for nm in sorted({(r.get("owner_s_business_name") or "").strip(), f"{(r.get('owner_s_first_name') or '').strip()} {(r.get('owner_s_last_name') or '').strip()}".strip()}):
        if nm: add(nm, "DOB filing (Bronx)", bbl, addr, date, det, f"#lot-{lotix[('bronx', bbl)]}" if ("bronx", bbl) in lotix else "")
mast = {m["document_id"]: m for m in csv.DictReader(gzip.open(os.path.join(BX, "acris_master.csv.gz"), "rt"))}
legal = {}
for l in csv.DictReader(gzip.open(os.path.join(BX, "acris_legals.csv.gz"), "rt")): legal.setdefault(l["document_id"], l)
for p in csv.DictReader(gzip.open(os.path.join(BX, "acris_parties.csv.gz"), "rt")):
    m = mast.get(p["document_id"]); lg = legal.get(p["document_id"], {})
    if not m: continue
    bbl = lg.get("bbl") or ""
    add(p["name"], "ACRIS recording (Bronx)", bbl, f"{lg.get('street_number', '')} {lg.get('street_name', '')}".strip(), (m.get("document_date") or "")[:10],
        f"{m.get('doc_type')} {('$' + format(int(float(m['document_amt'])), ',')) if (m.get('document_amt') or '').replace('.', '').isdigit() and float(m['document_amt']) > 0 else ''} · {'party 1 (grantor / mortgagor)' if p['party_type'] == '1' else 'party 2 (grantee / mortgagee)' if p['party_type'] == '2' else 'party ' + p['party_type']} · doc {p['document_id']}")
for r in csv.DictReader(gzip.open(os.path.join(BX, "pluto.csv.gz"), "rt")):
    if r.get("OwnerName"):
        b = str(r.get("BBL", "")).split(".")[0]
        add(r["OwnerName"], "Owner of record (MapPLUTO, Bronx)", b, r.get("Address", ""), "", f"{r.get('BldgClass')} · lot {r.get('LotArea')} SF · zoning {r.get('ZoneDist1')}", f"#lot-{lotix[('bronx', b)]}" if ("bronx", b) in lotix else "")
for t, name in TOWNS.items():
    rp = os.path.join(R, "snapshot", t, "roll.csv.gz")
    if not os.path.exists(rp): continue
    for r in csv.DictReader(gzip.open(rp, "rt")):
        ow = f"{(r.get('primary_owner_first_name') or '').strip()} {(r.get('primary_owner_last_name') or '').strip()}".strip()
        if not ow: continue
        k = r["print_key_code"].strip(); addr = f"{(r.get('parcel_address_number') or '').strip()} {(r.get('parcel_address_street') or '').strip()} {(r.get('parcel_address_suff') or '').strip()}".strip()
        add(ow, f"Owner of record (NYS {r.get('roll_year')} roll, {name})", k, addr, "", f"class {r.get('property_class')} {r.get('property_class_description') or ''}".strip(), f"#lot-{lotix[(t, k)]}" if (t, k) in lotix else "")
EXT = os.path.join(R, "inbox", "sub-extraction-2026-12-12")
PLACEHOLDER = {"", "N/A", "NA", "NOT APPLICABLE", "PR", "NONE"}   # DOB placeholder owner values (extraction README, method 3): not names
if os.path.isdir(EXT):
    for r in csv.DictReader(open(os.path.join(EXT, "projects.csv"))):
        if (r.get("owner_entity") or "").strip().upper() not in PLACEHOLDER:
            add(r["owner_entity"], "Sub / team extraction (Muse, DOB records, Dec 12): owner / developer", r.get("job_number", ""), r.get("address", ""), "",
                f"job {r.get('job_number')} · {r.get('job_status_if_known') or 'status n/a'} · units {r.get('units_if_known') or 'n/a'} · {r.get('tag') or ''}".strip(" ·"))
    for r in csv.DictReader(open(os.path.join(EXT, "team.csv"))):
        nm = (r.get("firm_or_person_name") or "").strip()
        if nm and nm.upper() not in PLACEHOLDER:
            add(nm, f"Sub / team extraction (Muse, DOB records, Dec 12): {r.get('role')}", r.get("job_number", ""), r.get("address", ""), "",
                f"{r.get('role')} on job {r.get('job_number')}" + (f" · license {r.get('license_type')} {r.get('license_number')}" if r.get("license_number") else "") + (f" · filed cost ${float(r['estimated_job_cost']):,.0f}" if (r.get("estimated_job_cost") or "").replace(".", "").isdigit() else "") + f" · {r.get('source_dataset')}")
W2 = os.path.join(R, "data", "sub_extraction_wave2")   # second wave (Dec 18): legacy Permit Issuance for BIS-era jobs, RROKU trade footprint
if os.path.isdir(W2):
    for r in csv.DictReader(open(os.path.join(W2, "permit_issuance_team.csv"))):
        det = (f"permittee on BIS job {r['job_number']} · permit {r['permit_type']}{('/' + r['permit_subtype']) if r['permit_subtype'] else ''} work {r['work_type']}"
               + (f" · license {r['license_type']} {r['license_number']}" if r["license_number"] else "") + (f" · phone {r['phone_as_recorded']} (as recorded)" if r["phone_as_recorded"] else "")
               + f" · issued {r['issuance_date']}" + (f" · {r['first_pass_tag']}" if r["first_pass_tag"] else ""))
        for nm in {r["permittee"], r["permittee_business"]}:
            if nm.strip() and nm.strip().upper() not in PLACEHOLDER: add(nm, "Sub / team extraction wave 2 (DOB Permit Issuance ipu4-2q9a, Dec 18): permittee", r["job_number"], r["address"], r["issuance_date"], det)
    for r in csv.DictReader(open(os.path.join(W2, "rroku_trade_footprint.csv"))):
        det = (f"{r['permittee_business'] or r['permittee']} ({r['permittee']}) permittee on job {r['job_number']}, {r['borough']} · work {r['work_type']}"
               + (f" · license {r['license_type']} {r['license_number']}" if r["license_number"] else "") + (f" · filed cost ${float(r['estimated_job_cost']):,.0f}" if (r["estimated_job_cost"] or "").replace('.', '', 1).isdigit() else "")
               + f" · owner as recorded: {r['owner_as_recorded'] or 'blank'} · {'own project' if r['owner_carries_rroku'] == 'Y' else 'works for another owner'}")
        for nm in {r["permittee"], r["permittee_business"]}:
            if nm.strip(): add(nm, f"RROKU trade footprint (wave 2, {r['source_dataset']})", r["job_number"], r["address"], r["issued_date"], det)
        if r["owner_carries_rroku"] == "N" and r["owner_as_recorded"].strip() and r["owner_as_recorded"].strip().upper() not in PLACEHOLDER:
            add(r["owner_as_recorded"], f"RROKU trade footprint (wave 2, {r['source_dataset']}): owner who used Gjovan Rroku's firm", r["job_number"], r["address"], r["issued_date"], det)
for l in leads:
    for role, k in (("developer", "developer_reported"), ("architect", "architect_reported")):
        if (l.get(k) or "").strip(): add(l[k], f"New York YIMBY lead ({role}, as reported)", l.get("bbl") or "", l["address"] or l["title"][:70], l["date"], f"{l['verification']} · units {l['units_reported'] or l['units_dob'] or 'n/a'}", l["link"])
data["devsrc"] = "dev_names.json"
os.makedirs(OUT, exist_ok=True)
NSH = 48   # records sharded by name index, loaded on demand
for f in os.listdir(OUT):
    if f.startswith("dev"): os.remove(os.path.join(OUT, f))
atomic_write(os.path.join(OUT, "dev_names.json"), json.dumps({"names": NAMES, "src": SRC, "shards": NSH}, separators=(",", ":")))
sh = [[] for _ in range(NSH)]
for r in RECS: sh[r[0] % NSH].append(r)
for i, x in enumerate(sh): atomic_write(os.path.join(OUT, f"dev_r{i}.json"), json.dumps(x, separators=(",", ":")))
big = max(os.path.getsize(os.path.join(OUT, f"dev_r{i}.json")) for i in range(NSH))
print(f"developer index: {len(NAMES)} names, {len(RECS)} records; names file {os.path.getsize(os.path.join(OUT, 'dev_names.json')) / 1e6:.1f} MB; {NSH} record shards, largest {big / 1e6:.1f} MB")
# Tracked, not briefed: every Bronx finder row (finder_candidates.csv, finder_lowdensity.csv) without a brief becomes a searchable stub with its real fields.
from names_addr import norm_addr as _na
BRIEFED = {l["key"] for l in lots if l["tk"] == "bronx"}
TR = {}
for fn, kindf, uf in (("finder_candidates.csv", "kind", "units_lawful"), ("finder_lowdensity.csv", "kind", "units_std_lawful")):
    for r in csv.DictReader(open(os.path.join(R, "data", fn))):
        if any(b in BRIEFED for b in r["bbls"].split("+")): continue
        t = TR.get(r["bbls"])
        if t: t[8] += " + " + fn; continue
        ref = (f"DOF market value ${float(r['dof_value']):,.0f} (assessed, reference only, not a price basis)" if r.get("dof_value") else
               f"{r['price_basis']} ${float(r['price']):,.0f} (reference only, not a price basis)" if r.get("price") else "No price on the finder row")
        owner = r["owner"].strip() or "MISSING: no owner of record on MapPLUTO for this lot (route: ACRIS document search by BBL)"
        TR[r["bbls"]] = ["|".join(_na(a) for a in r["address"].split(" + ")), r["address"].strip(), r["bbls"], r["district"], int(float(r["lot_sf"])), int(float(r[uf])),
                         owner, f"{r[kindf]}; {r['shape']}".strip("; "), fn, ref, r["flags"].strip() or "No flags on the finder row"]
tracked = sorted(TR.values(), key=lambda x: x[2])
TAB = {i: [] for i in (3, 7, 8, 9, 10)}; TIX = {i: {} for i in TAB}
def _t(i, v):
    if v not in TIX[i]: TIX[i][v] = len(TAB[i]); TAB[i].append(v)
    return TIX[i][v]
rows = [[x[1], x[2], _t(3, x[3]), x[4], x[5], x[6], _t(7, x[7]), _t(8, x[8]), _t(9, x[9]), _t(10, x[10])] for x in tracked]
atomic_write(os.path.join(OUT, "tracked.json"), json.dumps({"cols": ["address", "bbls", "district#", "lot_sf", "units_lawful", "owner", "kind#", "file#", "price_ref#", "flags#"], "tables": {"district": TAB[3], "kind": TAB[7], "file": TAB[8], "price_ref": TAB[9], "flags": TAB[10]}, "rows": rows}, separators=(",", ":")))
data["tracked"] = {"n": len(tracked), "files": "finder_candidates.csv, finder_lowdensity.csv", "note": "Tracked, not briefed: the lot is on a Bronx finder file but has no brief, so it has no verdict and no market price. A brief prices it."}
print(f"tracked.json: {len(tracked)} Bronx finder rows without a brief, {os.path.getsize(os.path.join(OUT, 'tracked.json')) / 1e6:.1f} MB")
# Expansion towns (Dec 14 all-towns build) ship as one shard per town, loaded by the page on first need, in this fixed order
XT = [t for t in TOWNS if os.path.exists(os.path.join(R, "data", f"town_build_{t}.json"))]
for f in os.listdir(OUT):
    if f.startswith("xt_"): os.remove(os.path.join(OUT, f))
core, data["xshards"] = [l for l in lots if l["tk"] not in XT], []
for t in XT:
    part = [l for l in lots if l["tk"] == t]
    tab, ix = [], {}
    def T(v):   # repeated long strings (district basis, envelope text, flags, status) ship once per shard
        if not isinstance(v, str) or len(v) < 40: return v
        if v not in ix: ix[v] = len(tab); tab.append(v)
        return {"$": ix[v]}
    packed = [{k: T(v) for k, v in l.items()} for l in part]
    fn = f"xt_{t}.json"; atomic_write(os.path.join(OUT, fn), json.dumps({"tab": tab, "lots": packed}, separators=(",", ":"))); data["xshards"].append(fn)
data["xanswers"] = []   # town-wide verified answers (district_constant): every parcel of the town answerable, not only 6+ briefs
for f in os.listdir(OUT):
    if f.startswith("xa_"): os.remove(os.path.join(OUT, f))
for t in XT:
    RR = json.load(open(os.path.join(R, "rules", "expansion", "towns", f"{t}_rules.json")))
    if not RR.get("district_constant"): continue
    rows = []
    for p in rd(f"snapshot/{t}/parcels.csv"):
        a = (p.get("address") or "").strip()
        rows.append([p["printkey"], a or f"Parcel {p['printkey']} (no street address on record)", norm_addr(a), (p.get(RR["district_field"]) or "").strip()])
    fn = f"xa_{t}.json"
    atomic_write(os.path.join(OUT, fn), json.dumps({"town": RR["town"], "answer": RR["district_constant"], "why": RR["excluded"][RR["district_constant"]], "basis": RR["district_basis"], "verified": RR["verified"],
               "lines": RR.get("town_lines", []), "zone_label": f"Assessor zone ({RR['district_field']} field, reference only)", "rows": rows}, separators=(",", ":")))
    data["xanswers"].append(fn)
data["lots"] = core
atomic_write(os.path.join(OUT, "data.json"), json.dumps(data, separators=(",", ":")))
print(f"data.json: {len(lots)} lots, {len(devs)} developers/architects, {len(leads)} leads; {os.path.getsize(os.path.join(OUT, 'data.json')) / 1e6:.1f} MB; {acc[:60]}")
_need = ["index.html", "data.json", "tracked.json", "dev_names.json"] + data["xshards"] + data["xanswers"]
_miss = [f for f in _need if not os.path.isfile(os.path.join(OUT, f)) or os.path.getsize(os.path.join(OUT, f)) == 0]
if _miss:
    _sh.rmtree(OUT, ignore_errors=True)
    raise SystemExit(f"build_ui: staging build is missing {_miss}; bounty/ui/out kept unchanged")
_guard.commit_dir(FINAL_OUT, "build_ui", "files")
