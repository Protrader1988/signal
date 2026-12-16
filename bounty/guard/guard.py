#!/usr/bin/env python3
"""BOUNTY run guards (Nikko, 2026-12-15, after the Dec 15 ACRIS incident). Three structural rules, fail closed:

1. Input-size guard: every job measures each shared input it reads (rows, files, lots, keys) on every run. An input that
   grows or shrinks by more than 25% against the job's previous successful run, without a named reason in
   bounty/rules/input_reasons.json, stops the job before it does any work: nothing is written and the report names the
   input, the two sizes and the likely cause. Changes under MIN_ABS units are below the rule (a 4-row file gaining a row
   is not an incident); the floor is printed in every report.
2. Replace, never delete-then-regenerate: `run` backs up every declared output before the job starts. If the job exits
   non-zero, or a declared output comes back missing, empty or more than 25% smaller, every output is put back
   byte-identical and the run fails. Scripts that rebuild a folder build into a staging folder and swap (swap_dir).
3. Pre-run input diff: the first section of every run is what changed in the job's inputs since its last run (files added,
   removed, or resized by more than DIFF_PCT), written to bounty/data/guard/runs/<job>.md and committed with the run.

CLI:  guard.py run <job> -- <command ...>     preflight, run, verify, roll back on failure
      guard.py preflight <job>                 the diff + size check alone (exit 3 on a trip, writes nothing)
"""
import fnmatch, glob, gzip, hashlib, json, os, shutil, subprocess, sys, tempfile, time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
JOBS = os.path.join(ROOT, "bounty", "guard", "jobs.json")
REASONS = os.path.join(ROOT, "bounty", "rules", "input_reasons.json")
STATE_DIR = os.path.join(ROOT, "bounty", "data", "guard", "state")
RUNS_DIR = os.path.join(ROOT, "bounty", "data", "guard", "runs")
FLAG_DIR = os.environ.get("BOUNTY_GUARD_FLAGS", os.path.join(tempfile.gettempdir(), "bounty_guard"))
PCT, MIN_ABS, DIFF_PCT = 0.25, 20, 0.01
TABULAR = (".csv", ".psv", ".tsv", ".csv.gz", ".psv.gz", ".tsv.gz")
SKIP = ("__pycache__", ".git", ".staging", ".prev")


class Trip(SystemExit):
    pass


def rel(p):
    return os.path.relpath(p, ROOT)


def jobs():
    return json.load(open(JOBS))


def jobdef(job):
    """A job's definition; town_parcels@yonkers is town_parcels with {arg} = yonkers."""
    base, _, arg = job.partition("@")
    d = json.loads(json.dumps(jobs()[base]).replace("{arg}", arg))
    return d


def files_of(spec):
    """Expand one declared input (a file, a folder or a glob) to the files it covers."""
    p = os.path.join(ROOT, spec)
    if os.path.isdir(p):
        out = []
        for d, ds, fs in os.walk(p):
            ds[:] = [x for x in ds if not any(s in x for s in SKIP)]
            out += [os.path.join(d, f) for f in fs]
        return sorted(out)
    return sorted(x for x in glob.glob(p) if os.path.isfile(x))


def count(path, prev=None):
    """(unit, n) for one file: data rows for tables, top-level keys for JSON under 5 MB, bytes otherwise.
    A file whose byte size is unchanged keeps its previous count (no re-read)."""
    b = os.path.getsize(path)
    if prev and prev.get("bytes") == b and "n" in prev:
        return prev["unit"], prev["n"], b
    low = path.lower()
    if low.endswith(TABULAR):
        op = gzip.open if low.endswith(".gz") else open
        with op(path, "rb") as fh:
            n = sum(1 for _ in fh)
        return "rows", max(n - 1, 0), b
    if low.endswith(".json") and b < 5_000_000:
        try:
            j = json.load(open(path))
            return "keys", len(j) if isinstance(j, (list, dict)) else 1, b
        except Exception:
            pass
    return "bytes", b, b


