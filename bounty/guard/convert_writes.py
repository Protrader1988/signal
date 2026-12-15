#!/usr/bin/env python3
"""One-time audit + conversion (Dec 15): every Python write that truncates an output before its replacement exists
(open(path, "w") / "wb") becomes an atomic replacement (guard.atomic_open / guard.atomic_write: written to a temp file
beside the output, swapped in only when complete). Prints one line per site converted. Run with --check to list only."""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def balanced(s, i):
    """s[i] == '('; return index just past the matching ')'."""
    d, q = 0, None
    j = i
    while j < len(s):
        c = s[j]
        if q:
            if c == "\\": j += 2; continue
            if c == q: q = None
        elif c in "\"'": q = c
        elif c == "(": d += 1
        elif c == ")":
            d -= 1
            if d == 0: return j + 1
        j += 1
    raise ValueError("unbalanced")


def split_args(a):
    out, d, q, cur = [], 0, None, ""
    for i, c in enumerate(a):
        if q:
            cur += c
            if c == q and a[i - 1] != "\\": q = None
            continue
        if c in "\"'": q = c
        elif c in "([{": d += 1
        elif c in ")]}": d -= 1
        if c == "," and d == 0: out.append(cur.strip()); cur = ""; continue
        cur += c
    if cur.strip(): out.append(cur.strip())
    return out


WMODE = re.compile(r"""^(["'])(w|wb|wt)\1$""")


def convert(src):
    sites = []
    pos = 0
    while True:
        m = re.compile(r"(?<![\w.])open\(").search(src, pos)
        if not m: break
        i = m.start(); e = balanced(src, m.end() - 1)
        args = split_args(src[m.end():e - 1])
        if len(args) < 2 or not WMODE.match(args[1]):
            pos = e; continue
        line = src.count("\n", 0, i) + 1
        pre = src[max(0, i - 5):i]
        # with open(P, "w"...) as fh:
        if pre.endswith("with ") or re.search(r"with\s+$", src[max(0, i - 12):i]):
            src = src[:i] + "atomic_open(" + src[m.end():]
            sites.append((line, "with open(..., 'w') -> atomic_open")); pos = i + 12; continue
        # open(P, "w").write(S)
        if src[e:e + 7] == ".write(":
            we = balanced(src, e + 6)
            data = src[e + 7:we - 1]
            mode = "wb" if "b" in args[1] else "w"
            rep = f"atomic_write({args[0]}, {data}" + (", \"wb\")" if mode == "wb" else ")")
            src = src[:i] + rep + src[we:]
            sites.append((line, "open(..., 'w').write -> atomic_write")); pos = i + len(rep); continue
        # json.dump(OBJ, open(P, "w"), KW)  /  pickle.dump(OBJ, open(P, "wb"))
        k = src.rfind("json.dump(", 0, i)
        if k != -1 and src[k + 10:i].count("(") == src[k + 10:i].count(")"):
            je = balanced(src, k + 9)
            jargs = split_args(src[k + 10:je - 1])
            if len(jargs) >= 2 and jargs[1].startswith("open("):
                rep = f"atomic_write({args[0]}, json.dumps({', '.join([jargs[0]] + jargs[2:])}))"
                src = src[:k] + rep + src[je:]
                sites.append((line, "json.dump(..., open(..., 'w')) -> atomic_write(json.dumps)")); pos = k + len(rep); continue
        sites.append((line, "UNCONVERTED open(..., 'w') (manual)"))
        pos = e
    return src, sites


IMPORT = "import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), \"{up}guard\")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists\n"


def add_import(src, path):
    if "from guard import atomic_open, atomic_write" in src: return src
    up = "../" * (os.path.relpath(os.path.dirname(path), os.path.join(ROOT, "bounty")).count("/") + 1)
    lines = src.split("\n")
    i = 0
    if lines and lines[0].startswith("#!"): i = 1
    # after the module docstring and the first import block
    for j, l in enumerate(lines):
        if re.match(r"^(import|from) \w", l): i = j; break
    lines.insert(i, IMPORT.format(up=up).rstrip("\n"))
    return "\n".join(lines)


def platform_files():
    out = []
    for d in ("bounty/engine", "bounty/snapshot", "bounty/ui"):
        for f in sorted(os.listdir(os.path.join(ROOT, d))):
            if f.endswith(".py"): out.append(os.path.join(ROOT, d, f))
    return out


if __name__ == "__main__":
    check = "--check" in sys.argv
    total = 0
    for p in platform_files():
        src = open(p).read()
        new, sites = convert(src)
        if not sites: continue
        for ln, what in sites:
            print(f"{os.path.relpath(p, ROOT)}:{ln}: {what}"); total += 1
        if not check and new != src:
            new = add_import(new, p)
            with open(p, "w") as fh:   # source file edit by this one-time tool, not a platform output
                fh.write(new)
    print(f"{total} write sites")
