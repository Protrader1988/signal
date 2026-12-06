"""Job 5 acceptance (planted-change part): the gate returns GO on unchanged letters and catches a planted change,
and a result older than 48 hours reads STALE. The 21 letters mailed Dec 5-6, 2026 run once their list is in
bounty/inbox/letters_log.csv (state MAILED, dates 2026-12-05 / 2026-12-06)."""
import csv, os, sys
from datetime import datetime, timezone, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import letter_gate as G  # noqa: E402

fails = []
def chk(n, ok, d=""):
    print(("PASS  " if ok else "FAIL  ") + n + (f"  — {d}" if d else "")); (fails.append(n) if not ok else None)

test = [
    # planted change: letter dated before the 2026-06-10 deed on 2301 Grand Concourse
    {"bbl": "2031640031", "address": "2301 Grand Concourse", "owner_on_letter": "GRAND CONCOURSE GROUP LLC", "letter_date": "2026-05-01"},
    # unchanged: 742 E 214th letter after the 2025 mortgage, addressed to the owner of record
    {"bbl": "2046610051", "address": "742 East 214th Street", "owner_on_letter": "ABREU, STALIN", "letter_date": "2026-10-15"},
    # owner mismatch: letter addressed to the previous owner
    {"bbl": "2046610051", "address": "742 East 214th Street", "owner_on_letter": "LETTERA, DIANA M", "letter_date": "2026-10-15"},
    # unchanged: 747 E 180th letter to the owner of record
    {"bbl": "2030960008", "address": "747 East 180th Street", "owner_on_letter": "COSME, JULIA", "letter_date": "2026-11-25"},
]
rep = G.gate(test)
r = rep["results"]
chk("planted post-letter deed caught (2301 Grand Concourse)", r[0]["result"] == "CHANGED" and any("new deed" in c for c in r[0]["changes"]), "; ".join(r[0]["changes"])[:200])
chk("unchanged letter returns GO (742 E 214th)", r[1]["result"] == "GO", r[1]["caveat"])
chk("owner mismatch caught (742 E 214th to prior owner)", r[2]["result"] == "CHANGED" and any("owner mismatch" in c for c in r[2]["changes"]), "; ".join(r[2]["changes"]))
chk("unchanged letter returns GO (747 E 180th)", r[3]["result"] == "GO", f"owner of record {r[3]['owner_of_record']}")
later = datetime.strptime(rep["run_utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc) + timedelta(hours=49)
chk("result older than 48 hours reads STALE", G.stamp(rep, later) == "STALE" and G.stamp(rep) is None)
mailed, not_gated = G.letters_from_log("2026-12-05", "2026-12-06", states={"MAILED"})
rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "inbox", "letters_log.csv"))) if r.get("date", "") in ("2026-12-05", "2026-12-06") and G.letter_state(r) == "MAILED"]
print(f"\nDec 5-6 mailed letters: {len(rows)} log rows -> {len(mailed)} Bronx lots gated; {len(not_gated)} not gated (outside the Bronx snapshot or no exact address match)")
if mailed:
    rep2 = G.gate(mailed)
    for x, l in zip(rep2["results"], mailed): print(f"  {x['result']:8} {l['letter_ref']:8} {x['address'][:40]:40} {('; '.join(x['changes']))[:150]}")
    ch = [x for x in rep2["results"] if x["result"] == "CHANGED"]
    chk("Dec 5-6 run: GO on all except provable changes (each CHANGED names its evidence)", all(x["changes"] for x in ch), f"{len(rep2['results']) - len(ch)} GO, {len(ch)} CHANGED")
for x in not_gated: print(f"  NOT GATED  {x}")
print("\nJOB 5 " + ("FAIL" if fails else "PASS") + ("" if mailed else "; Dec 5-6 run pending the letters list"))
sys.exit(1 if fails else 0)