def measure(job):
    """Every declared input: the whole (files in it) and each tabular/JSON file inside it."""
    J = jobdef(job)
    st = load_state(job)
    pf = st.get("files", {})
    inputs, files = {}, {}
    for spec in J.get("inputs", []):
        fs = files_of(spec)
        p = os.path.join(ROOT, spec)
        if os.path.isdir(p) or any(c in spec for c in "*?["):
            inputs[spec] = {"unit": "files", "n": len(fs)}
        for f in fs:
            u, n, b = count(f, pf.get(rel(f)))
            files[rel(f)] = {"unit": u, "n": n, "bytes": b}
            if u != "bytes":
                inputs[rel(f)] = {"unit": u, "n": n}
        if not fs and not (os.path.isdir(p) or any(c in spec for c in "*?[")):
            inputs[spec] = {"unit": "missing", "n": 0}
    return inputs, files


def load_state(job):
    p = os.path.join(STATE_DIR, f"{job}.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def reasons():
    try:
        return json.load(open(REASONS)).get("reasons", [])
    except FileNotFoundError:
        return []


def named_reason(job, inp, new):
    for r in reasons():
        if r.get("job") in (job, "*") and fnmatch.fnmatch(inp, r.get("input", "")) and int(r.get("to", -1)) == int(new):
            return r
    return None


def tripped(prev, new):
    d = abs(new - prev)
    return d >= MIN_ABS and (prev == 0 or d / prev > PCT)


def git_cause(path, since):
    if not since:
        return ""
    try:
        o = subprocess.run(["git", "-C", ROOT, "log", "--format=%h %ad %s", "--date=short", f"{since}..HEAD", "--", path],
                           capture_output=True, text=True, timeout=30).stdout.strip().splitlines()
        return "; ".join(o[:3])
    except Exception:
        return ""


def diff_section(job, files, st):
    prev = st.get("files", {})
    when = st.get("run_utc", "no previous run")
    add = sorted(set(files) - set(prev)); rem = sorted(set(prev) - set(files))
    rs = sorted(f for f in set(files) & set(prev) if prev[f]["bytes"] != files[f]["bytes"] and
                abs(files[f]["bytes"] - prev[f]["bytes"]) > DIFF_PCT * max(prev[f]["bytes"], 1))
    L = [f"## Input changes since last run ({job})", "",
         f"Last run: {when} at code {st.get('code', 'n/a')}. Inputs watched: {len(files)} files under {', '.join(jobdef(job).get('inputs', [])) or 'none (network sources only)'}.",
         f"Threshold for a resize line: more than {DIFF_PCT:.0%} in bytes.", ""]
    if not st:
        L.append(f"- Baseline: first guarded run; {len(files)} input files recorded.")
    sz = lambda f, d: f"{d[f]['bytes']:,} bytes" + (f", {d[f]['n']:,} {d[f]['unit']}" if d[f]["unit"] != "bytes" else "")
    L += [f"- ADDED {f} ({sz(f, files)})" for f in add]
    L += [f"- REMOVED {f} (was {sz(f, prev)})" for f in rem]
    L += [f"- RESIZED {f}: {sz(f, prev)} -> {sz(f, files)}" for f in rs]
    if st and not (add or rem or rs):
        L.append("- No input file added, removed or resized.")
    return L


def preflight(job, write=True):
    """Returns (ok, report_lines, inputs, files). Never writes anything into the job's outputs."""
    st = load_state(job)
    inputs, files = measure(job)
    L = diff_section(job, files, st)
    trips, named = [], []
    pin = st.get("inputs", {})
    for k, v in sorted(inputs.items()):
        if k in pin and pin[k]["unit"] == v["unit"] and v["n"] > pin[k]["n"] and any(fnmatch.fnmatch(k, a) for a in jobdef(job).get("append_only", [])):
            named.append(f"- {k}: {pin[k]['n']:,} -> {v['n']:,} {v['unit']}; append-only log (growth expected; a shrink still stops the job)")
            continue
        if k in pin and pin[k]["unit"] == v["unit"] and tripped(pin[k]["n"], v["n"]):
            r = named_reason(job, k, v["n"])
            if r:
                named.append(f"- {k}: {pin[k]['n']:,} -> {v['n']:,} {v['unit']}; named reason ({r.get('by', '?')}, {r.get('date', '?')}): {r['reason']}")
                continue
            cause = git_cause(k, st.get("code"))
            if v["unit"] == "files":
                was = {f for f in st.get("files", {}) if f.startswith(k.rstrip("/*"))}; now = {f for f in files if f.startswith(k.rstrip("/*"))}
                cause = (f"added {len(now - was)} ({', '.join(sorted(now - was)[:3])}), removed {len(was - now)} ({', '.join(sorted(was - now)[:3])})"
                         + (f"; commits: {cause}" if cause else ""))
            trips.append(f"- {k}: {pin[k]['n']:,} -> {v['n']:,} {v['unit']} ({(v['n'] - pin[k]['n']) / max(pin[k]['n'], 1):+.0%}). "
                         f"Likely cause: {cause or 'changed outside git since the last run (a fetch or a derived file)'}")
    L += ["", f"## Input-size guard ({job})", "",
          f"Rule: an input that grows or shrinks by more than {PCT:.0%} against the last successful run (and by at least {MIN_ABS} units) stops the job unless bounty/rules/input_reasons.json names a reason.", ""]
    L += named
    if trips:
        L += ["STOPPED: the job did no work and wrote nothing."] + trips
    else:
        L.append(f"PASS: {len(inputs)} inputs within the rule" + (" (baseline run)" if not pin else ""))
    return (not trips), L, inputs, files


def save_state(job, inputs, files, derived=None):
    os.makedirs(STATE_DIR, exist_ok=True)
    st = load_state(job)
    code = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    st.update(run_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), code=code, inputs=inputs, files=files)
    pend = os.path.join(FLAG_DIR, f"derived_{job}.json")
    if os.path.exists(pend):
        st.setdefault("derived", {}).update(json.load(open(pend))); os.remove(pend)
    if derived:
        st.setdefault("derived", {}).update(derived)
    atomic_write(os.path.join(STATE_DIR, f"{job}.json"), json.dumps(st, indent=1, sort_keys=True) + "\n")


