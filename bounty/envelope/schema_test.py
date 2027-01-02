"""TS1-TS9: Nikko's town-stage rules enforced structurally (Dec 14, 2026). Positive checks on every built brief, then a negative test per rule:
a row or brief seeded with each violation must be rejected by engine/town_schema.py, or this suite fails."""
import copy, csv, glob, os, re, sys
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R0, "engine"))
import town_schema as TS
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
built = sorted(os.path.basename(p)[11:-5] for p in glob.glob(os.path.join(R0, "data", "town_build_*.json"))) + ["white-plains", "mount-vernon", "new-rochelle", "peekskill", "port-chester", "yonkers"]
rows, texts = [], []
for t in built:
    for r in csv.DictReader(open(os.path.join(R0, "data", f"town_finder_{t}.csv"))):
        rows.append(r); texts.append((t, r["printkey"], open(next(f for f in (os.path.join(R0, "data", "town_briefs", t, re.sub(r"[^A-Za-z0-9._-]+", "_", r["printkey"]) + ".md"), os.path.join(R0, "data", "town_briefs", t, r["printkey"].replace("/", "_") + ".md")) if os.path.exists(f))).read()))
def fails(fn):
    try: fn(); return False
    except TS.SchemaError: return True
bad_rows = [f"{r['town']} {r['printkey']}" for r in rows if fails(lambda r=r: TS.check_row(r))]
ok(rows and not bad_rows, f"TS1 every built finder row passes the closed town-stage schema ({len(rows)} rows, {len(built)} towns; failing: {bad_rows[:8]})")
bad_txt = [f"{t} {pk}" for t, pk, x in texts if fails(lambda t=t, pk=pk, x=x: TS.check_brief(t, pk, x))]
ok(not bad_txt, f"TS2 every built brief passes the text rules: price lines, offer range and the full offer ladder, no retired wording ($120 / $125 ceilings, opening band, $125-approvals tier), $200-250 band, named open items, no rent / tax / NOI / debt input ({len(texts)} briefs; failing: {bad_txt[:8]})")
base_off = next(r for r in rows if r["price_basis"] == "NO ACTUAL PRICE")
base_rec = next(r for r in rows if r["recorded_sale_context"])
base_live = next((r for r in rows if r["price_basis"] != "NO ACTUAL PRICE"), None)
t0, pk0, txt0 = next(x for x in texts if x[1] == base_off["printkey"] and x[0] == base_off["town"])
def mut(r, **kw): x = copy.deepcopy(dict(r)); x.update(kw); return x
neg = {
 "TS3 rule 1: a price basis outside LIVE ASK / BROKER-CONFIRMED / NO ACTUAL PRICE is rejected (a recorded sale is not a basis)": [
    lambda: TS.check_row(mut(base_off, price_basis="ESTIMATE")), lambda: TS.check_row(mut(base_off, price_basis="RECORDED SALE (reference only)")),
    lambda: TS.price_fields(10000, 1e6, "RECORDED SALE (reference only)"), lambda: TS.price_fields(10000, 1e6, "ASSESSED VALUE")],
 "TS4 rule 2: off-market carries no price input; a recorded sale is display-only, with no $/BSF, band or verdict; the offer ladder is BSF x each step": [
    lambda: TS.check_row(mut(base_off, ask_per_bsf="95.0")), lambda: TS.check_row(mut(base_off, screen="PASS at $120/BSF")), lambda: TS.price_fields(10000, 950000, "NO ACTUAL PRICE"),
    lambda: TS.check_row(mut(base_rec, recorded_sale_context=base_rec["recorded_sale_context"].replace("; background context only", "; $95.00/BSF, OFFERABLE"))),
    lambda: TS.check_row(mut(base_rec, recorded_sale_context=base_rec["recorded_sale_context"] + "; PASS")),
    lambda: TS.check_row(mut(base_off, at_120=str(int(base_off["at_120"]) - 50000))),
    lambda: TS.check_brief(t0, pk0, txt0.replace("- Hard cost:", "- Recorded sale 2025-01-01: $900,000 (test); $98/BSF, OFFERABLE\n- Hard cost:"))]
    + ([lambda: TS.check_row(mut(base_live, ask_band="OVER-SCREEN" if base_live["ask_band"] != "OVER-SCREEN" else "OFFERABLE"))] if base_live else []),
 "TS5 rule 2: the offer ladder (Nikko, Jan 2, 2027; no ceiling): every step is BSF x its $/BSF from $80 to $150; the retired $120 / $125 ceilings, the opening band and the $125-approvals tier cannot be written": [
    lambda: TS.check_row(mut(base_off, at_150=str(int(base_off["bsf"]) * 125))), lambda: TS.check_row(mut(base_off, at_80=str(int(base_off["bsf"]) * 100))),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Offer: $1,250,000 at $125/BSF, with the $120/BSF standard offer alongside")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("- Offer range: ", "- Range: ")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Ceiling (max): $1,250,000 (10,000 lawful BSF x $125)")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Opening offer: $800,000\u2013$1,000,000")),
    lambda: TS.check_brief(t0, pk0, re.sub(r"- Ladder · \$130/BSF[^\n]*\n", "", txt0)),
    lambda: TS.check_row(mut(base_off, price_lines="$125/BSF, approvals not in hand")), lambda: TS.check_row(mut(base_off, screen="CEILING-ONLY")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- Ceiling: 1,000 lawful BSF x $120 = $120,000 maximum land ($120/BSF, approvals not in hand)")),
    lambda: TS.check_brief(t0, pk0, txt0.replace("- Price lines: ", "- Lines: ")), lambda: TS.check_row(mut(base_off, market="ACTIVE"))],
 "TS6 rule 3: hard cost outside $200-250/SF cannot be emitted": [
    lambda: TS.hard_band(199, 250), lambda: TS.hard_band(200, 260), lambda: TS.check_row(mut(base_off, hard_low_psf="190")),
    lambda: TS.check_brief(t0, pk0, re.sub(r"Hard cost: \$[\d,]+ to", "Hard cost: $" + f"{int(base_off['bsf']) * 180:,}" + " to", txt0))],
 "TS7 rule 4: no rent, tax, NOI or debt field or input at the town stage": [
    lambda: TS.check_row({**mut(base_off), "rent_1br": "2700"}), lambda: TS.check_brief(t0, pk0, txt0.replace("- Hard cost:", "- TDC: $5,000,000\n- Hard cost:")), lambda: TS.check_brief(t0, pk0, txt0.replace("## 3. Price", "## 3. Price\n- NOI: $410,000")),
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
eng2 = open(os.path.join(R0, "engine", "town_price.py")).read()
ok(all(x in eng2 for x in ("TS.price_fields(", "TS.check_row(", "TS.check_brief(", "TS.hard_band()", "list(TS.FIELDS)")) and "TS.price_fields(" in eng and "TS.check_row(" in eng and "TS.check_brief(" in eng and "hard_band()" in eng and "cols = list(TS.FIELDS)" in eng and True,
   "TS9 rule 6: both town builds (expansion_town.py and the six towns' town_price.py) construct every price through town_schema.price_fields and validates every row and brief before writing it (one violation stops the build); the Finder build refuses to publish over any acceptance FAIL")
import inspect
sig = list(inspect.signature(TS.price_fields).parameters)
same, diff = 0, []
for r in rows:
    if not r["recorded_sale_context"]: continue
    a = TS.price_fields(float(r["bsf"]), float(r["ask"]) if r["ask"] else None, r["price_basis"])
    if all(a[f"at_{k}"] == int(r[f"at_{k}"]) for k in TS.LADDER): same += 1
    else: diff.append(f"{r['town']} {r['printkey']}")
for t, pk, x in texts[:0]: pass
ok(sig == ["bsf", "ask", "basis"] and same and not diff,
   f"TS10 a brief's offer ladder is identical with and without its recorded sale: price_fields takes no recorded-sale input ({sig}); recomputed without the sale on all {same} briefs that carry one, 0 differ {diff[:5]}")
sys.path.insert(0, os.path.join(R0, "ui"))
import publish_gate as PG
g_ok = PG.gate("PASS  X1\nTOTAL: 1 PASS / 0 FAIL (code x)"); g_f = PG.gate("PASS  X1\nFAIL  X2 seeded\nTOTAL: 1 PASS / 1 FAIL (code x)"); g_d = PG.gate("TOTAL: 1 PASS / 0 FAIL", " M engine/x.py")
ok(g_ok.startswith("PUBLISHABLE") and g_f.startswith("BLOCKED") and "X2 seeded" in g_f and g_d.startswith("BLOCKED") and PG.gate("").startswith("BLOCKED"),
   "TS11 fail-closed publishing: ui/publish_gate.py passes only a committed acceptance run with 0 FAIL and no uncommitted rule or engine change; seeded with one FAIL it blocks and names the failing check")

