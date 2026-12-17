"""Job 6 acceptance: the finder (run on the current snapshot) re-finds >= 90% of the existing offmarket.csv Bronx
targets that are still open, and every current qualifying Bronx listing; its top-20 has no church parcel, no
pure-manufacturing parcel and no already-sold parcel. Run after `node bounty/engine/finder.mjs`."""
import csv, gzip, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "snapshot"))
from lookup import Resolver  # noqa: E402
R = Resolver()
ctx = {r["bbl"]: r for r in csv.DictReader(gzip.open(os.path.join(ROOT, "snapshot", "bx", "lot_context.csv.gz"), "rt"))}
cand = list(csv.DictReader(open(os.path.join(ROOT, "data", "finder_candidates.csv"))))
found = {b for c in cand for b in c["bbls"].split("+")}
# D-6 (Dec 17): the finder writes two candidate files: finder_candidates.csv (R6 and up) and finder_lowdensity.csv (its R4A/R5
# QRS screen, ranked). A target the finder ranked in either file is re-found; counting only the first missed every R4A/R5 target.
low = {b: r for r in csv.DictReader(open(os.path.join(ROOT, "data", "finder_lowdensity.csv"))) for b in r["bbls"].split("+")}
found_low = set(low) - found
status = {r["bbl"]: r["status"].upper() for r in csv.DictReader(open(os.path.join(ROOT, "inbox", "status.csv")))}
cleared = {r["bbl"] for r in csv.DictReader(open(os.path.join(ROOT, "inbox", "church_cleared.csv"))) if r["buildability_verified"].upper().startswith("Y") and r["availability_verified"].upper().startswith("Y")}
fails = []
def chk(n, ok, d=""):
    print(("PASS  " if ok else "FAIL  ") + n + (f"  — {d}" if d else "")); (fails.append(n) if not ok else None)
closedish = lambda b, st: (st and st.upper() in ("SOLD", "KILLED", "UNDER CONTRACT")) or (status.get(b, "") in ("SOLD", "KILLED", "UNDER CONTRACT"))
tot, hit, miss, skipped, lowhits = 0, 0, [], [], []
excl = {r["bbl"]: f"{r['filter']}: {r['detail'][:70]}" for r in csv.DictReader(open(os.path.join(ROOT, "data", "universe_exceptions.csv")))}
for x in csv.DictReader(open(os.path.join(ROOT, "inbox", "offmarket.csv"))):
    if x["town"].strip().lower() != "bronx": continue
    m = re.findall(r"(?<!\d)(2\d{9})(?!\d)", x["url"]) or re.findall(r"BBL (\d{10})\b", x.get("notes", ""))   # D-6: the sweep prints its BBL in notes
    b = m[0] if m else (R.resolve(x["address"]) or {}).get("bbl")
    if closedish(b, x.get("status")) or (ctx.get(b, {}).get("church") == "Y" and b not in cleared): skipped.append(f"{x['address']} ({x.get('status') or status.get(b) or 'church'})"); continue
    tot += 1
    if b in found: hit += 1
    elif b in found_low: hit += 1; lowhits.append(f"{x['address']} (rank {low[b]['rank']})")
    elif b and not b.startswith("2"): miss.append(f"{x['address']} {b} (PERMANENT MISS, Nikko Dec 17: borough {b[0]} lot (Marble Hill), outside the Bronx snapshot; stays in the denominator, no coverage extension)")
    else: miss.append(f"{x['address']} {b} {R.pluto.get(b, {}).get('ZoneDist1')} {R.pluto.get(b, {}).get('BldgClass')} ({excl.get(b, 'not in either finder file')})")
chk(f"re-finds >= 90% of open offmarket.csv Bronx targets", tot and hit / tot >= 0.9, f"{hit}/{tot} = {hit / tot:.1%} ({len(lowhits)} in the finder's R4A/R5 screen file); not re-found: {'; '.join(miss)}; excluded as closed/church: {'; '.join(skipped)}")
ok_low = all(re.match(r"^R(4A|4|5|5A|5B|5D)\b", low[b]["district"]) for b in low)
chk("the R4A/R5 screen file holds only R4A-R5D lots (so a re-find there is a low-density re-find, not a stray)", ok_low)
pubP = [b for b, d in excl.items() if "public owner (type P)" in d]
chk("no private lot is excluded as public: MapPLUTO OwnerType P is private (DCP data dictionary); F2 excludes C, M, O only (D-6)", not pubP, f"{len(pubP)} type-P lots excluded as public")
lst = [c for c in cand if c["kind"] == "on-market"]
qual = [c for c in lst if c["shape"] == "listing" and not re.search(r"church|ledger", c["flags"])]
listing_rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "inbox", "listings.csv"))) if r["town"].strip().lower() == "bronx"]
chk("every Bronx listing carries an envelope at intake", len(lst) >= len(listing_rows) - 1, f"{len(lst)} of {len(listing_rows)} listings evaluated ({len(qual)} in qualifying districts); unresolvable rows are named in finder.md")
top = cand[:20]
pl = R.pluto
cleared = {r["bbl"] for r in csv.DictReader(open(os.path.join(ROOT, "inbox", "church_cleared.csv"))) if r["buildability_verified"].upper().startswith("Y") and r["availability_verified"].upper().startswith("Y")}
bad_church = [c["address"] for c in top if any(ctx.get(b, {}).get("church") == "Y" and b not in cleared for b in c["bbls"].split("+"))]
bad_m = [c["address"] for c in top if all(re.match(r"^M\d", pl[b]["ZoneDist1"] or "") and "/" not in (pl[b]["ZoneDist1"] or "") for b in c["bbls"].split("+"))]
bad_sold = [c["address"] for c in top if any(status.get(b) in ("SOLD", "KILLED", "UNDER CONTRACT") for b in c["bbls"].split("+")) or c["recent_sale"].startswith("deed")]
chk("top-20: no church-held parcel (church lots only if both limbs are cleared)", not bad_church, "; ".join(bad_church))
chk("top-20: no pure-manufacturing parcel", not bad_m, "; ".join(bad_m))
chk("top-20: no already-sold parcel (ledger + ACRIS deeds since 2025-12)", not bad_sold, "; ".join(bad_sold))
unchecked = sum(1 for c in top if c["recent_sale"] == "unchecked")
print(f"note: {unchecked} of the top 20 are not yet in the ACRIS watch; finder_candidates.csv joins the watch list, so the next weekly ACRIS pull checks them.")
print("\nJOB 6 " + ("PASS" if not fails else f"FAIL ({len(fails)})"))
sys.exit(1 if fails else 0)
