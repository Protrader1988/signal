#!/usr/bin/env python3
"""Chunked append for large inbox files (Dec 17, defect D-8). The web editor cannot move a ~161 KB file in one paste, so a
large append arrives as small parts that land together or not at all.

Layout (one folder per batch):  bounty/inbox/_append/<batch>/manifest.json + part-01.csv, part-02.csv, ...
manifest.json: {"target": "rules.csv", "rows_expected": 46, "commit_message": "rules 2026-12-16",
                "parts": ["part-01.csv", "part-02.csv"], "key": ["town", "district"], "note": "..."}
Every part starts with the target's exact header line. The batch lands only if every part is present, every header matches
the target's header byte for byte, every row has the header's column count, the data rows total rows_expected, and no row
repeats an existing row's key (or another row in the batch). Then the rows are appended in one atomic write (the target's
line endings preserved), the growth is recorded as a named reason in rules/input_reasons.json (so the Dec 15 input-size
guard reads it as intended), a ledger line is written, and the batch folder is removed. Any failure: the target is untouched,
the batch stays for correction, and the run exits non-zero with the reason.

Run:  python3 bounty/engine/inbox_append.py [<batch> ...]   (no argument: every batch folder present)
"""
import csv, io, json, os, shutil, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "guard"))
from guard import atomic_write

INBOX = os.path.join(ROOT, "inbox")
BASE = os.environ.get("INBOX_APPEND_DIR", os.path.join(INBOX, "_append"))
TARGET_DIR = os.environ.get("INBOX_APPEND_TARGET_DIR", INBOX)
REASONS = os.environ.get("INBOX_APPEND_REASONS", os.path.join(ROOT, "rules", "input_reasons.json"))
LEDGER = os.environ.get("INBOX_APPEND_LEDGER", os.path.join(ROOT, "data", "inbox_append_ledger.md"))
ALLOWED = {"rules.csv", "zoning.csv", "listings.csv", "offmarket.csv", "evaluated.csv", "screen.csv", "underwriting.csv"}


class Refused(Exception):
    pass


def rows_of(text):
    return list(csv.reader(io.StringIO(text)))


def land(batch):
    d = os.path.join(BASE, batch)
    m = json.load(open(os.path.join(d, "manifest.json")))
    tgt = m.get("target", "")
    if tgt not in ALLOWED: raise Refused(f"target {tgt!r} is not an appendable inbox file ({', '.join(sorted(ALLOWED))})")
    tp = os.path.join(TARGET_DIR, tgt)
    raw = open(tp, newline="").read()
    nl = "\r\n" if raw.split("\n", 1)[0].endswith("\r") else "\n"
    header_line = raw.split("\n", 1)[0].rstrip("\r")
    header = next(csv.reader([header_line]))
    have = rows_of(raw)[1:]
    key = m.get("key") or header[:2]
    ki = [header.index(k) for k in key]
    seen = {tuple(r[i].strip().lower() for i in ki) for r in have if r}
    new_lines, parts = [], m.get("parts") or []
    if not parts: raise Refused("manifest lists no parts")
    for p in parts:
        pp = os.path.join(d, p)
        if not os.path.exists(pp): raise Refused(f"part {p} is missing")
        t = open(pp, newline="").read().replace("\r\n", "\n")
        lines = [l for l in t.split("\n") if l.strip()]
        if not lines or lines[0] != header_line: raise Refused(f"part {p}: header does not match {tgt}'s header")
        for ln in lines[1:]:
            r = next(csv.reader([ln]))
            if len(r) != len(header): raise Refused(f"part {p}: a row has {len(r)} columns, {tgt} has {len(header)} ({ln[:60]})")
            k = tuple(r[i].strip().lower() for i in ki)
            if k in seen: raise Refused(f"part {p}: duplicate key {dict(zip(key, k))} (already in {tgt} or earlier in this batch)")
            seen.add(k); new_lines.append(ln)
    exp = int(m.get("rows_expected", -1))
    if len(new_lines) != exp: raise Refused(f"the parts hold {len(new_lines)} data rows, the manifest expects {exp}")
    body = raw if raw.endswith("\n") else raw + nl
    out = body + nl.join(new_lines) + nl
    after = len(rows_of(out)) - 1
    # the growth is intended: record it as a named reason before the file changes, so the next guarded run reads it as such
    try: R = json.load(open(REASONS))
    except FileNotFoundError: R = {"reasons": []}
    R.setdefault("reasons", []).append({"job": "*", "input": f"bounty/inbox/{tgt}", "to": after, "by": "inbox_append (manifest)",
                                        "date": time.strftime("%Y-%m-%d"), "reason": f"{m.get('commit_message', batch)}: {exp} rows appended through the chunked route ({len(parts)} parts)"})
    atomic_write(REASONS, json.dumps(R, indent=1, ensure_ascii=False) + "\n")
    atomic_write(tp, out)
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "a") as fh:
        fh.write(f"- {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {batch}: {exp} rows appended to {tgt} ({len(have)} -> {after}); commit \"{m.get('commit_message', '')}\"\n")
    shutil.rmtree(d)
    return tgt, len(have), after, m.get("commit_message", batch)


def main(args):
    if not os.path.isdir(BASE): print("no batches"); return 0
    batches = args or sorted(x for x in os.listdir(BASE) if os.path.isdir(os.path.join(BASE, x)))
    bad = 0
    for b in batches:
        try:
            t, a, z, msg = land(b); print(f"LANDED {b}: {t} {a} -> {z} data rows ({msg})")
            gh = os.environ.get("GITHUB_OUTPUT")
            if gh:
                with open(gh, "a") as fh: fh.write(f"message={msg}\n")
        except (Refused, json.JSONDecodeError, FileNotFoundError, ValueError) as e:
            bad += 1; print(f"REFUSED {b}: {e}. The target is untouched; the batch stays for correction.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
