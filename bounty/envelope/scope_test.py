#!/usr/bin/env python3
"""town_scope_draft.json must state each town's real built state (Muse's Dec 15 expansion watch found it stale).
SC1 every town entry's state, rules path, brief count and release agree with the repo (engine/town_state.py).
SC2 every town with a rules file or a finder file in the repo has a scope entry.
SC3 no entry calls a town UNBUILT or 'not yet read' when its rules or briefs exist; every GEOGRAPHY-MISSING entry names the gap and a route.
SC4 negative: a seeded stale entry (Montclair marked UNBUILT) is caught."""
import copy, glob, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(R, "engine"))
import town_state as TS
FAILS = 0
def ok(c, m):
    global FAILS
    print(("PASS  " if c else "FAIL  ") + m); FAILS += 0 if c else 1
D = json.load(open(os.path.join(R, "rules", "expansion", "town_scope_draft.json")))
def check(d):
    bad = []
    for g in d["sequence"]:
        for t in g["towns"]:
            s = TS.state(t["town"])
            for k in ("state", "slug", "briefs", "released"):
                if t.get(k) != s[k]: bad.append(f"{t['town']}: {k} {t.get(k)!r} != repo {s[k]!r}")
            if t.get("pack") != s["rules"]: bad.append(f"{t['town']}: pack {t.get('pack')!r} != repo {s['rules']!r}")
            z = t.get("zoning", "")
            if (s["rules"] or s["finder_rows"]) and ("UNBUILT: own code" in z or "not yet built" in z): bad.append(f"{t['town']}: zoning text stale ({z[:50]})")
            if s["state"] == "GEOGRAPHY-MISSING" and not ("NOT BUILT" in z and "Route:" in z): bad.append(f"{t['town']}: gap or route not named")
    return bad
bad = check(D)
ok(not bad, f"SC1/SC3 all {sum(len(g['towns']) for g in D['sequence'])} scope entries agree with the repo (state, rules path, briefs, release; no stale 'UNBUILT'; gaps carry routes): {bad[:4] or 'none'}")
have = {t["slug"] for g in D["sequence"] for t in g["towns"]}
repo = {os.path.basename(p)[:-11] for p in glob.glob(os.path.join(R, "rules", "expansion", "towns", "*_rules.json"))} | \
       {os.path.basename(p)[12:-4] for p in glob.glob(os.path.join(R, "data", "town_finder_*.csv"))}
ok(repo <= have, f"SC2 every town with rules or briefs in the repo ({len(repo)}) has a scope entry; missing: {sorted(repo - have) or 'none'}")
S = copy.deepcopy(D)
for g in S["sequence"]:
    for t in g["towns"]:
        if t["town"] == "Montclair": t.update(state="UNBUILT", zoning="UNBUILT: own code not yet read district by district")
ok(any("Montclair" in b for b in check(S)), "SC4 negative: a seeded stale entry (Montclair marked UNBUILT, as the Dec 15 watch found it) is caught")
print(f"SCOPE TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
