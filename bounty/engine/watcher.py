"""BOUNTY filings and recordings watcher (Job 4).

Every board, lettered and watched Bronx BBL is diffed against the last run: a new ACRIS recording or a new DOB
filing is a same-day flag with the document type and date. This is the early warning for "owner is developing it
themselves" (deed to a development entity, construction loan, zoning-lot or NB / DM filing) and for quiet sales.

    python bounty/engine/watcher.py                      # daily: diff the snapshot against bounty/data/watch_state.json
    python bounty/engine/watcher.py --replay 2026-06-01 2026-06-30
                                                         # replay: baseline = everything dated before START,
                                                         # flags = everything dated START..END (historical test)

Reads only the snapshot (bounty/snapshot/bx). ACRIS Open Data lags: its good-through date is printed on every report,
so "no new recordings" never reads as "nothing happened".
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, json, os, re, sys
from datetime import date, datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP, DATA, INBOX = (os.path.join(ROOT, d) for d in ("snapshot", "data", "inbox"))
sys.path.insert(0, SNAP)
STATE = os.path.join(DATA, "watch_state.json")

DOC = {  # ACRIS document types that matter for a development watch (DOF document control codes)
    "DEED": ("sale / transfer", "high"), "DEEDO": ("deed, other", "high"), "DEED, RC": ("deed with restrictive covenant", "high"),
    "MTGE": ("mortgage", "med"), "AGMT": ("mortgage agreement (spreader / consolidation / building loan)", "med"),
    "AL&R": ("assignment of leases and rents", "med"), "BLAS": ("building loan agreement", "high"), "ZONE": ("zoning lot description", "high"),
    "CERT": ("certification (zoning lot / party in interest)", "high"), "DECL": ("declaration (restrictive / zoning)", "high"),
    "EASE": ("easement", "med"), "LEAS": ("lease", "med"), "MLEA": ("memorandum of lease", "med"), "CTOR": ("contract of sale / memorandum", "high"),
    "SAT": ("satisfaction of mortgage", "low"), "ASST": ("assignment of mortgage", "low"), "TL&R": ("termination of leases and rents", "low"),
    "SAGE": ("subordination", "low"), "PREL": ("partial release", "low"), "AALR": ("assignment of A.L.R.", "low"),
}
DOB_SEV = {"NB": "high", "DM": "high", "A1": "med", "New Building": "high", "Full Demolition": "high", "Alteration CO": "med",
           "Foundation": "high", "Earth Work": "high", "Support of Excavation": "high", "General Construction": "med", "Structural": "med"}

def rd(name):
    with gzip.open(os.path.join(SNAP, "bx", name), "rt", newline="") as f: return list(csv.DictReader(f))

def iso(s):
    s = str(s or "")
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m: return s[:10]
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", s)
    return f"{m[3]}-{m[1]}-{m[2]}" if m else ""

def watch_set():
    """board + lettered + watched BBLs, the same list the snapshot pulls ACRIS / DOB for, plus the letters log."""
    import build
    s = set(build.board_bbls())
    for fn in ("letters_log.csv", "status.csv"):
        p = os.path.join(INBOX, fn)
        if os.path.exists(p):
            for r in csv.DictReader(open(p, encoding="utf-8")):
                if re.match(r"^2\d{9}$", r.get("bbl") or ""): s.add(r["bbl"])
    return s

def items(watch):
    """Every ACRIS recording and DOB filing on a watched BBL, as uniform dicts keyed for diffing."""
    pl = {r["BBL"]: r for r in rd("pluto.csv.gz")}
    master = {r["document_id"]: r for r in rd("acris_master.csv.gz")}
    parties = {}
    for p in rd("acris_parties.csv.gz"): parties.setdefault(p["document_id"], []).append(p)
    out = {}
    for l in rd("acris_legals.csv.gz"):
        b = l["bbl"]
        if b not in watch: continue
        m = master.get(l["document_id"])
        if not m: continue
        t = m.get("doc_type", "")
        what, sev = DOC.get(t, (t.lower(), "low"))
        amt = float(m.get("document_amt") or 0)
        if t in ("MTGE", "AGMT", "AL&R") and amt >= 1_000_000: what, sev = what + " ≥ $1M (possible construction / acquisition loan)", "high"
        ps = parties.get(l["document_id"], [])
        key = f"ACRIS:{l['document_id']}:{b}"
        out[key] = {"key": key, "kind": "ACRIS", "bbl": b, "address": pl.get(b, {}).get("Address", ""), "type": t, "what": what, "severity": sev,
                    "date": iso(m.get("recorded_datetime")), "doc_date": iso(m.get("document_date")), "amount": amt, "id": l["document_id"],
                    "party1": "; ".join(p["name"] for p in ps if p.get("party_type") == "1")[:160],
                    "party2": "; ".join(p["name"] for p in ps if p.get("party_type") == "2")[:160]}
    for r in rd("dob_filings.csv.gz"):
        b = r["bbl"]
        if b not in watch: continue
        jt = r.get("job_type") or r.get("work_type") or ""
        jid = r.get("job__") or r.get("job_filing_number")
        key = f"DOB:{r.get('system')}:{jid}:{r.get('doc__', '')}:{r.get('work_permit', '')}"
        d = iso(r.get("filing_date") or r.get("pre__filing_date") or r.get("latest_action_date"))
        out[key] = {"key": key, "kind": "DOB", "bbl": b, "address": pl.get(b, {}).get("Address", ""), "type": jt, "severity": next((v for k, v in DOB_SEV.items() if k.lower() in jt.lower()), "low"),
                    "what": f"DOB {r.get('system')} {jt} filing · status {r.get('job_status_descrp') or r.get('filing_status') or '?'}"
                            + (f" · proposed {r.get('proposed_dwelling_units')} units" if r.get("proposed_dwelling_units") else "")
                            + (f" · {r.get('proposed_no_of_stories')} stories" if r.get("proposed_no_of_stories") else ""),
                    "date": d, "id": jid, "party1": (r.get("owner_s_business_name") or "")[:120], "party2": "", "amount": 0}
    return out

def report(flags, mode, man, extra=""):
    acris_good = man["datasets"].get("acris_master", {}).get("publisher_release", "?")
    dob_rel = man["datasets"].get("dob", {}).get("publisher_release", "?")
    flags.sort(key=lambda f: ({"high": 0, "med": 1, "low": 2}[f["severity"]], f["date"]), reverse=False)
    hi = [f for f in flags if f["severity"] != "low"]
    md = [f"# BOUNTY watcher — {mode}", "", f"{len(hi)} flags ({len(flags)} items incl. routine). {extra}",
          f"ACRIS: {acris_good}. DOB: {dob_rel}.", ""]
    for f in flags:
        amt = f" ${int(f['amount']):,}" if f.get("amount") else ""
        md.append(f"- **{f['severity'].upper()}** {f['date']} · {f['address']} (BBL {f['bbl']}) · {f['kind']} {f['type']}{amt}: {f['what']}"
                  + (f" · {f['party1']} → {f['party2']}" if f.get("party1") or f.get("party2") else "") + f" · id {f['id']}")
    return "\n".join(md) + "\n"

def main(argv):
    man = json.load(open(os.path.join(SNAP, "manifest.json")))
    watch = watch_set()
    cur = items(watch)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if "--replay" in argv:
        a, b = argv[argv.index("--replay") + 1], argv[argv.index("--replay") + 2]
        flags = [x for x in cur.values() if x["date"] and a <= x["date"] <= b]
        out = report(flags, f"REPLAY {a} → {b}", man, f"Baseline = everything dated before {a}; {len(watch)} watched BBLs.")
        print(out); return flags
    state = json.load(open(STATE)) if os.path.exists(STATE) else None
    if state is None:
        # first run: record the baseline; flag only items dated within the last 7 days so nothing recent is lost
        cutoff = date.fromordinal(date.today().toordinal() - 7).isoformat()
        flags = [x for x in cur.values() if x["date"] >= cutoff]
        note = f"FIRST RUN: baseline of {len(cur)} existing recordings/filings recorded; only items dated since {cutoff} flagged."
    else:
        seen = set(state["seen"])
        flags = [x for x in cur.values() if x["key"] not in seen]
        new_watch = sorted(watch - set(state.get("watch", [])))
        note = f"{len(watch)} watched BBLs" + (f"; {len(new_watch)} newly watched (their history is baseline, not flagged)" if new_watch else "")
        if new_watch: flags = [f for f in flags if f["bbl"] not in new_watch]
    atomic_write(STATE, json.dumps({"updated_utc": now, "watch": sorted(watch), "seen": sorted(cur)}, separators=(",", ":")))
    out = report(flags, f"DAILY {now[:10]}", man, note)
    hist_p = os.path.join(DATA, "watch_flags.json")
    hist = json.load(open(hist_p)) if os.path.exists(hist_p) else []
    hist = [{"run_utc": now, "note": note, "flags": [f for f in flags if f["severity"] != "low"], "routine": len([f for f in flags if f["severity"] == "low"])}] + hist[:89]
    atomic_write(hist_p, json.dumps(hist, indent=1))
    atomic_write(os.path.join(DATA, "watch.md"), out)
    print(out)

if __name__ == "__main__":
    main(sys.argv[1:])
