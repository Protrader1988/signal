"""Verify a CSV commit against its parent: field counts consistent, no column removed, and every value in a
column that existed before is unchanged (rows matched in order, blank lines ignored), except columns named in
--may-change. New rows may only be appended. Usage:
  python bounty/engine/verify_csv.py <old-ref> <new-ref> <file.csv> [--may-change col1,col2] [--may-drop-rows]
Exit 1 with a named list on any breach."""
import csv, io, subprocess, sys

def rows(ref, path):
    txt = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True).stdout if ref != "WORKTREE" else open(path).read()
    r = [x for x in csv.reader(io.StringIO(txt)) if x and any(c.strip() for c in x)]
    return (r[0], r[1:]) if r else ([], [])

def main(a):
    old_ref, new_ref, path = a[0], a[1], a[2]
    may = set(a[a.index("--may-change") + 1].split(",")) if "--may-change" in a else set()
    oh, orows = rows(old_ref, path); nh, nrows = rows(new_ref, path)
    errs = []
    gone = [c for c in oh if c not in nh]
    if gone: errs.append(f"columns removed: {gone}")
    bad = [i + 2 for i, r in enumerate(nrows) if len(r) != len(nh)]
    if bad: errs.append(f"rows with wrong field count (data row numbers): {bad[:20]}")
    if len(nrows) < len(orows) and "--may-drop-rows" not in a: errs.append(f"row count fell {len(orows)} -> {len(nrows)}")
    for i, o in enumerate(orows[:len(nrows)]):
        n = nrows[i]
        for c in oh:
            if c in may or c not in nh: continue
            ov = o[oh.index(c)] if oh.index(c) < len(o) else ""
            nv = n[nh.index(c)] if nh.index(c) < len(n) else ""
            if ov != nv: errs.append(f"row {i + 2} column '{c}' changed: {ov[:60]!r} -> {nv[:60]!r}")
    print(f"{path}: {len(orows)} -> {len(nrows)} data rows, {len(oh)} -> {len(nh)} columns" + ("" if not errs else ""))
    for e in errs[:40]: print("  BREACH", e)
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main(sys.argv[1:])