def check_derived(job, name, n, unit="lots"):
    """In-script guard for a derived list (the snapshot board, a town universe). Trips like an input. Under `run` the new
    value is recorded only if the whole job succeeds; run alone it is recorded at once."""
    st = load_state(job)
    prev = st.get("derived", {}).get(name)
    if prev is not None and tripped(prev, n):
        r = named_reason(job, name, n)
        if not r:
            raise Trip(f"INPUT-SIZE GUARD STOPPED {job}: derived input '{name}' {prev:,} -> {n:,} {unit} "
                       f"({(n - prev) / max(prev, 1):+.0%}) against the last successful run, no named reason in "
                       f"bounty/rules/input_reasons.json. Nothing written.")
        print(f"input-size guard: {name} {prev:,} -> {n:,} {unit}; named reason: {r['reason']}")
    if os.environ.get("BOUNTY_GUARD_JOB") == job:
        os.makedirs(FLAG_DIR, exist_ok=True)
        p = os.path.join(FLAG_DIR, f"derived_{job}.json")
        d = json.load(open(p)) if os.path.exists(p) else {}
        d[name] = n; atomic_write(p, json.dumps(d))
    else:
        os.makedirs(STATE_DIR, exist_ok=True)
        st.setdefault("derived", {})[name] = n
        atomic_write(os.path.join(STATE_DIR, f"{job}.json"), json.dumps(st, indent=1, sort_keys=True) + "\n")


# ---- atomic replacement -------------------------------------------------------------------------------------------
def atomic_write(path, data, mode="w"):
    d = os.path.dirname(os.path.abspath(path)); os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".tmp-" + os.path.basename(path) + ".")
    try:
        with os.fdopen(fd, mode) as fh:
            fh.write(data)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp): os.remove(tmp)
        raise


class atomic_open:
    """with atomic_open(path, "w", newline="") as fh: ... -- the file is replaced only if the block completes."""
    def __init__(self, path, mode="w", **kw):
        self.path, self.mode, self.kw = path, mode, kw

    def __enter__(self):
        d = os.path.dirname(os.path.abspath(self.path)); os.makedirs(d, exist_ok=True)
        fd, self.tmp = tempfile.mkstemp(dir=d, prefix=".tmp-" + os.path.basename(self.path) + ".")
        os.close(fd)
        self.fh = open(self.tmp, self.mode, **self.kw)
        return self.fh

    def __exit__(self, et, ev, tb):
        self.fh.close()
        if et is None:
            os.replace(self.tmp, self.path)
        elif os.path.exists(self.tmp):
            os.remove(self.tmp)
        return False


