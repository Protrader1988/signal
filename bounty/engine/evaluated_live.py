#!/usr/bin/env python3
"""Supersede handling for bounty/inbox/evaluated.csv (Dec 26, 2026).

evaluated.csv is an append-only intake log: a correction is filed as a new row and the earlier row stays in the file.
A row supersedes the earlier rows for the same property when its reason opens with "CORRECTION" or says it
"supersedes" an earlier row. The earlier rows (same address and town, earlier in the file, dated on or before the
correction) stop counting as live rows. Nothing is deleted from evaluated.csv; this module only decides what is live.

Outputs: bounty/data/evaluated_live.json (live and superseded rows, status counts on live rows only)
         bounty/data/evaluated_live.md (the superseded list, by line)
"""
import collections, csv, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guard")); from guard import atomic_write  # outputs replaced atomically (Dec 15 rule)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "bounty", "inbox", "evaluated.csv")
MARK = re.compile(r"^\s*CORRECTION\b|\bsupersedes\b", re.IGNORECASE)


def norm(s):
    s = (s or "").lower()
    s = re.sub(r"\b(avenue)\b", "ave", s); s = re.sub(r"\b(street)\b", "st", s); s = re.sub(r"\b(road)\b", "rd", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def resolve(rows):
    """rows: list of dicts in file order (each with a 'line' key). Returns (live, superseded) where superseded maps
    line -> superseding line."""
    by = collections.defaultdict(list)
    for r in rows:
        by[(norm(r.get("address")), norm(r.get("town")))].append(r)
    sup = {}
    for grp in by.values():
        for i, r in enumerate(grp):
            if not MARK.search(r.get("reason") or ""):
                continue
            for p in grp[:i]:
                if p["line"] in sup:
                    continue
                if (p.get("date") or "") <= (r.get("date") or ""):
                    sup[p["line"]] = r["line"]
    live = [r for r in rows if r["line"] not in sup]
    return live, sup


def main():
    rows = []
    for ln, r in enumerate(csv.DictReader(open(SRC, newline="", encoding="utf-8")), 2):
        r["line"] = ln; rows.append(r)
    live, sup = resolve(rows)
    byline = {r["line"]: r for r in rows}
    out = {"source": "bounty/inbox/evaluated.csv", "rows": len(rows), "live": len(live), "superseded": len(sup),
           "live_status_counts": dict(collections.Counter((r.get("verdict") or "").strip() for r in live).most_common()),
           "superseded_rows": [{"line": l, "date": byline[l]["date"], "address": byline[l]["address"], "verdict": byline[l]["verdict"],
                                "superseded_by_line": s, "by_verdict": byline[s]["verdict"]} for l, s in sorted(sup.items())]}
    atomic_write(os.path.join(ROOT, "bounty", "data", "evaluated_live.json"), json.dumps(out, indent=1))
    L = ["# evaluated.csv: live rows after supersede", "",
         f"{len(rows)} rows in the intake log; {len(live)} live; {len(sup)} superseded by a later CORRECTION / supersedes row for the same property. Nothing is deleted from evaluated.csv.", "",
         "Live status counts: " + ", ".join(f"{k} {v}" for k, v in out["live_status_counts"].items()), "", "## Superseded rows", ""]
    L += [f"- line {x['line']} ({x['date']}) {x['address']}: {x['verdict']} -> superseded by line {x['superseded_by_line']} ({x['by_verdict']})" for x in out["superseded_rows"]]
    atomic_write(os.path.join(ROOT, "bounty", "data", "evaluated_live.md"), "\n".join(L) + "\n")
    print(f"evaluated_live: {len(rows)} rows, {len(live)} live, {len(sup)} superseded")
    return out


if __name__ == "__main__":
    main()
