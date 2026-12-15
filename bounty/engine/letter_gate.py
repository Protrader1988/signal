"""BOUNTY letter gate (Job 5). Before letters mail, check each BBL against the official record.

Input  bounty/inbox/letter_gate.csv   bbl,address,owner_on_letter,mailing_address,letter_date
       (or --bbls 2028640021,2030960008 with the letter details taken from bounty/inbox/letters_log.csv)
Output bounty/data/letter_gate.json + letter_gate.md, stamped with the run time.

Per letter: GO, or CHANGED with the change named (new deed, new mortgage, new recording, new DOB filing,
owner mismatch). A gate result is good for 48 hours: anything reading it after that prints STALE.
Sources: ACRIS (legals / master / parties), DOF valuation (owner of record), DOB filings (BIS + DOB NOW),
MapPLUTO owner. --live re-pulls ACRIS / DOB / DOF for just these BBLs from NYC Open Data (Actions);
otherwise the snapshot is used. Every result carries the coverage date of each source.
The gate never contacts anyone and never mails anything.
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP, DATA, INBOX = (os.path.join(ROOT, d) for d in ("snapshot", "data", "inbox"))
SODA = "https://data.cityofnewyork.us/resource/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; BountyLetterGate/1.0)"}
VALID_HOURS = 48
STOP = {"LLC", "INC", "CORP", "CO", "THE", "OF", "AND", "LP", "LTD", "L", "P", "ASSOC", "ASSOCIATES", "TRUST", "ESTATE", "REALTY", "HOLDINGS"}

def rd(name):
    with gzip.open(os.path.join(SNAP, "bx", name), "rt", newline="") as f: return list(csv.DictReader(f))

def get(ds, where, select=None):
    p = {"$where": where, "$limit": 50000}
    if select: p["$select"] = select
    for i in range(6):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(SODA + ds + ".json?" + urllib.parse.urlencode(p), headers=UA), timeout=120).read())
        except Exception as e: last = e; time.sleep(4 * 2 ** i)
    raise RuntimeError(f"{ds}: {last}")

def toks(name):
    return {t for t in re.sub(r"[^A-Z0-9 ]", " ", (name or "").upper()).split() if t not in STOP and len(t) > 1}

def same_owner(a, b):
    ta, tb = toks(a), toks(b)
    return bool(ta and tb) and len(ta & tb) / min(len(ta), len(tb)) >= 0.6

def iso(s):
    s = str(s or ""); m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    if m: return m[1]
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", s)
    return f"{m[3]}-{m[1]}-{m[2]}" if m else ""

def load_sources(bbls, live):
    """-> per-BBL dict: docs [(recorded, doc_date, type, amount, id, party1, party2)], dob [(date, desc)], dof_owner, pluto_owner; coverage."""
    man = json.load(open(os.path.join(SNAP, "manifest.json")))["datasets"]
    cov = {"acris": man.get("acris_master", {}).get("publisher_release"), "dob": man.get("dob", {}).get("publisher_release"),
           "dof": man.get("dof", {}).get("publisher_release"), "pluto": man.get("pluto", {}).get("publisher_release"), "mode": "snapshot"}
    out = {b: {"docs": [], "dob": [], "dof_owner": "", "pluto_owner": ""} for b in bbls}
    if live:
        cov["mode"] = "live NYC Open Data"
        legals = []
        for i in range(0, len(bbls), 30):
            ors = " OR ".join(f"(block={int(b[1:6])} AND lot={int(b[6:])})" for b in bbls[i:i + 30])
            legals += get("8h5j-fqxa", f"borough=2 AND ({ors})")
        for r in legals: r["bbl"] = f"2{int(r['block']):05d}{int(r['lot']):04d}"
        ids = sorted({r["document_id"] for r in legals})
        master, parties = [], []
        for i in range(0, len(ids), 150):
            inl = ",".join(f"'{d}'" for d in ids[i:i + 150])
            master += get("bnx9-e6tj", f"document_id in({inl})"); parties += get("636b-3b5g", f"document_id in({inl})")
        gt = get("bnx9-e6tj", "1=1", select="max(good_through_date) as g")      # dataset-wide publication date, not per-document
        cov["acris"] = "live; ACRIS Open Data good through " + str((gt[0] if gt else {}).get("g", "?"))[:10]
        dof = []
        for i in range(0, len(bbls), 30):
            ors = " OR ".join(f"(block={int(b[1:6])} AND lot={int(b[6:])})" for b in bbls[i:i + 30])
            dof += get("8y4t-faws", f"boro=2 AND ({ors})", select="boro,block,lot,owner,year,period")
        for r in dof: r["bbl"] = f"2{int(r['block']):05d}{int(r['lot']):04d}"
        cov["dof"] = "live; roll " + max([r.get("year", "") for r in dof] or ["?"])
        dob = []
        blocks = sorted({b[1:6] for b in bbls}); want = set(bbls)
        for i in range(0, len(blocks), 40):
            vals = ",".join(f"'{x}','{int(x)}'" for x in blocks[i:i + 40])
            for ds, where, sysname in (("rbx6-tga4", f"borough='Bronx' AND block in({vals})", "DOB NOW"), ("ic3t-wcy2", f"borough='BRONX' AND block in({vals})", "BIS")):
                for r in get(ds, where):
                    try: b = f"2{int(r['block']):05d}{int(r['lot']):04d}"
                    except Exception: continue
                    if b in want: dob.append(dict(r, bbl=b, system=sysname))
        cov["dob"] = "live"
    else:
        legals = [r for r in rd("acris_legals.csv.gz") if r["bbl"] in out]
        ids = {r["document_id"] for r in legals}
        master = [r for r in rd("acris_master.csv.gz") if r["document_id"] in ids]
        parties = [r for r in rd("acris_parties.csv.gz") if r["document_id"] in ids]
        dof = [r for r in rd("dof_valuation.csv.gz") if r["bbl"] in out]
        dob = [r for r in rd("dob_filings.csv.gz") if r["bbl"] in out]
        missing = [b for b in bbls if b not in {r["bbl"] for r in legals}]
        if missing: cov["acris_missing"] = missing
    M = {m["document_id"]: m for m in master}
    P = {}
    for p in parties: P.setdefault(p["document_id"], []).append(p)
    for l in legals:
        m = M.get(l["document_id"])
        if not m: continue
        ps = P.get(l["document_id"], [])
        out[l["bbl"]]["docs"].append((iso(m.get("recorded_datetime")), iso(m.get("document_date")), m.get("doc_type", ""), float(m.get("document_amt") or 0),
                                     l["document_id"], "; ".join(p.get("name", "") for p in ps if p.get("party_type") == "1"),
                                     "; ".join(p.get("name", "") for p in ps if p.get("party_type") == "2")))
    for r in dof:
        if r.get("owner") and (not out[r["bbl"]]["dof_owner"] or r.get("period") == "3"): out[r["bbl"]]["dof_owner"] = r["owner"]
    for r in dob:
        d = iso(r.get("filing_date") or r.get("issued_date") or r.get("pre__filing_date") or r.get("latest_action_date"))
        out[r["bbl"]]["dob"].append((d, f"{r.get('system', 'DOB')} {r.get('job_type') or r.get('work_type') or ''} {r.get('job__') or r.get('job_filing_number') or ''} "
                                         f"{r.get('job_status_descrp') or r.get('filing_status') or r.get('permit_status') or ''}".strip()))
    pl = {r["BBL"]: r for r in rd("pluto.csv.gz") if r["BBL"] in out}
    for b in out: out[b]["pluto_owner"] = pl.get(b, {}).get("OwnerName", "")
    return out, cov

def gate(letters, live=False, now=None):
    now = now or datetime.now(timezone.utc)
    bbls = sorted({l["bbl"] for l in letters})
    src, cov = load_sources(bbls, live)
    m = re.search(r"\d{4}-\d{2}-\d{2}", str(cov.get("acris") or ""))
    acris_thru = m.group(0) if m else ""
    results = []
    for l in letters:
        s = src[l["bbl"]]; since = l.get("letter_date") or ""
        changes = []
        for rec, docd, t, amt, did, p1, p2 in s["docs"]:
            when = rec or docd
            if not since or when <= since: continue
            if t.startswith("DEED"): changes.append(f"new deed {when} (doc {did}) {p1} → {p2}" + (f" ${int(amt):,}" if amt else ""))
            elif t in ("MTGE", "AGMT", "BLAS", "AL&R"): changes.append(f"new mortgage {when} {t} ${int(amt):,} (doc {did}) → {p2}")
            elif t in ("ZONE", "CERT", "DECL", "CTOR", "EASE", "LEAS", "MLEA"): changes.append(f"new recording {when} {t} (doc {did})")
        for d, desc in s["dob"]:
            if since and d and d > since: changes.append(f"new DOB filing {d}: {desc}")
        # owner on the letter vs the current owner of record (latest deed grantee, else DOF, else MapPLUTO)
        deeds = sorted([x for x in s["docs"] if x[2].startswith("DEED")], key=lambda x: x[0] or x[1])
        record_owner = deeds[-1][6] if deeds else ""
        cur_owner = record_owner or s["dof_owner"] or s["pluto_owner"]
        letter_owner = l.get("owner_on_letter") or ""
        owner_ok = None
        if letter_owner:
            # the latest recorded deed is the owner of record; DOF / MapPLUTO only stand in when no deed is in the extract
            owner_ok = same_owner(letter_owner, record_owner) if record_owner else any(same_owner(letter_owner, o) for o in (s["dof_owner"], s["pluto_owner"]) if o)
            if not owner_ok:
                src_o = "latest ACRIS deed" if record_owner else "DOF / MapPLUTO"
                changes.append(f"owner mismatch: letter addressed to '{letter_owner}', {src_o} shows '{cur_owner}'")
        results.append({"bbl": l["bbl"], "address": l.get("address", ""), "letter_date": since, "owner_on_letter": letter_owner,
                        "owner_of_record": cur_owner, "result": "CHANGED" if changes else "GO", "changes": changes,
                        "caveat": (f"ACRIS Open Data is good through {acris_thru}: recordings between then and now cannot be seen yet"
                                   if acris_thru and (not since or since >= acris_thru) else "")})
    return {"run_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "valid_until_utc": (now + timedelta(hours=VALID_HOURS)).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "coverage": cov, "results": results}

def stamp(report, at=None):
    """GO / CHANGED as stored, or STALE once the run is more than 48 hours old."""
    at = at or datetime.now(timezone.utc)
    stale = at > datetime.strptime(report["valid_until_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    return "STALE" if stale else None

def to_md(rep):
    md = [f"# Letter gate — run {rep['run_utc']} (valid until {rep['valid_until_utc']}; after that every result reads STALE)", "",
          f"Sources ({rep['coverage'].get('mode')}): ACRIS {rep['coverage'].get('acris')} · DOF {rep['coverage'].get('dof')} · DOB {rep['coverage'].get('dob')} · MapPLUTO {rep['coverage'].get('pluto')}", ""]
    for r in rep["results"]:
        md.append(f"- **{r['result']}** · {r.get('letter_ref') or ''} {r['address']} (BBL {r['bbl']}) · {r.get('letter_state') or ''} letter {r['letter_date'] or 'date ?'} to {r['owner_on_letter'] or '?'}"
                  + "".join(f"\n  - {c}" for c in r["changes"]) + (f"\n  - note: {r['caveat']}" if r["caveat"] else ""))
    go = sum(r["result"] == "GO" for r in rep["results"])
    md += ["", f"{go} GO · {len(rep['results']) - go} CHANGED"]
    if rep.get("not_gated"):
        md += ["", f"NOT GATED ({len(rep['not_gated'])}): outside the Bronx snapshot or no exact address match. These need a BBL in letters_log.csv or are out of the Bronx-only scope:"] + [f"- {x}" for x in rep["not_gated"]]
    return "\n".join(md) + "\n"

LETTER_STATES = ("BUILT", "MAILED", "REPLIED")

def letter_state(r):
    st = (r.get("state") or "").strip().upper()
    if st in LETTER_STATES: return st
    m = re.search(r"STATUS\s+([A-Za-z_]+)", r.get("notes") or "")      # Muse's log keeps the mail status in notes ("STATUS mailed")
    if not m: return ""
    v = m.group(1).lower()
    return "MAILED" if v.startswith("mailed") else "REPLIED" if v.startswith("repl") else "BUILT" if v.startswith("built") else v.upper()

def letters_from_log(date_from=None, date_to=None, states=None):
    """Letters from bounty/inbox/letters_log.csv, one per lot. BBLs come from the bbl column or, when blank, from the Bronx
    snapshot address index (exact or DOF range only; anything else is listed as unresolved, never guessed)."""
    sys.path.insert(0, SNAP)
    from lookup import Resolver
    R = Resolver()
    out, skipped = [], []
    for r in csv.DictReader(open(os.path.join(INBOX, "letters_log.csv"), encoding="utf-8")):
        d, st = r.get("date", ""), letter_state(r)
        if date_from and d < date_from or date_to and d > date_to: continue
        if states and st not in states: continue
        bbls = re.findall(r"(?<!\d)2\d{9}(?!\d)", r.get("bbl") or "")
        addrs = [a.strip() for a in (r.get("address") or "").split(";") if a.strip()]
        if not bbls:
            for a in addrs:
                hit = R.resolve(a)
                if hit and hit["method"] in ("exact", "dof-range"): bbls.append(hit["bbl"])
                else: skipped.append(f"{a} ({r.get('state') or '?'}; {'closest Bronx match ' + hit['matched'] + ' not taken without confirmation' if hit else 'no exact or DOF-range match in the Bronx snapshot'})")
        for b in dict.fromkeys(bbls):
            out.append({"bbl": b, "address": r.get("address", ""), "owner_on_letter": r.get("owner_on_letter", ""),
                        "mailing_address": r.get("mailing_address", ""), "letter_date": d, "letter_state": st,
                        "letter_ref": (re.search(r"LETTER\s+([\w-]+)", r.get("notes") or "") or [None, ""])[1]})
    return out, skipped

def main(argv):
    live = "--live" in argv
    skipped = []
    if "--log" in argv:
        a = argv[argv.index("--log") + 1:argv.index("--log") + 3]
        a = [x for x in a if re.match(r"\d{4}-\d{2}-\d{2}", x)]
        letters, skipped = letters_from_log(*(a + [None, None])[:2])
    elif "--bbls" in argv:
        want = argv[argv.index("--bbls") + 1].split(",")
        log = {r["bbl"]: r for r in csv.DictReader(open(os.path.join(INBOX, "letters_log.csv"), encoding="utf-8"))}
        letters = [{"bbl": b, "address": log.get(b, {}).get("address", ""), "owner_on_letter": log.get(b, {}).get("owner_on_letter", ""),
                    "mailing_address": log.get(b, {}).get("mailing_address", ""), "letter_date": log.get(b, {}).get("date", "")} for b in want]
    else:
        letters = [r for r in csv.DictReader(open(os.path.join(INBOX, "letter_gate.csv"), encoding="utf-8")) if re.match(r"^2\d{9}$", r.get("bbl", ""))]
    if not letters:
        print("letter gate: no letters to check (bounty/inbox/letter_gate.csv is empty)"); return
    rep = gate(letters, live=live)
    rep["not_gated"] = skipped
    for r, l in zip(rep["results"], letters):
        r["letter_state"] = l.get("letter_state", ""); r["letter_ref"] = l.get("letter_ref", "")
    atomic_write(os.path.join(DATA, "letter_gate.json"), json.dumps(rep, indent=1))
    atomic_write(os.path.join(DATA, "letter_gate.md"), to_md(rep))
    print(to_md(rep))

if __name__ == "__main__":
    main(sys.argv[1:])
