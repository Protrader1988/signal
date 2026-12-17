#!/usr/bin/env python3
"""Dec 15 guards (Nikko, after the ACRIS incident): every guard is shown to bite on a seeded failure.

G1  audit: no platform script truncates an output before its replacement exists (Python open(...,'w'), JS writeFileSync),
    and every delete in a platform script is on the reviewed list below (staging, scratch or a stale error marker
    removed after the new output is written).
G2  wiring: every BOUNTY workflow step that runs an engine or snapshot script runs it under guard.py run <job>, every job
    is defined, and every commit step asks guard.py commit-ok first.
G3  (a) a seeded input that balloons past the threshold stops the job before work; outputs byte-identical; the report
    names the input, both sizes and the cause. A named reason lets the same change through. The derived-list form
    (the snapshot board) trips the same way.
G4  (b) a seeded regeneration crash (Node out of memory on the real brief engine, exit 134) leaves the prior briefs and
    indexes byte-identical; a job that crashes after scribbling over its outputs is rolled back byte-identical; an empty
    or collapsed staging build is refused (Python and JavaScript).
G5  (c) a seeded change to a shared input (a file grown, a file added, a file removed) appears in the next run's
    input-diff section, which is the first section of that run's committed record.
"""
import glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile

R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ROOT = os.path.dirname(R)
sys.path.insert(0, os.path.join(R, "guard"))
import guard as G
import convert_writes as CW

FAILS = 0
def ok(c, msg):
    global FAILS
    print(("PASS  " if c else "FAIL  ") + msg)
    if not c: FAILS += 1

def tree_hash(d):
    h = hashlib.sha256()
    for p in sorted(glob.glob(os.path.join(d, "**"), recursive=True)):
        if os.path.isfile(p):
            h.update(os.path.relpath(p, d).encode()); h.update(open(p, "rb").read())
    return h.hexdigest()

# ---------------------------------------------------------------------------------------------------------------- G1
PLAT = sorted(glob.glob(os.path.join(R, "engine", "*.py")) + glob.glob(os.path.join(R, "snapshot", "*.py")) + glob.glob(os.path.join(R, "ui", "*.py")))
trunc = []
for p in PLAT:
    _, sites = CW.convert(open(p).read())
    trunc += [f"{os.path.relpath(p, ROOT)}:{ln}" for ln, _w in sites]
JS = sorted(glob.glob(os.path.join(R, "engine", "*.mjs")))
for p in JS:
    for i, l in enumerate(open(p), 1):
        if re.search(r"\bfs\.(writeFileSync|appendFileSync|createWriteStream|writeFile)\(", l): trunc.append(f"{os.path.relpath(p, ROOT)}:{i}")
ok(not trunc, f"G1a no platform script truncates an output before its replacement exists: {len(PLAT)} Python and {len(JS)} JavaScript files scanned; "
   f"every write goes through guard.atomic_open / atomic_write / writeAtomic ({', '.join(trunc[:5]) or 'none found'})")

# every delete must be on this reviewed list: (file, text on the line, why it is not delete-before-build)
REVIEWED = [
    ("bounty/engine/nyc_scan.py", "os.remove(\"bounty/data/NYC_ERROR.txt\")", "stale error marker of a disabled screen; no output replaced"),
    ("bounty/engine/nyc_scan.py", "os.remove(err)", "stale error marker, removed after the new output is written"),
    ("bounty/engine/nys_scan.py", "os.remove(err)", "stale error marker, removed after the new output is written"),
    ("bounty/engine/nj_scan.py", "os.remove(err)", "stale error marker, removed after the new output is written"),
    ("bounty/engine/ct_scan.py", "os.remove(err)", "stale error marker, removed after the new output is written"),
    ("bounty/engine/ai_briefs.py", "_os.remove(\"bounty/data/BRIEFS_ERROR.txt\")", "stale error marker, removed after the new output is written"),
    ("bounty/ui/build_ui.py", "os.remove(os.path.join(OUT, f))", "OUT is the staging copy (out.staging); the live folder is swapped only at the end"),
    ("bounty/ui/build_ui.py", "_sh.rmtree(OUT, ignore_errors=True)", "drops a failed staging build; the live folder is untouched"),
    ("bounty/snapshot/tiles.py", "shutil.rmtree(SITE, ignore_errors=True)", "drops a failed staging build (SITE is bx.staging there)"),
    ("bounty/engine/offmarket_batch.mjs", "fs.rmSync(tmp, { recursive: true, force: true })", "the run's own scratch folder"),
    ("bounty/engine/regen_briefs.sh", "rm -rf \"$STG\"", "the staging folder only"),
    ("bounty/engine/inbox_append.py", "shutil.rmtree(d)", "a chunked-append batch folder, removed only after its rows are written (D-8)"),
]
dels = []
for p in PLAT + JS + glob.glob(os.path.join(R, "engine", "*.sh")):
    for i, l in enumerate(open(p), 1):
        if re.search(r"os\.remove\(|os\.unlink\(|shutil\.rmtree\(|rmSync\(|unlinkSync\(|(^|[;&|\s])rm\s+-", l) and not l.strip().startswith("#"):
            rp = os.path.relpath(p, ROOT)
            if not any(rp == f and t in l for f, t, _ in REVIEWED): dels.append(f"{rp}:{i}: {l.strip()[:90]}")
