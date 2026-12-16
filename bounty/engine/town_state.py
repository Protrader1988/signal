#!/usr/bin/env python3
"""A town's built state, read from the repo itself (Dec 16). town_scope_draft.json must agree with this; scope_test.py checks it.
RELEASED              briefs built and released by Nikko (town_release.json)
BUILT-HELD            briefs built, HELD for Muse's verification and Nikko's release
BUILT-HELD-0-BRIEFS   town built; no parcel qualifies (reason in the entry)
GEOGRAPHY-MISSING     zoning verified, no zoning geography to standard; not built (gap in the entry)
UNBUILT               no rules and no briefs"""
import csv, glob, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOWNS = os.path.join(ROOT, "rules", "expansion", "towns")
SLUG = {"Port Chester (village)": "port-chester"}

def slug(name):
    return SLUG.get(name, name.lower().replace(" ", "-"))

def rules_path(s):
    if s == "yonkers": return "bounty/rules/yonkers_draft.json"
    for suf in ("_pack.json", "_rules.json"):
        if os.path.exists(os.path.join(TOWNS, s + suf)): return f"bounty/rules/expansion/towns/{s}{suf}"
    return None

def state(name):
    s = slug(name)
    rel = json.load(open(os.path.join(TOWNS, "town_release.json"))).get(s, {})
    fp = os.path.join(ROOT, "data", f"town_finder_{s}.csv")
    n = sum(1 for _ in csv.DictReader(open(fp))) if os.path.exists(fp) else None
    nb = len(glob.glob(os.path.join(ROOT, "data", "town_briefs", s, "*.md")))
    sc = rel.get("schema_conversion", {})
    released = (sc.get("released") and {"by": sc.get("released_by"), "date": sc.get("released_date")}) or (rel.get("released") and not sc and {"by": rel.get("by"), "date": rel.get("date")}) or None
    if n is None:
        st = "GEOGRAPHY-MISSING" if glob.glob(os.path.join(ROOT, "inbox", f"{s}-fetch-pack-*")) else "UNBUILT"
    elif released: st = "RELEASED"
    elif n == 0: st = "BUILT-HELD-0-BRIEFS"
    else: st = "BUILT-HELD"
    return {"slug": s, "state": st, "rules": rules_path(s), "briefs": nb if n is not None else 0, "finder_rows": n or 0, "released": released}
