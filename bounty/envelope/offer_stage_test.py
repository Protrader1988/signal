"""OS1-OS6: Nikko's town offer stage (correction, Dec 14, 2026): land ceiling and hard-cost band only; real prices in $/BSF beside the ceiling."""
import csv, glob, os, re
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
built = [os.path.basename(p)[11:-5] for p in glob.glob(os.path.join(R0, "data", "town_build_*.json"))]
rows = [dict(r, t=t) for t in built for r in csv.DictReader(open(os.path.join(R0, "data", f"town_finder_{t}.csv")))]
def brief(r): return open(os.path.join(R0, "data", "town_briefs", r["t"], re.sub(r"[^A-Za-z0-9._-]+", "_", r["printkey"]) + ".md")).read()
ok(rows and all(abs(int(r["ceiling"]) - int(r["bsf"]) * (125 if "approvals in hand:" in r["ceiling_rate"] else 120)) <= 1 for r in rows),
   f"OS1 every town brief's ceiling = buildable SF x $120 (x $125 only where approvals are in hand), the rate printed ({len(rows)} briefs)")
sample = rows[:: max(1, len(rows) // 400)]
ok(all("($200 to $250/SF; $200 is a floor)" in brief(r) for r in sample), f"OS2 hard costs print as Nikko's band, $200-250/SF with the $200 floor ({len(sample)} briefs read)")
rec = [r for r in rows if r["price_kind"] == "recorded sale reference"]
ok(all(r["screen"].startswith("CEILING-ONLY") and "reference only; not a verdict" in brief(r) for r in rec),
   f"OS3 a recorded sale prints as a dated $/BSF reference line beside the ceiling, never a verdict ({len(rec)} briefs)")
live = [r for r in rows if r["price_kind"] == "live"]
ok(all(r["screen"] == "LIVE PRICE " + r["position"] and f"${float(r['acq_per_bsf']):,.2f}/BSF" in brief(r) for r in live),
   f"OS4 a live ask or broker figure prints its $/BSF beside the ceiling with its position: at, under or over ({len(live)} briefs)")
off = [r for r in rows if r["price_kind"] == "off-market"]
ok(all(not r["acq"] and not r["acq_per_bsf"] and r["screen"] == "CEILING-ONLY" for r in off), f"OS5 off-market briefs carry no assumed price anywhere ({len(off)} briefs)")
ok(not any(re.search(r"\bTDC\b|\brents?\b|\bNOI\b|tax rate|stacked|DSCR|recycle", brief(r)) for r in sample),
   f"OS6 the town stage carries no rent, tax rate, NOI, stack, debt or recycle input ({len(sample)} briefs read); full underwriting is per property at decision stage")