def swap_dir(final, build, verify=None, keep=None):
    """Build a folder's replacement in <final>.staging, verify it, then swap it in. `build(staging)` writes the new files;
    `verify(staging)` returns an error string or None; `keep(name)` names files of the old folder to carry over untouched
    (files this builder does not own). A crash, an empty build or a failed verify leaves <final> untouched."""
    stg = final.rstrip("/") + ".staging"
    if os.path.exists(stg): shutil.rmtree(stg)
    os.makedirs(stg)
    try:
        build(stg)
        if keep and os.path.isdir(final):
            for f in os.listdir(final):
                if keep(f) and not os.path.exists(os.path.join(stg, f)):
                    src = os.path.join(final, f)
                    (shutil.copytree if os.path.isdir(src) else shutil.copy2)(src, os.path.join(stg, f))
        new = [f for f in os.listdir(stg) if not (keep and keep(f))]
        if not new:
            raise RuntimeError(f"swap_dir: the build of {rel(final)} produced nothing; the prior folder is kept")
        err = verify(stg) if verify else None
        if err:
            raise RuntimeError(f"swap_dir: {rel(final)} failed verification ({err}); the prior folder is kept")
    except BaseException:
        shutil.rmtree(stg, ignore_errors=True)
        raise
    old = final.rstrip("/") + ".prev"
    if os.path.exists(old): shutil.rmtree(old)
    if os.path.exists(final): os.rename(final, old)
    os.rename(stg, final)
    shutil.rmtree(old, ignore_errors=True)


def stage_dir(final):
    """A clean staging folder beside <final> for a rebuild; <final> itself is not touched until commit_dir."""
    stg = final.rstrip("/") + ".staging"
    if os.path.exists(stg): shutil.rmtree(stg)       # a staging folder left by a crashed run, never the live folder
    os.makedirs(stg)
    return stg


def commit_dir(final, job, what="files"):
    """Swap <final>.staging in for <final> after checks: the build produced something, and it is not more than 25%
    smaller than the folder it replaces unless input_reasons.json names a reason. On a failed check the staging folder
    is dropped, <final> stays byte-identical, and the run stops."""
    stg = final.rstrip("/") + ".staging"
    new = len(os.listdir(stg)); old = len(os.listdir(final)) if os.path.isdir(final) else 0
    err = None
    if new == 0 and old > 0:
        err = f"the rebuild produced no {what} (the folder held {old})"
    elif new < old and tripped(old, new) and not named_reason(job, rel(final), new):
        err = f"the rebuild holds {new} {what} against {old} (-{(old - new) / old:.0%}) with no named reason"
    if err:
        shutil.rmtree(stg, ignore_errors=True)
        raise Trip(f"REPLACE GUARD STOPPED {job}: {rel(final)} kept unchanged; {err}.")
    old_p = final.rstrip("/") + ".prev"
    if os.path.exists(old_p): shutil.rmtree(old_p)
    if os.path.exists(final): os.rename(final, old_p)
    os.rename(stg, final)
    shutil.rmtree(old_p, ignore_errors=True)
    return new


# ---- job transaction ------------------------------------------------------------------------------------------------
def snapshot_outputs(job):
    bk = tempfile.mkdtemp(prefix=f"guard-{job}-")
    have = {}
    for spec in jobdef(job).get("outputs", []):
        for p in [os.path.join(ROOT, spec)] if not any(c in spec for c in "*?[") else glob.glob(os.path.join(ROOT, spec)):
            if os.path.isdir(p):
                shutil.copytree(p, os.path.join(bk, rel(p)), symlinks=True); have[rel(p)] = ("dir", len(files_of(rel(p))))
            elif os.path.isfile(p):
                os.makedirs(os.path.dirname(os.path.join(bk, rel(p))), exist_ok=True); shutil.copy2(p, os.path.join(bk, rel(p)))
                have[rel(p)] = ("file", os.path.getsize(p))
            else:
                have[rel(p)] = ("absent", 0)
    return bk, have


def restore_outputs(job, bk, have):
    for r, (kind, _) in have.items():
        p = os.path.join(ROOT, r)
        if os.path.isdir(p): shutil.rmtree(p)
        elif os.path.exists(p): os.remove(p)
        if kind == "dir": shutil.copytree(os.path.join(bk, r), p, symlinks=True)
        elif kind == "file": shutil.copy2(os.path.join(bk, r), p)
    for spec in jobdef(job).get("outputs", []):          # files a glob output created during the failed run
        if any(c in spec for c in "*?["):
            for p in glob.glob(os.path.join(ROOT, spec)):
                if rel(p) not in have:
                    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)


