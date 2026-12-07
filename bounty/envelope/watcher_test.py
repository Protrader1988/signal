"""Job 4 acceptance (replay): the watcher, run against the historical snapshot, flags
  - the 2301 Grand Concourse June 2026 deed (recorded 2026-06-10)
  - the 288 Walton transfer to its developer (deed recorded 2025-01-06), and
  - the 288 Walton construction-loan recording, IF it is in ACRIS Open Data (otherwise reported as a named gap).
Run: python bounty/envelope/watcher_test.py"""
import os, sys, io, contextlib, json
from datetime import datetime, timezone
LOG = []
_print = print
def print(*a, **k):  # noqa: A001 - mirror every line into the replay record
    LOG.append(" ".join(str(x) for x in a)); _print(*a, **k)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine")); sys.path.insert(0, os.path.join(ROOT, "snapshot"))
import watcher  # noqa: E402

def replay(a, b):
    with contextlib.redirect_stdout(io.StringIO()): return watcher.main(["--replay", a, b])

fails, gaps = [], []
def chk(n, ok, d=""):
    print(("PASS  " if ok else "FAIL  ") + n + (f"  — {d}" if d else "")); (fails.append(n) if not ok else None)

f = replay("2026-06-01", "2026-06-30")
hit = [x for x in f if x["bbl"] == "2031640031" and x["type"].startswith("DEED") and x["severity"] == "high"]
chk("2301 Grand Concourse June 2026 deed flagged", bool(hit), hit and f"{hit[0]['date']} {hit[0]['type']} {hit[0]['party1']} → {hit[0]['party2']} (doc {hit[0]['id']})")
f = replay("2025-01-01", "2025-01-31")
hit = [x for x in f if x["bbl"] == "2023440017" and x["type"] == "DEED"]
chk("288 Walton deed to WALTON STREET GC DEVELOPMENTS LLC flagged", bool(hit), hit and f"{hit[0]['date']} ${int(hit[0]['amount']):,} → {hit[0]['party2']}")
allx = replay("2025-01-02", "2099-12-31")
# the loan may be recorded against the development's other lots: 261 Grand Concourse (2023440001), 315 Grand Concourse (2023440027) (Muse 2026-12-06)
DEV = {"2023440017": "288 Walton Ave", "2023440001": "261 Grand Concourse", "2023440027": "315 Grand Concourse"}
loan = [x for x in allx if x["bbl"] in DEV and x["type"] in ("MTGE", "AGMT", "BLAS", "AL&R") and x["amount"] >= 1_000_000 and x["date"] >= "2025-01-06"]
dev_in_snapshot = sorted(b for b in DEV if any(x["bbl"] == b and x.get("kind") == "ACRIS" for x in allx))
good = json.load(open(os.path.join(ROOT, "snapshot", "manifest.json")))["datasets"]["acris_master"]["publisher_release"]
if loan:
    chk("288 Walton development construction-loan recording flagged", True, f"{DEV[loan[0]['bbl']]} {loan[0]['date']} {loan[0]['type']} ${int(loan[0]['amount']):,} (doc {loan[0]['id']})")
else:
    gaps.append("288 Walton construction loan")
    print(f"NOT YET TESTABLE  288 Walton construction-loan recording (accepted by Muse 2026-12-06; the kill rests on the DOB and development evidence): no mortgage / building-loan document of $1M+ after the 2025-01-06 deed on 288 Walton (2023440017), 261 Grand Concourse (2023440001) or 315 Grand Concourse (2023440027) in {good} (lots with ACRIS rows in the watch: {", ".join(DEV[b] for b in dev_in_snapshot) or "none"}). The $135M figure comes from trade press, never from an ACRIS recording. "
          "The watcher flags it the day DOF publishes it; if it was recorded against another BBL, add that BBL to the board.")
print("\nJOB 4 REPLAY " + ("FAIL" if fails else "PASS") + (f"; not yet testable: {', '.join(gaps)}" if gaps else ""))
rec = os.path.join(ROOT, "data", "watcher_test.md")
open(rec, "w").write(f"# Job 4 watcher replay record — {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n\n"
                     "Legs: 2301 Grand Concourse June 2026 deed · 288 Walton developer transfer · 288 Walton construction loan.\n"
                     "State of the construction-loan leg: NOT YET TESTABLE, not failed (accepted by Muse 2026-12-06): the $135M loan is sourced only from trade press, which ties it to 261 and 315 Grand Concourse; ACRIS is watched on all three lots (bounty/inbox/watch_extra.csv); "
                     "the 288 Walton kill rests on the DOB and development evidence. The leg is re-run on every ACRIS refresh.\n\n```\n" + "\n".join(LOG) + "\n```\n")
sys.exit(1 if fails else 0)
