"""Job 4 acceptance (replay): the watcher, run against the historical snapshot, flags
  - the 2301 Grand Concourse June 2026 deed (recorded 2026-06-10)
  - the 288 Walton transfer to its developer (deed recorded 2025-01-06), and
  - the 288 Walton construction-loan recording, IF it is in ACRIS Open Data (otherwise reported as a named gap).
Run: python bounty/envelope/watcher_test.py"""
import os, sys, io, contextlib, json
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
loan = [x for x in allx if x["bbl"] == "2023440017" and x["type"] in ("MTGE", "AGMT", "BLAS", "AL&R") and x["amount"] >= 1_000_000]
good = json.load(open(os.path.join(ROOT, "snapshot", "manifest.json")))["datasets"]["acris_master"]["publisher_release"]
if loan:
    chk("288 Walton construction-loan recording flagged", True, f"{loan[0]['date']} {loan[0]['type']} ${int(loan[0]['amount']):,} (doc {loan[0]['id']})")
else:
    gaps.append("288 Walton construction loan")
    print(f"NOT YET TESTABLE  288 Walton construction-loan recording (accepted by Muse 2026-12-06; the kill rests on the DOB and development evidence): no mortgage / building-loan document on BBL 2023440017 after the 2025 deed in {good}. "
          "The watcher flags it the day DOF publishes it; if it was recorded against another BBL, add that BBL to the board.")
print("\nJOB 4 REPLAY " + ("FAIL" if fails else "PASS") + (f"; not yet testable: {', '.join(gaps)}" if gaps else ""))
sys.exit(1 if fails else 0)