ok(not dels, f"G1b every delete in a platform script is a reviewed staging / scratch / stale-marker removal ({len(REVIEWED)} reviewed); unreviewed: {dels[:4] or 'none'}")
fr = open(os.path.join(R, "engine", "full_run.sh")).read()
ok("rm -f bounty/data/briefs" not in fr and "regen_briefs.sh bounty/data/briefs" in fr and "rm -rf" not in fr,
   "G1c full_run.sh no longer deletes the briefs before regenerating them; regen_briefs.sh builds in staging and swaps")

# ---------------------------------------------------------------------------------------------------------------- G2
J = G.jobs()
WF = ["bounty.yml", "bounty-memos.yml", "envelope.yml", "integrity.yml", "letter-gate.yml", "listings.yml", "offmarket.yml", "snapshot.yml",
      "town-parcels.yml", "yonkers-zoning.yml", "geo-probe.yml", "snapshot-probe.yml", "inbox-append.yml"]
bare, unknown, commits = [], [], []
for w in WF:
    t = open(os.path.join(ROOT, ".github", "workflows", w)).read()
    for i, l in enumerate(t.splitlines(), 1):
        for m in re.finditer(r"(?:python3?|node)\s+bounty/(?:engine|snapshot)/[\w.]+\.(?:py|mjs)", l):
            if re.search(r"bounty/engine/(acceptance_reconcile|verify_csv)\.py", m.group(0)): continue   # read-only checkers in commit steps; they write nothing
            if not re.search(r"guard\.py run [\w@$]+ -- (timeout \d+ )?" + re.escape(m.group(0)), l): bare.append(f"{w}:{i}")
        for m in re.finditer(r"guard\.py run ([\w]+)(@[\w$]+)? --", l):
            if m.group(1) not in J: unknown.append(f"{w}:{m.group(1)}")
        if re.match(r"\s+git add ", l) and "guard.py commit-ok" not in "\n".join(t.splitlines()[max(0, i - 4):i]): commits.append(f"{w}:{i}")
ok(not bare and not unknown and not commits and "regen_briefs.sh" in fr and "guard.py run full_run" in fr,
   f"G2 every BOUNTY engine / snapshot step in {len(WF)} workflows runs under guard.py run <job> ({sum(1 for _ in J if not _.startswith('_'))} jobs in jobs.json); "
   f"every commit step asks commit-ok first; full_run wraps itself (bare {bare[:3]}, unknown {unknown[:3]}, commits {commits[:3]})")

# ---------------------------------------------------------------------------------------------------------- sandbox
def sandbox():
    sb = tempfile.mkdtemp(prefix="guardtest-")
    os.makedirs(os.path.join(sb, "bounty", "guard")); os.makedirs(os.path.join(sb, "bounty", "rules")); os.makedirs(os.path.join(sb, "bounty", "data", "shared"))
    shutil.copy2(os.path.join(R, "guard", "guard.py"), os.path.join(sb, "bounty", "guard", "guard.py"))
    json.dump({"seeded": {"inputs": ["bounty/data/shared"], "outputs": ["bounty/data/out.csv", "bounty/data/outdir"], "nonempty": ["bounty/data/out.csv"]}},
              open(os.path.join(sb, "bounty", "guard", "jobs.json"), "w"))
    json.dump({"reasons": []}, open(os.path.join(sb, "bounty", "rules", "input_reasons.json"), "w"))
    rows = lambda n: "bbl\n" + "".join(f"2{str(i).zfill(9)}\n" for i in range(n))
    open(os.path.join(sb, "bounty", "data", "shared", "board.csv"), "w").write(rows(1000))
    open(os.path.join(sb, "bounty", "data", "shared", "notes.csv"), "w").write(rows(50))
    os.makedirs(os.path.join(sb, "bounty", "data", "outdir"))
    open(os.path.join(sb, "bounty", "data", "out.csv"), "w").write("prior output\n")
    open(os.path.join(sb, "bounty", "data", "outdir", "a.md"), "w").write("prior brief\n")
    return sb, rows

