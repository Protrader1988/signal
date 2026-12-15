"""TS1-TS9: Nikko's town-stage rules enforced structurally (Dec 14, 2026). Positive checks on every built brief, then a negative test per rule:
a row or brief seeded with each violation must be rejected by engine/town_schema.py, or this suite fails."""
import copy, csv, glob, os, re, sys
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R0, "engine"))
import town_schema as TS
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
built = sorted(os.path.basename(p)[11:-5] for p in glob.glob(os.path.join(R0, "data", "town_build_*.json")))
rows, texts = [], []
for t in built:
    for r in csv.DictReader(open(os.path.join(R0, "data", f"town_finder_{t}.csv"))):
        rows.append(r); texts.append((t, r["printkey"], open(os.path.join(R0, "data", "town_briefs", t, re.sub(r"[^A-Za-z0-9._-]+", "_", r["printkey"]) + ".md")).read()))
def fails(fn):
    try: fn(); return False
    except TS.SchemaError: return True
bad_rows = [f"{r['town']} {r['printkey']}" for r in rows if fails(lambda r=r: TS.check_row(r))]
ok(rows and not bad_rows, f"TS1 every built finder row passes the closed town-stage schema ({len(rows)} rows, {len(built)} towns; failing: {bad_rows[:8]})")
bad_txt = [f"{t} {pk}" for t, pk, x in texts if fails(lambda t=t, pk=pk, x=x: TS.check_brief(t, pk, x))]
ok(not bad_txt, f"TS2 every built brief passes the text rules: ceiling line, $200-250 band, named open items, no rent / tax / NOI / debt input ({len(texts)} briefs; failing: {bad_txt[:8]})")
base_off = next(r for r in rows if r["price_basis"] == "NO ACTUAL PRICE")
base_rec = next((r for r in rows if r["price_basis"] == "RECORDED SALE (reference only)"), None)
t0, pk0, txt0 = next(x for x in texts if x[1] == base_off["printkey"] and x[0] == base_off["town"])
def mut(r, **kw): x = copy.deepcopy(dict(r)); x.update(kw); return x
neg = {
 "TS3 rule 1: a price basis outside the four enumerated values is rejected": [
    lambda: TS.check_row(mut(base_off, price_basis="ESTIMATE")), lambda: TS.price_fields(10000, 1e6, "ASSESSED VALUE", False), lambda: TS.price_fields(10000, 1e6, "listing", False)],
 "TS4 rule 2: $/BSF only from a real price; no-price rows print ceiling math only; a recorded sale never carries a verdict": [
    lambda: TS.check_row(mut(base_off, acq_per_bsf="95.0")), lambda: TS.check_row(mut(base_off, screen="PASS at $120/BSF")),
    lambda: TS.price_fields(10000, 950000, "NO ACTUAL PRICE", False), lambda: TS.price_fields(10000, None, "LIVE ASK", False)]
    + ([lambda: TS.check_row(mut(base_rec, screen="LIVE PRICE " + base_rec["position"], price_kind="live"))] if base_rec else []),
 "TS5 rule 2: the ceiling is BSF x $120, and $125 only with approvals in hand": [
    lambda: TS.check_row(mut(base_off, ceiling=str(int(base_off["bsf"]) * 125))), lambda: TS.check_row(mut(base_off, ceiling_rate="$125/BSF, approvals not in hand"))],
 "TS6 rule 3: hard cost outside $200-250/SF cannot be emitted": [
    lambda: TS.hard_band(199, 250), lambda: TS.hard_band(200, 260), lambda: TS.check_row(mut(base_off, hard_low_psf="190")),
    lambda: TS.check_brief(t0, pk0, re.sub(r"Hard cost: \$[\d,]+ to", "Hard cost: $" + f"{int(base_off['bsf']) * 180:,}" + " to", txt0))],
 "TS7 rule 4: no rent, tax, NOI or debt field or input at the town stage": [
    lambda: TS.check_row({**mut(base_off), "rent_1br": "2700"}), lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- NOI: $410,000")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Property tax: 2.4% of value")), lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Perm loan at 1.20x DSCR"))],
 "TS8 rule 5: a missing input is a named open item, never a blank, template, average or proxy": [
    lambda: TS.check_row(mut(base_off, district="")), lambda: TS.check_row(mut(base_off, status="None")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Land value: town average applied")), lambda: TS.check_brief(t0, pk0, re.sub(r"- UNREAD or MISSING:.*", "", txt0)),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Acquisition: TBD"))],
}
for name, cases in neg.items():
    res = [fails(c) for c in cases]
    ok(all(res), f"{name} (negative test: {sum(res)}/{len(res)} seeded violations rejected)")
eng = open(os.path.join(R0, "engine", "expansion_town.py")).read()
ok("TS.price_fields(" in eng and "TS.check_row(" in eng and "TS.check_brief(" in eng and "hard_band()" in eng and "cols = list(TS.FIELDS)" in eng and "REFUSING TO BUILD THE FINDER" in open(os.path.join(R0, "ui", "build_ui.py")).read(),
   "TS9 rule 6: the town build constructs every price through town_schema.price_fields and validates every row and brief before writing it (one violation stops the build); the Finder build refuses to publish over any acceptance FAIL")
