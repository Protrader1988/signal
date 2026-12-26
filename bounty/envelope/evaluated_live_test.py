#!/usr/bin/env python3
"""evaluated_live supersede handling (Dec 26, 2026): a CORRECTION / supersedes row retires the earlier rows for the same
property from the live count; nothing is deleted from evaluated.csv."""
import csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "engine"))
import evaluated_live as E

fails = 0
def chk(name, ok, detail=""):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  EL {name}" + (f": {detail}" if detail else ""))

rows = []
for ln, r in enumerate(csv.DictReader(open(E.SRC, newline="", encoding="utf-8")), 2):
    r["line"] = ln; rows.append(r)
live, sup = E.resolve(rows)
by = {r["line"]: r for r in rows}
known = {(by[l]["address"], by[l]["verdict"], by[s]["verdict"]) for l, s in sup.items()}
chk("known pairs retired (681 Tremont Ave, 2443 Poplar St: dead WORKS rows behind their DOES NOT WORK corrections)",
    ("681 Tremont Ave", "WORKS AS-OF-RIGHT", "DOES NOT WORK") in known and ("2443 Poplar St", "WORKS AS-OF-RIGHT", "DOES NOT WORK") in known,
    f"{len(sup)} rows superseded of {len(rows)}")
chk("every superseded row has a later superseding row for the same property",
    all(s > l and E.norm(by[l]["address"]) == E.norm(by[s]["address"]) and E.MARK.search(by[s]["reason"]) for l, s in sup.items()))
chk("nothing removed: live + superseded = rows in the file", len(live) + len(sup) == len(rows), f"{len(live)} + {len(sup)} = {len(rows)}")
seed = [dict(line=1, date="2026-12-20", address="1 Test St", town="Bronx", reason="first read", verdict="WATCH"),
        dict(line=2, date="2026-12-21", address="1 Test St", town="Bronx", reason="re-read, no marker", verdict="WATCH"),
        dict(line=3, date="2026-12-19", address="9 Test Ave", town="Bronx", reason="first read", verdict="WATCH"),
        dict(line=4, date="2026-12-18", address="9 Test Avenue", town="Bronx", reason="CORRECTION 2026-12-18: earlier date", verdict="DOES NOT WORK"),
        dict(line=5, date="2026-12-20", address="5 Test Rd", town="Bronx", reason="first read", verdict="WORKS AS-OF-RIGHT"),
        dict(line=6, date="2026-12-21", address="5 Test Road", town="Bronx", reason="CORRECTION 2026-12-21: not a land sale", verdict="DOES NOT WORK")]
_, s2 = E.resolve(seed)
chk("seeded: an unmarked repeat retires nothing; a correction dated before its predecessor retires nothing; a dated correction retires its predecessor",
    s2 == {5: 6}, f"got {s2}")
sys.exit(1 if fails else 0)