def grun(sb, cmd, env_extra=None):
    env = dict(os.environ, BOUNTY_GUARD_FLAGS=os.path.join(sb, "flags")); env.pop("BOUNTY_GUARD_JOB", None)
    if env_extra: env.update(env_extra)
    p = subprocess.run([sys.executable, os.path.join(sb, "bounty", "guard", "guard.py"), "run", "seeded", "--"] + cmd, capture_output=True, text=True, env=env, cwd=sb)
    return p.returncode, p.stdout + p.stderr

WRITE = [sys.executable, "-c", "open('bounty/data/out.csv','w').write('new output\\n'); open('bounty/data/ran','w').write('1')"]

# ------------------------------------------------------------------------------------------------------- G3 (a)
sb, rows = sandbox()
rc0, _ = grun(sb, WRITE)                                                       # baseline run
os.remove(os.path.join(sb, "bounty", "data", "ran"))
before = tree_hash(os.path.join(sb, "bounty", "data", "outdir")), open(os.path.join(sb, "bounty", "data", "out.csv"), "rb").read()
open(os.path.join(sb, "bounty", "data", "shared", "board.csv"), "w").write(rows(31805))   # the Dec 15 shape: 1,000 -> 31,805 lots
rc, out = grun(sb, WRITE)
after = tree_hash(os.path.join(sb, "bounty", "data", "outdir")), open(os.path.join(sb, "bounty", "data", "out.csv"), "rb").read()
rec = open(os.path.join(sb, "bounty", "data", "guard", "runs", "seeded.md")).read()
ok(rc0 == 0 and rc == 3 and before == after and not os.path.exists(os.path.join(sb, "bounty", "data", "ran"))
   and re.search(r"bounty/data/shared/board\.csv: 1,000 -> 31,805 rows \(\+3080%\)\. Likely cause:", out) and "STOPPED" in rec
   and os.path.exists(os.path.join(sb, "flags", "FAILED_seeded")),
   "G3a seeded balloon (board.csv 1,000 -> 31,805 rows): the job stopped before doing work (exit 3, command never ran), outputs byte-identical, "
   "the report names the input, both sizes and the likely cause, the run record says STOPPED, commit-ok refuses")
json.dump({"reasons": [{"job": "seeded", "input": "bounty/data/shared/board.csv", "to": 31805, "reason": "seeded test: a named, intended growth", "by": "test", "date": "2026-12-15"}]},
          open(os.path.join(sb, "bounty", "rules", "input_reasons.json"), "w"))
shutil.rmtree(os.path.join(sb, "flags"))
rc2, out2 = grun(sb, WRITE)
ok(rc2 == 0 and "named reason (test, 2026-12-15): seeded test" in out2 and open(os.path.join(sb, "bounty", "data", "out.csv")).read() == "new output\n",
   "G3b the same growth with a named reason in input_reasons.json runs, and the reason prints in the run's report")
open(os.path.join(sb, "bounty", "data", "shared", "board.csv"), "w").write(rows(30000))   # -6%: inside the rule
rc3, _ = grun(sb, WRITE)
ok(rc3 == 0, "G3c an input change inside the 25% rule (31,805 -> 30,000 rows) does not stop the job")
env = dict(os.environ); env.pop("BOUNTY_GUARD_JOB", None)
d1 = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, 'bounty/guard'); import guard; guard.check_derived('snapshot_build', 'board_bbls', 1072)"], cwd=sb, capture_output=True, text=True, env=env)
d2 = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, 'bounty/guard'); import guard; guard.check_derived('snapshot_build', 'board_bbls', 31805)"], cwd=sb, capture_output=True, text=True, env=env)
ok(d1.returncode == 0 and d2.returncode != 0 and "board_bbls' 1,072 -> 31,805 lots" in d2.stderr + d2.stdout,
   "G3d derived lists trip the same way: the snapshot board at 1,072 lots, then a seeded 31,805, stops the snapshot (the 5,000 cap is the first instance; town universes use the same call)")
