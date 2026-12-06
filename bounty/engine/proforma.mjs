// BOUNTY solo pro forma (Job 8 amendment): Muse's Dec 4 planning-band conventions, per unit and deal-specific.
// All functions are pure; inputs: bsf (governing standard buildable SF), units, rent (per unit per month), price, hard ($/SF).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
export const CFG = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "brief_config.json"), "utf8"));
const C = CFG.construction_loan, F = CFG.refi;
const finFactor = C.origination + C.rate * (C.build_months / 12) * C.avg_drawn;          // origination + interest reserve, per $ of loan
const k = (() => { const r = F.perm_rate / 12, n = F.amort_years * 12; return 12 * r / (1 - Math.pow(1 + r, -n)); })();   // perm annual constant

export function noi(units, rent) {
  const egi = rent * 12 * units * (1 - CFG.vacancy);
  const base = egi - units * (CFG.opex_per_unit + CFG.taxes_per_unit_base);
  const stacked = egi - units * (CFG.opex_per_unit + CFG.taxes_per_unit_stacked);
  return { egi, base, stacked, valueBase: base / CFG.exit_cap, valueStacked: stacked / CFG.exit_cap };
}

export function proforma({ bsf, units, rent, price, hard }) {
  const N = noi(units, rent);
  const hardCost = hard * bsf, soft = CFG.soft_pct_of_hard * hardCost, carry = CFG.carry_pct_of_hard * hardCost, closing = CFG.closing_pct_of_price * price;
  const S = price + closing + hardCost + soft + carry;                                       // uses before financing
  const ltvCap = C.max_ltv_of_base_value * N.valueBase;
  let uses = S / (1 - C.max_ltc_of_total_uses * finFactor), loan = C.max_ltc_of_total_uses * uses, binding = "85% of total uses";
  if (loan > ltvCap) { loan = ltvCap; uses = S + finFactor * loan; binding = "70% of base value"; }
  const financing = uses - S;
  const refi = F.ltv_of_stacked_value * N.valueStacked;
  const cashIn = uses - loan, cashOutAtRefi = refi - loan, trapped = uses - refi;          // recycle clears when trapped <= 0
  const dscrLoan = N.stacked / F.dscr / k, perm = Math.min(refi, dscrLoan);
  const equityLeft = uses - perm, cf = N.stacked - perm * k;
  return { ...N, hard, hardCost, soft, carry, closing, financing, uses, loan, binding, refi, cashIn, cashOutAtRefi, trapped,
    yieldOnCost: N.stacked / uses, perm, permBinding: perm === refi ? "70% of stacked value" : "1.20x DSCR", equityLeft,
    cashOnCash: equityLeft > 0 ? cf / equityLeft : Infinity, verdict: trapped <= 0 ? "full recycle" : cashOutAtRefi > 0 ? "partial" : "trapped" };
}

const bisect = (f, lo, hi, it = 80) => { let a = lo, b = hi, fa = f(a); if (fa * f(b) > 0) return null; for (let i = 0; i < it; i++) { const m = (a + b) / 2, fm = f(m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } } return (a + b) / 2; };
/** hard $/SF at which trapped cash = 0 (null if it never recycles in 0..1000). */
export const recycleBreakeven = (d) => { const f = (h) => proforma({ ...d, hard: h }).trapped; return f(0) > 0 ? null : bisect(f, 0, 1000) ?? Infinity; };
/** hard $/SF at which yield on cost (stacked NOI / total uses) falls to the exit cap. */
export const valueBreakeven = (d) => bisect((h) => proforma({ ...d, hard: h }).yieldOnCost - CFG.exit_cap, 0, 2000);
/** price at which the recycle break-even equals `hard` (0 if no price does). */
export const priceAtRecycle = (d, hard) => { const f = (p) => proforma({ ...d, price: p, hard }).trapped; if (f(0) > 0) return 0; return bisect(f, 0, 1e9) ?? 1e9; };

/** Route 2 (financing) max viable price at a hard cost: the perm loan retires the construction loan, equity in <= 30% of uses,
 *  cash-on-cash on equity left >= 3%. Searched downward in $5,000 steps from the first failing price. */
export function route2Max(d, hard) {
  const ok = (p) => { const r = proforma({ ...d, price: p, hard }); return r.perm >= r.loan && r.cashIn <= CFG.route2.max_equity_pct_of_uses * r.uses && r.cashOnCash >= CFG.route2.min_cash_on_cash; };
  if (!ok(0)) return 0;
  let lo = 0, hi = 1e6; while (ok(hi) && hi < 1e9) { lo = hi; hi *= 2; }
  for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (ok(m)) lo = m; else hi = m; }
  return Math.floor(lo / CFG.route2.price_step) * CFG.route2.price_step;
}