def verify_outputs(job, have):
    errs = []
    nonempty = set(jobdef(job).get("nonempty", []))
    for r, (kind, was) in have.items():
        p = os.path.join(ROOT, r)
        must = r in nonempty or any(fnmatch.fnmatch(r, n) for n in nonempty)
        if kind == "dir":
            if not os.path.isdir(p):
                errs.append(f"{r} is gone"); continue
            now = len(files_of(r))
            if ((now == 0 and was > 0) or (now < was and tripped(was, now))) and not named_reason(job, r, now):
                errs.append(f"{r} shrank from {was} to {now} files")
        elif kind == "file":
            if not os.path.isfile(p) or (must and os.path.getsize(p) == 0):
                errs.append(f"{r} is missing or empty")
    for r in nonempty:
        if r not in have and not any(fnmatch.fnmatch(h, r) for h in have):
            p = os.path.join(ROOT, r)
            if not os.path.exists(p) or (os.path.isfile(p) and os.path.getsize(p) == 0):
                errs.append(f"{r} was not produced")
    return errs


def flag_fail(job, why):
    os.makedirs(FLAG_DIR, exist_ok=True)
    with open(os.path.join(FLAG_DIR, f"FAILED_{job}"), "w") as fh:
        fh.write(why + "\n")


def run(job, cmd):
    ok, L, inputs, files = preflight(job)
    print("\n".join(L), flush=True)
    if not ok:
        flag_fail(job, "input-size guard")
        print(f"::error::input-size guard stopped {job}; nothing written", flush=True)
        record(job, L + ["", f"## Result ({job})", "", "STOPPED by the input-size guard before any work; no output written."])
        return 3
    bk, have = snapshot_outputs(job)
    env = dict(os.environ, BOUNTY_GUARD_JOB=job)
    print(f"\n## Run ({job})\n\n$ {' '.join(cmd)}", flush=True)
    rc = subprocess.call(cmd, cwd=ROOT, env=env)
    errs = ([f"exit {rc}"] if rc else []) + verify_outputs(job, have)
    res = L + ["", f"## Result ({job})", ""]
    if errs:
        restore_outputs(job, bk, have)
        flag_fail(job, "; ".join(errs))
        msg = f"FAILED ({'; '.join(errs)}): every declared output restored byte-identical to its state before the run"
        print(f"\n{msg}\n::error::{job}: {msg}", flush=True)
        record(job, res + [msg])
        shutil.rmtree(bk, ignore_errors=True)
        p = os.path.join(FLAG_DIR, f"derived_{job}.json")
        if os.path.exists(p): os.remove(p)
        return rc or 4
    shutil.rmtree(bk, ignore_errors=True)
    save_state(job, inputs, files)
    res.append(f"OK: exit 0; outputs verified ({len(have)} declared)")
    record(job, res)
    return 0


def record(job, lines):
    """The committed run record: input diff first, then the size check, then the result."""
    atomic_write(os.path.join(RUNS_DIR, f"{job}.md"), f"# Guarded run: {job} ({time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())})\n\n" + "\n".join(lines) + "\n")


def main(a):
    if len(a) >= 2 and a[0] == "run" and "--" in a:
        i = a.index("--"); return run(a[1], a[i + 1:])
    if len(a) >= 2 and a[0] == "preflight":
        ok, L, *_ = preflight(a[1]); print("\n".join(L)); return 0 if ok else 3
    if a and a[0] == "commit-ok":           # workflow commit steps: refuse if any guarded step of this run failed
        bad = 0
        for b in sorted(glob.glob(os.path.join(FLAG_DIR, "FAILED_*"))):
            j = os.path.basename(b)[7:]
            blocking = jobdef(j).get("commit_blocking", False) if j.partition("@")[0] in jobs() else True
            print(f"::{'error' if blocking else 'warning'}::{j} failed under the guard ({open(b).read().strip()}); its outputs were restored"
                  + ("; this commit is refused" if blocking else "; the other steps' outputs may commit"))
            bad += blocking
        return 1 if bad else 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