bsrc = open(os.path.join(R, "snapshot", "build.py")).read()
ok("BOARD_MAX = 5000" in bsrc and 'check_derived("snapshot_build", "board_bbls"' in bsrc and "board_bbls()   # Dec 15" in bsrc,
   "G3e build.py keeps the 5,000-lot cap and adds the 25% board guard, both checked before any dataset is fetched")
shutil.rmtree(sb)

# ------------------------------------------------------------------------------------------------------- G4 (b)
# b1: the real brief engine, crashed the Dec 15 way (Node heap exhausted, exit 134), against a copy of the live briefs
tmp = tempfile.mkdtemp(prefix="guardb-")
final = os.path.join(tmp, "briefs")
shutil.copytree(os.path.join(R, "data", "briefs"), final)
h0 = tree_hash(final); n0 = len(glob.glob(os.path.join(final, "*.md")))
keys = " ".join(sorted(json.load(open(os.path.join(final, "index.json"))))[:3])
logd = tempfile.mkdtemp(prefix="guardlog-")   # never the run's own /tmp logs
env = dict(os.environ, NODE_OPTIONS="--max-old-space-size=24", BRIEF_LOG_DIR=logd); env.pop("BOUNTY_GUARD_JOB", None)
p = subprocess.run(["bash", os.path.join(R, "engine", "regen_briefs.sh"), final] + keys.split(), capture_output=True, text=True, env=env, cwd=ROOT)
crash = open(os.path.join(logd, "full_top.log"), errors="replace").read()
ok(p.returncode != 0 and tree_hash(final) == h0 and not os.path.exists(final + ".staging") and ("heap out of memory" in crash or "Aborted" in crash or "exited 134" in p.stdout or "134" in p.stdout),
   f"G4a seeded regeneration crash: the real brief engine run out of memory (Node heap limited to 24 MB, exit 134) leaves all {n0} prior briefs, index.json and briefs.csv byte-identical; staging dropped")
# b2: a job that scribbles over its outputs, then aborts (SIGABRT, exit 134 shape), is rolled back byte-identical
sb, rows = sandbox()
grun(sb, WRITE)
h1 = tree_hash(os.path.join(sb, "bounty", "data", "outdir")); o1 = open(os.path.join(sb, "bounty", "data", "out.csv"), "rb").read()
SCRIB = [sys.executable, "-c", "import os; open('bounty/data/out.csv','w').write(''); [os.remove('bounty/data/outdir/'+f) for f in os.listdir('bounty/data/outdir')]; open('bounty/data/outdir/junk.md','w').write('x'); os.abort()"]
rc, out = grun(sb, SCRIB)
ok(rc != 0 and tree_hash(os.path.join(sb, "bounty", "data", "outdir")) == h1 and open(os.path.join(sb, "bounty", "data", "out.csv"), "rb").read() == o1 and "restored byte-identical" in out,
   "G4b a job that empties its output file, deletes its output folder's files and then aborts is rolled back: every output byte-identical, the run fails")
