"""OS1-OS6: Nikko's offer-stage doctrine (Dec 14, 2026), proven on fixed test inputs (test fixtures only, never a brief) and on every built town's offer file."""
import csv, glob, os, sys
R0 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R0, "engine"))
from offer_stage import offer, recycle_breakeven, DOC
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
# test fixture (not a source, never used in a brief): rents and a zero tax rate chosen only so that a price pencils
RENT = {"0BR": 3400, "1BR": 3700, "2BR": 4400}; BSF, U = 24000.0, 30
o1 = offer(BSF, U, RENT, 0.0, recorded=(1500000, "2025-01-01"))
ok(o1["verdict"].startswith("CEILING-ONLY") and "PENCILS" not in o1["verdict"] and o1["ceiling"] and o1["great"] and o1["price"] is None and "Reference only" in o1["recorded_line"],
   f"OS1 a brief with only a recorded sale prints CEILING-ONLY with both offer numbers (ceiling ${o1['ceiling']:,.0f}, great-deal ${o1['great']:,.0f}) and no PENCILS-at-recorded-price verdict; the sale is a dated reference line")
o2 = offer(BSF, U, RENT, 0.0, ask=2000000)
ok(o2["basis"] == "live ask" and o2["price"] == 2000000 and o2["verdict"].endswith("at the live ask"), f"OS2 a brief with a live ask prices at the ask: {o2['verdict']}")
o3 = offer(BSF, U, RENT, 0.0)
ok(o3["price"] is None and o3["basis"] == "off-market" and o3["ceiling"] and o3["great"] and "recorded_line" not in o3 and o3["verdict"].startswith("CEILING-ONLY"),
   "OS3 an off-market brief with no sale prints both numbers with no assumed price anywhere")
rc, rg = recycle_breakeven(BSF, o3["noi"], o3["ceiling"]), recycle_breakeven(BSF, o3["noi"], o3["great"])
ok(o3["great"] <= o3["ceiling"] <= DOC["acq_cap_psf"] * BSF + 1 and rg >= DOC["strong_psf"] - 0.01 and rc >= DOC["working_psf"] - 0.01,
   f"OS4 great-deal <= ceiling <= $125/BSF cap ({o3['ceiling_binds']}); recycle break-even at great-deal {rg:.2f} >= $225, at ceiling {rc:.2f} >= $200")
o5 = offer(BSF, U, {"0BR": 2400, "1BR": 2700, "2BR": 3200}, 0.025)
ok(o5["ceiling"] is None and o5["great"] is None and "no land price" in o5["ceiling_binds"], "OS5 where no land price pencils, no ceiling is invented: the brief says so")
bad, n, pri, opn = [], 0, 0, 0
for p in glob.glob(os.path.join(R0, "data", "town_offer_*.csv")):
    for r in csv.DictReader(open(p)):
        n += 1
        if r["stage"] == "OPEN ITEMS":
            opn += 1
            if any(r[k] for k in ("ceiling", "great", "verdict")) or not r["open_items"]: bad.append(r["printkey"])
        else:
            pri += 1
            if r["price_basis"] == "off-market" and ("PENCILS" in r["verdict"] or not r["verdict"].startswith("CEILING-ONLY")): bad.append(r["printkey"])
            if r["recorded_line"] and "Reference only" not in r["recorded_line"]: bad.append(r["printkey"])
ok(not bad, f"OS6 every offer row across the built towns obeys the doctrine ({n} rows: {pri} priced, {opn} stopped on named open items; violations {bad[:5]})")
from offer_stage import proforma, noi
N7 = noi(U, RENT, 0.0); P7 = proforma(BSF, N7, 1000000, 200)
ok(set(N7) == {"mix", "egi_base", "noi_base", "tax_base", "value_base"} and abs(P7["ltv_refi"] - 0.70 * N7["value_base"]) < 1 and P7["refi"] == min(P7["ltv_refi"], P7["dscr_refi"]),
   f"OS7 outside NYC there is no stacked case: one base case (market rents, full taxes); the perm loan is the lesser of 70% of base value and 1.20x DSCR on base NOI, both legs printed ({P7['refi_binding']} binds)")

