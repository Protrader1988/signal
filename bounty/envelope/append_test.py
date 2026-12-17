#!/usr/bin/env python3
"""D-8 chunked append (inbox_append.py): a seeded batch lands exactly, and each defect is refused with the target untouched.
AP1 a complete 2-part batch appends exactly its rows (CRLF endings kept), records a named reason, writes the ledger, removes the batch
AP2 negatives, each leaving the target byte-identical: a missing part; a header that differs; a row with the wrong column count;
    a row count that differs from the manifest; a key that repeats an existing row; a target outside the allowed list
AP3 the workflow exists, runs under guard.py run inbox_append, and is a defined guard job"""
import json, os, shutil, subprocess, sys, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FAILS = 0
def ok(c, m):
    global FAILS
    print(("PASS  " if c else "FAIL  ") + m); FAILS += 0 if c else 1
H = "town,state,district,far"
def setup():
    t = tempfile.mkdtemp(prefix="apptest-")
    for x in ("inbox", "_append", "rules", "data"): os.makedirs(os.path.join(t, x))
    open(os.path.join(t, "inbox", "rules.csv"), "w", newline="").write(H + "\r\nGreenwich,CT,R-6,0.5\r\nDanbury,CT,RMF,1.0\r\n")
    json.dump({"reasons": []}, open(os.path.join(t, "rules", "input_reasons.json"), "w"))
    return t
def batch(t, name, parts, exp, target="rules.csv"):
    d = os.path.join(t, "_append", name); os.makedirs(d)
    for i, rows in enumerate(parts, 1):
        if rows is not None: open(os.path.join(d, f"part-{i:02d}.csv"), "w").write("\n".join(rows) + "\n")
    json.dump({"target": target, "rows_expected": exp, "commit_message": "rules 2026-12-16", "key": ["town", "district"],
               "parts": [f"part-{i:02d}.csv" for i in range(1, len(parts) + 1)]}, open(os.path.join(d, "manifest.json"), "w"))
def run(t, *args):
    env = dict(os.environ, INBOX_APPEND_DIR=os.path.join(t, "_append"), INBOX_APPEND_TARGET_DIR=os.path.join(t, "inbox"),
               INBOX_APPEND_REASONS=os.path.join(t, "rules", "input_reasons.json"), INBOX_APPEND_LEDGER=os.path.join(t, "data", "ledger.md"))
    env.pop("GITHUB_OUTPUT", None)
    return subprocess.run([sys.executable, os.path.join(R, "engine", "inbox_append.py"), *args], capture_output=True, text=True, env=env)
# AP1
t = setup()
batch(t, "b1", [[H, "Stamford,CT,RM-1,1.5", "Stamford,CT,R-MF,2.0"], [H, "Norwalk,CT,D,3.0"]], 3)
p = run(t)
txt = open(os.path.join(t, "inbox", "rules.csv"), newline="").read()
rs = json.load(open(os.path.join(t, "rules", "input_reasons.json")))["reasons"]
ok(p.returncode == 0 and txt == H + "\r\nGreenwich,CT,R-6,0.5\r\nDanbury,CT,RMF,1.0\r\nStamford,CT,RM-1,1.5\r\nStamford,CT,R-MF,2.0\r\nNorwalk,CT,D,3.0\r\n"
   and rs and rs[-1]["to"] == 5 and rs[-1]["input"] == "bounty/inbox/rules.csv" and not os.path.exists(os.path.join(t, "_append", "b1"))
   and "2 -> 5" in open(os.path.join(t, "data", "ledger.md")).read(),
   "AP1 a complete 2-part batch appends exactly its 3 rows (CRLF kept), records the growth as a named reason (to 5 rows), writes the ledger and removes the batch")
shutil.rmtree(t)
# AP2
cases = {"missing part": ([[H, "Stamford,CT,A,1"], None], 2), "header differs": ([["town,state,zone,far", "Stamford,CT,A,1"]], 1),
         "wrong column count": ([[H, "Stamford,CT,A"]], 1), "row count differs": ([[H, "Stamford,CT,A,1"]], 2),
         "duplicate key": ([[H, "greenwich,CT,r-6,0.9"]], 1)}
res = []
for name, (parts, exp) in cases.items():
    t = setup(); before = open(os.path.join(t, "inbox", "rules.csv"), "rb").read()
    batch(t, "bad", parts, exp); p = run(t)
    res.append((name, p.returncode != 0 and "REFUSED" in p.stdout and open(os.path.join(t, "inbox", "rules.csv"), "rb").read() == before and os.path.isdir(os.path.join(t, "_append", "bad"))))
    shutil.rmtree(t)
t = setup(); before = open(os.path.join(t, "inbox", "rules.csv"), "rb").read(); batch(t, "bad", [[H, "x,y,z,1"]], 1, target="../../secrets.csv"); p = run(t)
res.append(("target outside the allowed list", p.returncode != 0 and open(os.path.join(t, "inbox", "rules.csv"), "rb").read() == before)); shutil.rmtree(t)
ok(all(v for _, v in res), f"AP2 every seeded defect is refused with the target byte-identical and the batch kept: {', '.join(f'{n} {chr(10003) if v else chr(10007)}' for n, v in res)}")
# AP3
wf = open(os.path.join(R, "..", ".github", "workflows", "inbox-append.yml")).read()
J = json.load(open(os.path.join(R, "guard", "jobs.json")))
ok("guard.py run inbox_append -- python3 bounty/engine/inbox_append.py" in wf and "commit-ok" in wf and "inbox_append" in J and J["inbox_append"].get("commit_blocking"),
   "AP3 the inbox-append workflow runs the route under the guard (byte-identical rollback on failure) and commits only after commit-ok")
print(f"APPEND TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}"); sys.exit(1 if FAILS else 0)
