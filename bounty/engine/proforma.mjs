// BOUNTY solo pro forma (Job 8, completed 2026-12-06): Muse's planning-band conventions, per unit and deal-specific.
// Pure functions. Deal input d = { bsf, units, mkt, aff, price }:
//   mkt = sum over all units of the monthly market-leg rent (briefs: the named voucher payment standard by bedroom)
//   aff = sum over all units of the monthly affordable-leg rent (briefs: the named program's AMI-band limit by bedroom)
// Calibration deals pass mkt = units x CD market rent and aff = units x $1,600 (calibration only, never a brief).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
export const CFG = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "brief_config.json"), "utf8"));
const C = CFG.construction_loan, F = CFG.refi, ST = CFG.stacked;
export const finFactor = C.origination + C.rate * (C.build_months / 12) * C.avg_drawn;   // origination + interest reserve, per $ of loan
export const kAt = (rate) => { const r = rate / 12, n = F.amort_years * 12; return 12 * r / (1 - Math.pow(1 + r, -n)); };
export const k = kAt(F.perm_rate);
// Stress (Job 10 Part 3): d.stress = { perm_rate, exit_cap } overrides; d.extraUses = costs added to uses (Nikko's own figures only, e.g. parking at his $/space)

export function noi({ units, mkt, aff, fheps: fhepsOn = true, stress = {}, affShare: d_affShare }) {
  const cap = stress.exit_cap ?? CFG.exit_cap;
  const v = 1 - CFG.vacancy;
  const baseIncome = mkt * 12;
  const share = d_affShare ?? ST.affordable_share;
  const stackRent = (share * aff + (1 - share) * mkt) * 12;
  const rubs = ST.rubs_per_unit_year * units, fheps = fhepsOn ? ST.cityfheps_bump_month * 12 * ST.cityfheps_share * units : 0;
  const egiBase = baseIncome * v, egiStacked = (stackRent + rubs + fheps) * v;
  const base = egiBase - units * (CFG.opex_per_unit + CFG.taxes_per_unit_base);
  const stacked = egiStacked - units * (CFG.opex_per_unit + CFG.taxes_per_unit_stacked);
  return { egiBase, egiStacked, rubs, fheps, base, stacked, valueBase: base / cap, valueStacked: stacked / cap };
}

export function proforma(d) {
  const { bsf, price, hard } = d, N = noi(d);
  const hardCost = hard * bsf, soft = CFG.soft_pct_of_hard * hardCost, carry = CFG.carry_pct_of_hard * hardCost, closing = CFG.closing_pct_of_price * price;
  const extra = d.extraUses || 0;
  const S = price + closing + hardCost + soft + carry + extra;                               // uses before financing
  const ltvCap = C.max_ltv_of_base_value * N.valueBase;
  let uses = S / (1 - C.max_ltc_of_total_uses * finFactor), loan = C.max_ltc_of_total_uses * uses, binding = "85% of total uses";
  if (loan > ltvCap) { loan = ltvCap; uses = S + finFactor * loan; binding = "70% of base value"; }
  const financing = uses - S;
  // Bank rule (Muse 2026-12-06, approved): the refinance is the LESSER of 70% of stacked value and the 1.20x DSCR perm
  // (6.75% / 30 yr). d.refiSizing = "ltv" reproduces the Dec 4 benchmark convention (70% of stacked value only) for calibration.
  const kk = d.stress?.perm_rate != null ? kAt(d.stress.perm_rate) : k;
  const ltvRefi = F.ltv_of_stacked_value * N.valueStacked, dscrLoan = N.stacked / F.dscr / kk;
  const lesser = (d.refiSizing || CFG.refi.sizing || "lesser") === "lesser";
  const refi = lesser ? Math.min(ltvRefi, dscrLoan) : ltvRefi;
  const refiBinding = !lesser ? "70% of stacked value (calibration convention)" : dscrLoan < ltvRefi ? "1.20x DSCR" : "70% of stacked value";
  const cashIn = uses - loan, cashOutAtRefi = refi - loan, trapped = uses - refi;          // recycle clears when trapped <= 0
  const perm = Math.min(ltvRefi, dscrLoan);
  const cf = N.stacked - perm * kk;
  return { ...N, hard, hardCost, soft, carry, closing, extra, financing, uses, loan, binding, refi, ltvRefi, dscrLoan, refiBinding, cashIn, cashOutAtRefi, trapped,
    yieldOnCost: N.stacked / uses, perm, permBinding: perm === refi ? "70% of stacked value" : "1.20x DSCR", cashFlow: cf,
    trappedAtPerm: uses - perm,                                   // DSCR-sized check: trapped against the perm loan actually sized
    cashOnCash: trapped > 0 ? cf / trapped : Infinity, verdict: trapped <= 0 ? "full recycle" : cashOutAtRefi > 0 ? "partial" : "trapped" };
}

const bisect = (f, lo, hi, it = 80) => { let a = lo, b = hi, fa = f(a); if (fa * f(b) > 0) return null; for (let i = 0; i < it; i++) { const m = (a + b) / 2, fm = f(m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } } return (a + b) / 2; };
/** hard $/SF at which trapped cash = 0 (null if it traps even at $0). */
export const recycleBreakeven = (d, key = "trapped") => { const f = (h) => proforma({ ...d, hard: h })[key]; return f(0) > 0 ? null : bisect(f, 0, 1000) ?? Infinity; };
/** hard $/SF at which yield on cost (stacked NOI / total uses) falls to the exit cap. */
export const valueBreakeven = (d) => bisect((h) => proforma({ ...d, hard: h }).yieldOnCost - (d.stress?.exit_cap ?? CFG.exit_cap), 0, 2000);
/** price at which the recycle break-even equals `hard` (0 if no price does). */
export const priceAtRecycle = (d, hard) => { const f = (p) => proforma({ ...d, price: p, hard }).trapped; if (f(0) > 0) return 0; return bisect(f, 0, 1e9) ?? 1e9; };

/** Route 2 (financing) max viable price, Muse's exact definition: highest price in $5,000 steps from $0 to the $120/BSF top of the offer range (Nikko, Jan 2, 2027; no ceiling) at which
 *  (a) perm (lesser of 70% stacked value, 1.20x DSCR size) >= construction loan, (b) equity in <= 30% of total uses,
 *  (c) cash-on-cash on trapped cash (total uses - refi) >= 3% (passes when nothing is trapped). Returns { price, binds } (price null = none). */
export function route2Max(d, hard) {
  const ceil = CFG.offer_range_high_psf * d.bsf, step = CFG.route2.price_step;
  const tests = (p) => { const r = proforma({ ...d, price: p, hard });
    return { a: r.perm >= r.loan, b: r.cashIn <= CFG.route2.max_equity_pct_of_uses * r.uses, c: r.cashOnCash >= CFG.route2.min_cash_on_cash }; };
  let best = null, firstFail = null;
  for (let p = 0; p <= ceil + 1e-6; p += step) { const t = tests(p); if (t.a && t.b && t.c) best = p; else if (best != null && !firstFail) firstFail = t; }
  const binds = best == null ? "no price passes" : best + step > ceil ? "the $120/BSF top of the offer range" : firstFail ? [!firstFail.a && "(a) perm retires the loan", !firstFail.b && "(b) equity in <= 30%", !firstFail.c && "(c) cash-on-cash >= 3%"].filter(Boolean).join(", ") : "";
  return { price: best, binds };
}
