"""BOUNTY integrity checker (Job 2). Reads the inbox CSVs, the status ledger and the Bronx snapshot,
and reports CLEAN or a finite, named conflict list. It never edits a CSV.

Checks
  schema      header / field-count breaks, blank lines, columns that vanished or were renamed vs bounty/inbox/_schema.json
  duplicate   the same BBL twice in one file (different ids / rows)
  status      cross-file status conflicts: the ledger (bounty/inbox/status.csv) says SOLD / KILLED / UNDER CONTRACT
              but a row elsewhere still treats the lot as available (listing, letter target, zoning queue)
  sale-price  a recorded sale that ACRIS does not show (the 742 pattern), or a sale price equal to a listing ask
  stale       statuses older than 30 days without a re-check
  church      a church-owned lot filed as a target anywhere
  board       Decision Board export (bounty/inbox/decision_board.csv) rows that disagree with the CSVs
  snapshot    snapshot datasets past their refresh cadence or FAILED

Output: bounty/data/integrity.json and bounty/data/integrity.md. Exit 0 either way; the report is the result.
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, gzip, io, json, os, re, sys
from datetime import date, datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # bounty/
INBOX, DATA, SNAP = (os.path.join(ROOT, d) for d in ("inbox", "data", "snapshot"))
sys.path.insert(0, SNAP)
from lookup import Resolver, split_address   # noqa: E402

TODAY = date.today()
STALE_DAYS = 30
SOLDISH = {"SOLD", "KILLED", "UNDER CONTRACT", "OFF MARKET", "WITHDRAWN"}
# Dec 26, 2026 doctrine: no $/unit screen anywhere on the platform. These columns are retired, so the schema check never asks for them back.
RETIRED_COLUMNS = {"price_per_potential_unit", "comp_price_per_unit_median", "discount_vs_comps_pct", "score", "max_land_per_unit"}
BX_TOWNS = {"bronx", "the bronx", "bronx, ny"}
conflicts = []

accepted = []   # named, accepted exceptions: reported, not counted as conflicts
def add(check, file, detail, row=None, bbl="", address="", fix=""):
    conflicts.append({"check": check, "file": file, "row": row, "bbl": bbl, "address": address, "detail": detail, "fix": fix})

def snap_csv(name):
    with gzip.open(os.path.join(SNAP, "bx", name), "rt", newline="") as f: return list(csv.DictReader(f))

def read_rows(path):
    """(header, rows as (line_no, dict, raw_field_count)); blank lines reported separately."""
    text = open(path, encoding="utf-8").read()
    lines_rows, blanks = [], []
    rdr = csv.reader(io.StringIO(text))
    header = next(rdr, [])
    for rec in rdr:
        ln = rdr.line_num
        if not rec or all(not c.strip() for c in rec): blanks.append(ln); continue
        lines_rows.append((ln, dict(zip(header, rec + [""] * (len(header) - len(rec)))), len(rec)))
    return header, lines_rows, blanks

def d(s):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(s or ""))
    return date(int(m[1]), int(m[2]), int(m[3])) if m else None

def main():
    R = Resolver()
    ctx = {r["bbl"]: r for r in snap_csv("lot_context.csv.gz")}
    manifest = json.load(open(os.path.join(SNAP, "manifest.json")))

    # ---------- ACRIS: last deed per BBL (board BBLs only)
    legals = snap_csv("acris_legals.csv.gz"); master = {r["document_id"]: r for r in snap_csv("acris_master.csv.gz")}
    parties = {}
    for p in snap_csv("acris_parties.csv.gz"): parties.setdefault(p["document_id"], []).append(p)
    deeds = {}
    for l in legals:
        mr = master.get(l["document_id"])
        if not mr or not str(mr.get("doc_type", "")).startswith("DEED"): continue
        deeds.setdefault(l["bbl"], []).append(mr)
    for b in deeds: deeds[b].sort(key=lambda r: (r.get("document_date") or "", r.get("recorded_datetime") or ""))
    acris_good = d(manifest["datasets"].get("acris_master", {}).get("publisher_release"))
    acris_bbls = {l["bbl"] for l in legals}

    def last_deed(b):
        ds = deeds.get(b) or []
        if not ds: return None
        x = ds[-1]
        buyers = [p["name"] for p in parties.get(x["document_id"], []) if p.get("party_type") == "2"]
        return {"date": (x.get("document_date") or "")[:10], "amount": float(x.get("document_amt") or 0), "doc": x["document_id"],
                "type": x.get("doc_type"), "grantee": "; ".join(buyers)}

    # ---------- per-file reads + schema
    schema_path = os.path.join(INBOX, "_schema.json")
    schema = json.load(open(schema_path)) if os.path.exists(schema_path) else {}
    files = {}
    for fn in sorted(os.listdir(INBOX)):
        if not fn.endswith(".csv"): continue
        header, rows, blanks = read_rows(os.path.join(INBOX, fn))
        files[fn] = (header, rows)
        for ln in blanks: add("schema", fn, f"blank line at line {ln}", row=ln, fix="delete the blank line")
        for ln, r, n in rows:
            if n != len(header): add("schema", fn, f"line {ln} has {n} fields, header has {len(header)}", row=ln,
                                     address=r.get("address", ""), fix="quote any value containing a comma")
        exp = schema.get(fn)
        if exp:
            gone = [c for c in exp if c not in header and c not in RETIRED_COLUMNS]
            if gone: add("schema", fn, f"expected columns missing: {', '.join(gone)}", fix="restore the columns (downstream readers use them)")
    # record the current header set as the schema baseline the first time (additive columns are fine)
    if not schema:
        atomic_write(schema_path, json.dumps({fn: h for fn, (h, _) in files.items()}, indent=1)); print("schema baseline written")

    # ---------- BBL per row
    def bbl_of(fn, r):
        txt = " ".join(str(v) for k, v in r.items() if k in ("url", "parcel_id", "id", "source_url", "bbl", "parcel"))
        m = re.findall(r"(?<!\d)(2\d{9})(?!\d)", txt)
        if m: return m[0], "record"
        town = (r.get("town") or "").strip().lower()
        if town in BX_TOWNS and r.get("address"):
            hit = R.resolve(r["address"])
            if hit: return hit["bbl"], hit["method"] + (f" to {hit['matched']}" if hit.get("method") == "fuzzy" and hit.get("matched") else "")
        return "", ""

    index = {}   # bbl -> [(file, line, row)]
    for fn, (header, rows) in files.items():
        if fn in ("status.csv", "decision_board.csv"): continue
        seen = {}
        for ln, r, _ in rows:
            if (r.get("town") or "").strip().lower() not in BX_TOWNS and not re.search(r"\b2\d{9}\b", r.get("parcel_id", "") + r.get("url", "")): continue
            b, how = bbl_of(fn, r)
            if not b: continue
            index.setdefault(b, []).append((fn, ln, r))
            if b in seen and fn in ("listings.csv", "offmarket.csv", "zoning.csv"):
                add("duplicate", fn, f"BBL {b} appears on lines {seen[b]} and {ln}", row=ln, bbl=b, address=r.get("address", ""),
                    fix="merge the rows or mark one superseded")
            seen.setdefault(b, ln)

    # ---------- status ledger vs everything else
    ledger = {}
    if "status.csv" in files:
        for ln, r, _ in files["status.csv"][1]:
            b = r.get("bbl") or (R.resolve(r.get("address", "")) or {}).get("bbl", "")
            if not b: add("status", "status.csv", f"line {ln}: address does not resolve to a Bronx BBL", row=ln, address=r.get("address", "")); continue
            ledger[b] = dict(r, line=ln)
            st, sd, chk = (r.get("status") or "").upper(), d(r.get("status_date")), d(r.get("checked"))
            if st == "CONFLICTED":
                add("status", "status.csv", f"CONFLICTED: {r.get('evidence', '')[:260]}", row=ln, bbl=b, address=r.get("address", ""), fix="Muse to settle at deed level")
            if chk and (TODAY - chk).days > STALE_DAYS and st not in ("SOLD", "KILLED"):
                add("stale", "status.csv", f"{st} last checked {chk} ({(TODAY - chk).days} days)", row=ln, bbl=b, address=r.get("address", ""), fix="re-check status")
            # claimed sale vs ACRIS
            if st == "SOLD" and b in acris_bbls:
                ld = last_deed(b)
                if sd and acris_good and sd <= acris_good and (not ld or d(ld["date"]) < sd - timedelta(days=45)):
                    add("sale-price", "status.csv", f"SOLD {sd} but ACRIS (good through {acris_good}) shows no deed then; last deed {ld['date'] + ' $' + format(int(ld['amount']), ',') if ld else 'none'}",
                        row=ln, bbl=b, address=r.get("address", ""), fix="re-verify the sale")
            if st == "NOT SOLD" and b in acris_bbls:
                ld = last_deed(b)
                claim = re.search(r"last deed (\d{4}-\d{2}-\d{2}).*?\$([\d,]+)", r.get("evidence", ""))
                if claim and ld and (ld["date"] != claim[1] or int(ld["amount"]) != int(claim[2].replace(",", ""))):
                    add("sale-price", "status.csv", f"ledger says last deed {claim[1]} ${claim[2]}; ACRIS shows {ld['date']} ${int(ld['amount']):,} ({ld['grantee']})",
                        row=ln, bbl=b, address=r.get("address", ""), fix="correct the ledger evidence")
            if st in SOLDISH:
                for fn, l2, r2 in index.get(b, []):
                    if fn in ("comps.csv", "precedents.csv"): continue
                    st2 = (r2.get("status") or "").upper()
                    if st2 == st: continue
                    # Dec 26, 2026: evaluated.csv has no status column; its convention carries a closure in the reason lead,
                    # "Cause: offering closed (site SOLD ..." on a DOES NOT WORK row. That lead clears the flag when it names the ledger's status.
                    lead = re.match(r"\s*Cause: offering closed \(site (UNDER CONTRACT|OFF MARKET|SOLD|KILLED|WITHDRAWN)\b", r2.get("reason") or "")
                    if fn == "evaluated.csv" and lead and lead.group(1).strip() == st and (r2.get("verdict") or "").strip() == "DOES NOT WORK": continue
                    if fn == "board_export.csv" and (r2.get("section") or "") == "killed": continue   # board's killed section is consistent with SOLD / KILLED
                    add("status", fn, f"ledger says {st} ({sd or 'date ?'}) but {fn} line {l2} still carries it{(' as ' + st2) if st2 else ''}",
                        row=l2, bbl=b, address=r2.get("address", ""), fix=f"mark {st} in {fn} (or remove from targets)")

    # ---------- listings rows with a status column: stale + vs ledger
    if "listings.csv" in files:
        for ln, r, _ in files["listings.csv"][1]:
            st, sd = (r.get("status") or "").upper(), d(r.get("status_checked") or r.get("status_date") or r.get("date"))
            if st in ("", "ACTIVE") and sd and (TODAY - sd).days > STALE_DAYS:
                add("stale", "listings.csv", f"status {st or 'unstated'} not re-checked since {sd} ({(TODAY - sd).days} days)", row=ln,
                    address=r.get("address", ""), fix="re-check listing status")

    # ---------- comps: sale prices (ACRIS + ask-equals-sale)
    asks = {}
    for ln, r, _ in files.get("listings.csv", ([], []))[1]:
        b, _ = bbl_of("listings.csv", r)
        if b and r.get("price"): asks.setdefault(b, []).append((float(re.sub(r"[^\d.]", "", r["price"]) or 0), ln))
    for ln, r, _ in files.get("comps.csv", ([], []))[1]:
        if (r.get("town") or "").strip().lower() not in BX_TOWNS: continue
        b, how = bbl_of("comps.csv", r)
        price = float(re.sub(r"[^\d.]", "", r.get("price") or "") or 0)
        if not b: add("sale-price", "comps.csv", "Bronx comp does not resolve to a BBL, so its sale cannot be checked in ACRIS", row=ln, address=r.get("address", ""), fix="add the BBL"); continue
        for a, l2 in asks.get(b, []):
            if a and abs(a - price) < 1: add("sale-price", "comps.csv", f"sale price ${int(price):,} equals listings.csv line {l2} asking price", row=ln, bbl=b, address=r.get("address", ""), fix="confirm the recorded deed amount")
        sd = d(r.get("date"))
        if b in acris_bbls and sd and acris_good and sd <= acris_good:
            ld = last_deed(b)
            near = [x for x in deeds.get(b, []) if d(x.get("document_date")) and abs((d(x["document_date"]) - sd).days) <= 120]
            if not near: add("sale-price", "comps.csv", f"no ACRIS deed within 120 days of {sd} (last deed {ld['date'] if ld else 'none'})", row=ln, bbl=b, address=r.get("address", ""), fix="verify the sale or drop the comp")
        elif b not in acris_bbls and "fuzzy" in str(how):
            # Dec 26, 2026: a fuzzy address match never joins the ACRIS board (build.py skips fuzzy hits), so a refresh cannot heal it
            add("sale-price", "comps.csv", f"address resolves only by a fuzzy match ({how}); the BBL is unconfirmed, so the snapshot never pulls it and its sale cannot be checked in ACRIS", row=ln, bbl=b, address=r.get("address", ""), fix="put the confirmed BBL on the comp row")
        elif b not in acris_bbls:
            add("sale-price", "comps.csv", "BBL not in the ACRIS snapshot yet (added next weekly refresh)", row=ln, bbl=b, address=r.get("address", ""))
        elif sd and acris_good and sd > acris_good:
            add("sale-price", "comps.csv", f"sale {sd} is after ACRIS Open Data good-through {acris_good}: UNVERIFIABLE until published", row=ln, bbl=b, address=r.get("address", ""))

    # ---------- church rule (Dec 6 2026): held unless both limbs are cleared in church_cleared.csv
    cleared = {}
    if os.path.exists(os.path.join(INBOX, "church_cleared.csv")):
        for r in csv.DictReader(open(os.path.join(INBOX, "church_cleared.csv"), encoding="utf-8")):
            if (r.get("buildability_verified") or "").upper().startswith("Y") and (r.get("availability_verified") or "").upper().startswith("Y"): cleared[r["bbl"]] = r
    for b, hits in index.items():
        if ctx.get(b, {}).get("church") == "Y" and b not in cleared:
            for fn, ln, r in hits:
                if fn in ("offmarket.csv", "listings.csv", "zoning.csv", "screen.csv", "underwriting.csv"):
                    add("church", fn, f"church-owned or religious-use lot (owner {R.pluto.get(b, {}).get('OwnerName')}, class {R.pluto.get(b, {}).get('BldgClass')}) filed as a target: CHURCH-HELD",
                        row=ln, bbl=b, address=r.get("address", ""), fix="hold out of targets unless buildability AND availability are verified in church_cleared.csv")

    # ---------- Decision Board diff (bounty/inbox/board_export.csv, Muse's export of the board)
    bpath = os.path.join(INBOX, "board_export.csv")
    if os.path.exists(bpath):
        def board_state(t):
            t = (t or "").lower()
            if re.search(r"\bconflicted\b", t): return "CONFLICTED"
            if "not sold" in t or "live candidate" in t: return "NOT SOLD"
            if "under contract" in t: return "UNDER CONTRACT"
            if re.search(r"\bkilled\b|self-develop", t): return "KILLED"
            if re.search(r"(?<!not )\bsold\b(?! subject| as is| at auction| by the)", t) and not re.search(r"\b(reo|listed)\b", t): return "SOLD"
            return ""
        n_bx = n_res = 0
        aliases = {}
        apath = os.path.join(INBOX, "address_aliases.csv")
        if os.path.exists(apath):
            for _, a, _ in read_rows(apath)[1]:
                aliases[re.sub(r"\s+", " ", (a.get("alias") or "").strip().upper())] = a
        exempt = []
        for ln, r, _ in read_rows(bpath)[1]:
            if "bronx" not in (r.get("town") or "").lower(): continue
            n_bx += 1
            addr = r.get("address") or ""
            parts = []
            for seg in re.split(r";|,| and (?=\d)", re.sub(r"\(.*?\)|:.*$", "", addr)):
                m = re.match(r"\s*((?:\d+[A-Za-z]?\s*(?:-|\+|/|&)\s*)*\d+[A-Za-z]?)\s+([A-Za-z].*?)\s*$", seg)
                if not m: continue
                nums = re.findall(r"\d+", m.group(1))
                st = re.match(r"(.+?\s(?:St|Street|Ave|Avenue|Blvd|Boulevard|Rd|Road|Pl|Place|Pkwy|Parkway|Ter|Terrace|Concourse|Expy|Ct|Court|Dr|Drive|Ln|Lane|Sq|Square)\b\.?(?:\s+(?:East|West|North|South)\b)?)", m.group(2), re.I)
                if not st: continue
                street = st.group(1)
                if re.search(r"\d+\s*-\s*\d+", m.group(1)) and len(nums) == 2 and int(nums[1]) - int(nums[0]) <= 12 and "/" not in m.group(1) and "+" not in m.group(1):
                    nums = [nums[0]]                   # a hyphenated house range is one address (the resolver reads the range)
                parts += [f"{n} {street}" for n in nums]
            hits = [R.resolve(x) for x in parts]
            bbls = [h["bbl"] for h in hits if h and h["method"] in ("exact", "dof-range")]
            for x in parts:
                al = aliases.get(re.sub(r"\s+", " ", x.strip().upper()))
                if al and not bbls:
                    bbls = [al["bbl"]]
                    if (al.get("confirmed") or "").upper() != "Y":
                        add("board", "board_export.csv", f"matched by alias only ({al.get('match_basis','')}); BBL not confirmed", row=ln, bbl=al["bbl"], address=addr, fix="confirm the BBL on the next verification pass")
            if not bbls and (r.get("section") or "") == "verdicts":
                exempt.append(f"line {ln}: {addr}"); continue     # group / verdict rows: named, accepted exception (Muse 2026-12-06 §6.5)
            if not bbls and not re.match(r"\s*\d", addr): continue          # findings, scripts and channel rows carry no lot
            if not bbls:
                add("board", "board_export.csv", "board row does not resolve to a Bronx BBL (exact or DOF-range address match)", row=ln, address=addr, fix="add the BBL to the board row")
                continue
            n_res += 1
            bst = board_state(" ".join([r.get("kind", ""), r.get("status", ""), r.get("verdict", "")]))
            for b in bbls:
                lst = (ledger.get(b, {}).get("status") or "").upper()
                dead = ("KILLED", "SOLD")
                if bst and lst and bst != lst and not (bst == "NOT SOLD" and lst in ("NOT SOLD", "ACTIVE")) and not (bst in dead and lst in dead):
                    add("board", "board_export.csv", f"board reads {bst}, status.csv reads {lst}", row=ln, bbl=b, address=addr, fix="reconcile in the Space")
                elif bst in ("SOLD", "KILLED", "UNDER CONTRACT", "CONFLICTED") and not lst:
                    add("board", "board_export.csv", f"board reads {bst}; status.csv has no row for this BBL", row=ln, bbl=b, address=addr, fix="add the status to status.csv with its evidence")
                elif lst in ("SOLD", "KILLED", "UNDER CONTRACT", "CONFLICTED") and not bst:
                    add("board", "board_export.csv", f"status.csv reads {lst}; the board row does not say so", row=ln, bbl=b, address=addr, fix="update the board row")
        print(f"board export: {n_bx} Bronx rows, {n_res} resolved to BBLs; {len(exempt)} verdict/group rows exempt")
        accepted.extend(f"board_export.csv {e}: verdict/group row, exempt from the BBL check (Muse 2026-12-06 §6.5)" for e in exempt)
    else:
        add("board", "board_export.csv", "board export not in the repo, so the board-vs-files diff cannot run", fix="commit bounty/inbox/board_export.csv")

    # ---------- snapshot freshness
    cad = {"pluto": None, "ztld": 30, "dob": 7, "acris_master": 7, "fema_zones": 30, "dof": 30, "zoning_districts": 30, "context": None}
    for k, e in manifest.get("datasets", {}).items():
        if e.get("status") == "FAILED": add("snapshot", "manifest.json", f"{k} FAILED: {e.get('error', '')[:160]}", fix="see snapshot run log")
        c = cad.get(k)
        if c and e.get("extracted_utc"):
            age = (datetime.now(timezone.utc) - datetime.strptime(e["extracted_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)).days
            if age > c + 1: add("snapshot", "manifest.json", f"{k} is {age} days old (cadence {c})", fix="snapshot refresh is failing")

    verdict = "CLEAN" if not conflicts else "CONFLICTS"
    out = {"generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "verdict": verdict, "count": len(conflicts),
           "acris_good_through": str(acris_good) if acris_good else None, "by_check": {}, "conflicts": conflicts}
    for c in conflicts: out["by_check"][c["check"]] = out["by_check"].get(c["check"], 0) + 1
    atomic_write(os.path.join(DATA, "integrity.json"), json.dumps(out, indent=1))
    md = [f"# BOUNTY integrity — {out['generated_utc']}", "", f"**{verdict}**" + (f": {len(conflicts)} named conflicts" if conflicts else ""),
          f"ACRIS Open Data good through {acris_good}. Snapshot manifest updated {manifest.get('updated_utc')}.", ""]
    for chk in sorted(out["by_check"]):
        md.append(f"## {chk} ({out['by_check'][chk]})")
        for c in [c for c in conflicts if c["check"] == chk]:
            md.append(f"- **{c['file']}**{(' line ' + str(c['row'])) if c['row'] else ''}{(' · ' + c['address']) if c['address'] else ''}{(' · BBL ' + c['bbl']) if c['bbl'] else ''}: {c['detail']}{(' → ' + c['fix']) if c['fix'] else ''}")
        md.append("")
    if accepted:
        md.append(f"## accepted exceptions ({len(accepted)}, not conflicts)")
        md.extend(f"- {a}" for a in accepted); md.append("")
    atomic_write(os.path.join(DATA, "integrity.md"), "\n".join(md) + "\n")
    print("\n".join(md))

if __name__ == "__main__":
    main()