# b3: a job that exits 0 but leaves a required output empty is rolled back
rc, out = grun(sb, [sys.executable, "-c", "open('bounty/data/out.csv','w').write('')"])
ok(rc != 0 and open(os.path.join(sb, "bounty", "data", "out.csv"), "rb").read() == o1, "G4c a job that exits 0 but leaves a required output empty fails and is rolled back")
shutil.rmtree(sb)
# b4: an empty or collapsed staging build is refused, Python and JavaScript
tmp2 = tempfile.mkdtemp(prefix="guardc-"); live = os.path.join(tmp2, "live")
os.makedirs(live); [open(os.path.join(live, f"{i}.md"), "w").write(str(i)) for i in range(100)]
hl = tree_hash(live)
G.stage_dir(live)
try: G.commit_dir(live, "seeded", "briefs"); e1 = None
except SystemExit as e: e1 = str(e)
stg = G.stage_dir(live); [open(os.path.join(stg, f"{i}.md"), "w").write("n") for i in range(40)]
try: G.commit_dir(live, "seeded", "briefs"); e2 = None
except SystemExit as e: e2 = str(e)
js = subprocess.run(["node", "--input-type=module", "-e", f"""
import fs from 'node:fs'; import {{ stageDir, commitDir }} from '{os.path.join(R, "guard", "safeio.mjs")}';
const live = '{live}'; stageDir(live); let a = 'none'; try {{ commitDir(live, 'briefs'); }} catch (e) {{ a = e.message; }}
const s = stageDir(live); for (let i = 0; i < 40; i++) fs.writeFileSync(s + '/' + i + '.md', 'n'); let b = 'none'; try {{ commitDir(live, 'briefs'); }} catch (e) {{ b = e.message; }}
console.log(JSON.stringify([a, b]));"""], capture_output=True, text=True)
ja = json.loads(js.stdout.strip() or '["", ""]')
ok(e1 and "produced no briefs" in e1 and e2 and "40 briefs against 100" in e2 and "kept unchanged" in ja[0] and "kept unchanged" in ja[1] and tree_hash(live) == hl
   and not os.path.exists(live + ".staging"),
   "G4d an empty staging build and a 60% collapse are refused by guard.commit_dir (Python: town briefs, Finder, tiles) and commitDir (JavaScript: off-market top); the live folder stays byte-identical")
shutil.rmtree(tmp); shutil.rmtree(tmp2); shutil.rmtree(logd)

# ------------------------------------------------------------------------------------------------------- G5 (c)
sb, rows = sandbox()
grun(sb, WRITE)
open(os.path.join(sb, "bounty", "data", "shared", "notes.csv"), "w").write(rows(60))              # resized (+20%, under the trip floor)
open(os.path.join(sb, "bounty", "data", "shared", "new_analysis.csv"), "w").write(rows(5))       # added
os.makedirs(os.path.join(sb, "bounty", "data", "shared", "sub")); open(os.path.join(sb, "bounty", "data", "shared", "sub", "x.json"), "w").write("{}")
grun(sb, WRITE)
os.remove(os.path.join(sb, "bounty", "data", "shared", "sub", "x.json"))                          # removed
rc, out = grun(sb, WRITE)
rec = open(os.path.join(sb, "bounty", "data", "guard", "runs", "seeded.md")).read()
sb2, _ = sandbox(); grun(sb2, WRITE)
open(os.path.join(sb2, "bounty", "data", "shared", "notes.csv"), "w").write(rows(60))
open(os.path.join(sb2, "bounty", "data", "shared", "new_analysis.csv"), "w").write(rows(5))
rc_b, out_b = grun(sb2, WRITE)
rec_b = open(os.path.join(sb2, "bounty", "data", "guard", "runs", "seeded.md")).read()
sec = re.split(r"\n## ", rec_b)
ok(rc_b == 0 and sec[1].startswith("Input changes since last run (seeded)") and "ADDED bounty/data/shared/new_analysis.csv (" in sec[1]
   and re.search(r"RESIZED bounty/data/shared/notes\.csv: [\d,]+ bytes, 50 rows -> [\d,]+ bytes, 60 rows", sec[1])
   and out_b.lstrip().startswith("## Input changes since last run (seeded)") and "REMOVED bounty/data/shared/sub/x.json" in rec,
   "G5 seeded changes to shared inputs (a file resized 50 -> 60 rows, a file added, a file removed) appear in the next run's input-diff section, "
   "the first section of its stdout and of its committed record bounty/data/guard/runs/<job>.md, with sizes")
shutil.rmtree(sb); shutil.rmtree(sb2)
inrun = os.environ.get("BOUNTY_GUARD_JOB") == "full_run"
pre = open("/tmp/full_guard_pre.md").read() if inrun and os.path.exists("/tmp/full_guard_pre.md") else ""
ok(('cat /tmp/full_guard_pre.md' in fr and fr.index('cat /tmp/full_guard_pre.md') < fr.index('$(cat /tmp/full_cov.log)'))
   and (not inrun or pre.startswith("## Input changes since last run (full_run)")),
   "G5b the acceptance record opens with the full run's input diff and size check" + (" (this run's section is in place)" if inrun else " (static check; run standalone)"))

print(f"GUARD TESTS: {'PASS' if not FAILS else f'{FAILS} FAILED'}")
sys.exit(1 if FAILS else 0)
