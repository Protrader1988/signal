import { lawfulUnits } from "../../site/envelope/units.js";
// BOUNTY subsidy route (Job 9 Part B). Enumerates the stacks a lot qualifies for and prices each through the
// same pro forma (same land basis, bank-rule refi, $200 floor). Every program figure comes from subsidy_params.json
// with its source; rents only from rent_schedule.csv at the bands the program allows. A stack that needs a MISSING
// parameter is listed with its blocker and does not price.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { CFG, proforma, recycleBreakeven, k as permK } from "./proforma.mjs";
import { amiRent } from "./rents.mjs";
export const SP = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "subsidy_params.json"), "utf8"));
const TABLE = "HPD AMR 2025";
const $ = (v) => (v < 0 ? "-$" : "$") + Math.round(Math.abs(v)).toLocaleString();

// largest-remainder scaling of a bedroom mix to n units
export const scaleMix = (mix, n) => { const tot = mix.reduce((t, [, x]) => t + x, 0) || 1; const raw = mix.map(([b, x]) => [b, (n * x) / tot]);
  const out = raw.map(([b, x]) => [b, Math.floor(x)]); let left = n - out.reduce((t, [, x]) => t + x, 0);
  raw.map(([, x], i) => [x - Math.floor(x), i]).sort((a, b) => b[0] - a[0]).slice(0, left).forEach(([, i]) => out[i][1]++); return out.filter(([, x]) => x > 0); };

// band mixes built only from bands the schedule publishes (40/50/60/80/100), meeting each weighted-average test exactly
const BANDS = {
  "485-x (avg 80%)": [[80, 1]],
  "UAP (avg 60%)": [[60, 1]],
  "UAP (avg 60%, 20% of AFA at 40%)": [[40, 0.2], [60, 0.6], [80, 0.2]],
  "MIH Option 1 (avg 60%, 10% of floor area at 40%)": [[40, 0.4], [60, 0.2], [80, 0.4]],
  "MIH Option 2 (avg 80%)": [[80, 1]],
  "MIH Option 3 (avg 40%)": [[40, 1]],
};
const avgOf = (bm) => bm.reduce((t, [b, w]) => t + b * w, 0);

function affLeg(mix, bandMix) {         // monthly rent if every unit sat in the band mix, by bedroom
  let tot = 0; const miss = [];
  for (const [br, n] of mix) { let r = 0; for (const [b, w] of bandMix) { const v = amiRent(TABLE, String(b), br); if (v.missing) miss.push(`${br} at ${b}% AMI`); else r += w * v.rent; } tot += n * r; }
  return { tot, miss };
}

export function subsidyRoute(x) {
  // x: { bsfStd, bsfAff, mixStd, mktBR (Map br -> market-leg rent), price, inMIH, mihOptions: [..], borough: "Bronx", fheps:false }
  const P485 = SP["485x"], out = [], lines = [];
  const unitsOf = (m) => m.reduce((t, [, n]) => t + n, 0);
  const mixAff = scaleMix(x.mixStd, lawfulUnits(x.bsfAff));
  const legalStd = unitsOf(x.mixStd), legalAff = unitsOf(mixAff);
  const mktOf = (mix) => mix.reduce((t, [br, n]) => t + n * (x.mktBR.get(br) || 0), 0);
  const opt485 = (u) => u >= P485.option_a_large.min_units ? ["Option A (large rental)", P485.option_a_large] : u >= P485.option_b_modest.min_units && u <= P485.option_b_modest.max_units ? ["Option B (modest rental)", P485.option_b_modest] : null;
  const mihExempt = (u, bsf) => u <= SP.mih.exemption.max_dwelling_units && bsf <= SP.mih.exemption.max_residential_floor_area_sf;

  const stack = (name, bsf, mix, share, bandKey, notes = []) => {
    const s0 = stackOne(name, bsf, mix, share, bandKey, notes);
    const u = unitsOf(mix), cap = P485.wage.applies_min_units - 1;
    if (u > cap && s0.blockers.some((b) => /wage floor/.test(b))) {
      const m99 = scaleMix(mix, cap), bsf99 = bsf * cap / u;
      stackOne(`${name}, built to ${cap} units`, bsf99, m99, share, bandKey, [...notes, `${cap} units at the same unit size, ${Math.round(bsf99).toLocaleString()} SF built of ${Math.round(bsf).toLocaleString()} SF allowed (${Math.round(bsf - bsf99).toLocaleString()} SF of FAR left unused): stays under the 100-unit 485-x wage trigger; trade-off: ${u - cap} fewer units`]);
    }
    return s0;
  };
  const stackOne = (name, bsf, mix, share, bandKey, notes = []) => {
    const u = unitsOf(mix), o = opt485(u);
    const blockers = [];
    if (!o) blockers.push(`485-x: ${u} units is outside Options A/B (Option C small rental is a rent-stabilization test with no AMI band: not modeled)`);
    if (o && u >= P485.wage.applies_min_units && P485.wage.wage_premium_pct_of_hard == null) blockers.push(`MISSING: 485-x wage-cost premium (the $${P485.wage.rate_on_2026_12_07.toFixed(3)}/hr wage floor applies at ${u} units, §485-x 3(a); the hard-cost premium is Nikko's figure, subsidy_params.json 485x.wage.wage_premium_pct_of_hard)`);
    const bandMix = BANDS[bandKey];
    const shareAll = Math.max(share, o ? o[1].affordable_share_units : 0);
    if (o && avgOf(bandMix) > o[1].weighted_avg_ami_max) blockers.push(`band mix averages ${avgOf(bandMix)}% AMI, above 485-x's ${o[1].weighted_avg_ami_max}%`);
    const leg = affLeg(mix, bandMix); if (leg.miss.length) blockers.push(`rent_schedule.csv has no ${leg.miss.join(", ")} cell in ${TABLE}`);
    const s = { name, units: u, bsf, share: shareAll, bandKey, o485: o && o[0], blockers, notes };
    if (!blockers.length) {
      const extra = o && u >= P485.wage.applies_min_units ? P485.wage.wage_premium_pct_of_hard * CFG.build_floor_psf * bsf : 0;
      const d = { bsf, units: u, mkt: mktOf(mix), aff: leg.tot, affShare: shareAll, price: x.price, fheps: false, extraUses: extra };
      const r = proforma({ ...d, hard: CFG.build_floor_psf }); s.d = d;
      s.be = recycleBreakeven(d); s.trapped = r.trapped; s.cashFlow = r.stacked - r.refi * permK; s.stackedNOI = r.stacked; s.refi = r.refi; s.refiBinding = r.refiBinding; s.uses = r.uses; s.cashIn = r.cashIn;
    }
    s.lane = u >= 100 ? "JOHN (100+ units)" : "SOLO (485-x / zoning program, bank or private loan)";
    out.push(s); return s;
  };

  // --- zoning-program stacks
  if (x.inMIH && !mihExempt(legalAff, x.bsfAff)) {
    for (const opt of x.mihOptions) {
      const o = SP.mih.options[opt]; if (!o) continue;
      const key = Object.keys(BANDS).find((kk) => kk.startsWith(`MIH ${opt} `));
      if (!key) { out.push({ name: `MIH ${opt} + 485-x`, units: legalAff, blockers: [`MIH ${opt} needs bands above 100% AMI (max ${o.band_max_ami}%): the schedule publishes none`], lane: "" }); continue; }
      stack(`MIH ${opt} + 485-x (MIH tier)`, x.bsfAff, mixAff, o.share_of_residential_floor_area, key, [`MIH is mandatory here (lot in an MIH area, above the 10-unit / 12,500 SF exemption): no standard-tier-only stack`]);
    }
  } else {
    stack("485-x only (standard tier)", x.bsfStd, x.mixStd, 0, "485-x (avg 80%)");
    if (x.bsfAff > x.bsfStd) {
      const afa = x.bsfAff - x.bsfStd, share = afa / x.bsfAff;
      stack("UAP + 485-x (affordable tier)", x.bsfAff, mixAff, share, afa >= SP.uap.deep_band.applies_when_affordable_floor_area_sf_at_least ? "UAP (avg 60%, 20% of AFA at 40%)" : "UAP (avg 60%)",
        [`UAP affordable floor area ${Math.round(afa).toLocaleString()} SF (the bonus over the standard tier, ${(share * 100).toFixed(1)}% of floor area)`]);
    }
  }
  // --- LIHTC stacks: qualification and gates; they do not price without a sourced equity price
  const L4 = SP.lihtc_4pct, L9 = SP.lihtc_9pct;
  const lihtcUnits = legalAff;
  const lane9 = lihtcUnits >= 100 ? "JOHN" : lihtcUnits >= 40 ? "MICHAEL (Bronx deep subsidy, 40-100 units)" : "SOLO";
  out.push({ name: "4% LIHTC + tax-exempt bonds (HDC / HFA)", units: lihtcUnits, lane: lane9, blockers: [
    lihtcUnits < L4.hpd_ncf_subsidy_per_unit_4pct_120_plus_units.min_units ? `HPD NCF sizes 4% subsidy for 120+ units only ($160,000-$205,000/unit, Table 2): at ${lihtcUnits} units no HPD 4% subsidy line exists` : "",
    `priced as the 4% LIHTC + HDC BOND SCENARIO below (${SP.hdc_nc.first_mortgage_rate.label.split(" (")[0]} rates; 4% LIHTC equity ${SP.lihtc_equity.price_4pct == null ? "MISSING (no NYC 4% closing documents both equity and credits; Job 16 rule)" : `$${SP.lihtc_equity.price_4pct} ${SP.lihtc_equity.class_4pct}`}), kept out of this verdict: bond allocation is HDC's, developer fee and set-asides not modeled`, "QCT / DDA: per the HUD 2026 status line (130% basis boost where designated)", "HDC construction-period mortgage rate: NOT PUBLISHED (OS states only the G-2 construction bond rates); planning band carried"].filter(Boolean),
    notes: [`bond test 25% of aggregate basis (P.L. 119-21, placed in service after 2025, 5%+ of basis from post-2025 bonds); NCF rules: 50%+ ELI/VLI, 15%+ homeless, average LIHTC AMI under 60%, DSCR 1.15; paid developer fee cap $50,000/unit for units 1-100`] });
  out.push({ name: "9% LIHTC (HPD / HCR competitive round)", units: lihtcUnits, lane: lane9, blockers: [
    "MISSING: 2027 HCR round dates (application due, TA session and site-control dates not found in an official source; the calendar gate cannot be confirmed)", "MISSING: LIHTC equity price (market figure, no sourced observation)"],
    notes: [lihtcUnits <= L9.hpd_ncf_subsidy_per_unit_9pct_under_120_units.max_units ? `HPD NCF 9% subsidy at under 120 units: $380,000-$420,000/unit by LIHTC share (Table 2)` : "120+ units: HPD NCF pairs 9% with under-120-unit projects only"] });
  // --- PBV, BCP, PILOT
  const pbvCap = Math.max(25, Math.floor(0.25 * lihtcUnits));
  lines.push(`PBV: OUT of this proforma: no open HPD PBV window (Summer and Fall 2025 cycles cancelled for lack of federal funding; Winter/Spring 2026 TBD, no dates) and no award on record for this deal · if awarded: cap is the greater of 25 units or 25% of units (24 CFR 983.56), up to 40% in tracts at or under 20% poverty = ${Math.min(pbvCap, lihtcUnits)} units here (25% case); rent to owner capped at 110% FMR / reasonable rent; 9+ PBV units bring Davis-Bacon: MISSING: Davis-Bacon premium (Nikko's cost figure)`);
  lines.push(`BCP credits: ${SP.bcp.note}. PILOT: ${SP.pilot.note}.`);

  const priced = out.filter((s) => s.be !== undefined);
  const best = priced.sort((a, b) => (b.be ?? -1) - (a.be ?? -1))[0];
  const floor = CFG.build_floor_psf;
  let verdict;
  if (!best) verdict = `NO PRICED STACK: ${out.map((s) => `${s.name}: ${s.blockers[0] || "?"}`).join("; ")}`;
  else verdict = best.be == null || best.be < floor
    ? `NO STACK CLEARS: best is ${best.name} (break-even ${best.be == null ? "none" : $(best.be) + "/SF"}, below the $${floor} floor); LIHTC stacks do not price until their market inputs are sourced`
    : `BEST: ${best.name}: recycles up to $${best.be.toFixed(2)}/SF, trapped ${best.trapped > 0 ? $(best.trapped) : "none"} at $${floor}; it carries the most hard cost of the stacks that price`;
  return { stacks: out, lines, verdict, best };
}

export function subsidyLines(R, fmt) {
  const L = [`SUBSIDY ROUTE (Job 9): ${R.verdict}`];
  for (const s of R.stacks) {
    if (s.be !== undefined) L.push(`  ${s.name}: ${s.units} units on ${Math.round(s.bsf).toLocaleString()} SF · ${(s.share * 100).toFixed(1)}% affordable at ${s.bandKey} (${TABLE}), 485-x ${s.o485} · stacked NOI ${$(s.stackedNOI)} · refi ${$(s.refi)} (${s.refiBinding}) · at $${CFG.build_floor_psf}/SF: total uses ${$(s.uses)}, ${s.trapped > 0 ? "traps " + $(s.trapped) : "clears by " + $(-s.trapped)}, cash flow after perm ${$(s.cashFlow)} · recycle break-even ${s.be == null ? "none" : "$" + s.be.toFixed(2) + "/SF"} · developer fee n/a (no program fee) · lane ${s.lane}${s.notes?.length ? " · " + s.notes.join("; ") : ""}`);
    else L.push(`  ${s.name}: does not price (${s.blockers.join("; ")})${s.notes?.length ? " · " + s.notes.join("; ") : ""} · lane ${s.lane}`);
  }
  return [...L, ...R.lines.map((l) => "  " + l)];
}

// ---------------- Job 11: full program inventory per deal ----------------
const kFHA = (rate) => { const r = rate / 12, n = SP.fha221d4.amort_years * 12; return 12 * r / (1 - Math.pow(1 + r, -n)); };
/** FHA 221(d)(4) vs the bank route, no estimated rate: the insured note rate at which FHA leaves no more cash trapped than the bank route.
 *  One construction-to-perm loan: lesser of 87% LTC and the 1.15x DSCR size at (note + 0.25% MIP) over 40 years; construction interest
 *  at the note rate on the same 55%-drawn / 14-month convention as the bank loan, plus MIP during construction. HUD fees not included. */
export function fhaThreshold(D) {
  const F = SP.fha221d4, C = CFG.construction_loan, hard = CFG.build_floor_psf;
  const bank = proforma({ ...D, hard }); const S = bank.uses - bank.financing;
  const fha = (rate) => { let loan = F.ltc_market * S;
    for (let i = 0; i < 60; i++) { const fin = loan * (rate * (C.build_months / 12) * C.avg_drawn + F.mip_annual * (C.build_months / 12)); const uses = S + fin;
      const dscrLoan = bank.stacked / F.dscr_market / kFHA(rate + F.mip_annual); loan = Math.min(F.ltc_market * uses, dscrLoan); }
    const uses = S + loan * (rate * (C.build_months / 12) * C.avg_drawn + F.mip_annual * (C.build_months / 12));
    return { loan, uses, trapped: uses - loan, binds: loan >= F.ltc_market * uses - 1 ? "87% LTC" : "1.15x DSCR" }; };
  // second deciding number: equity in during construction (FHA: uses - loan; bank: uses - construction loan)
  const g = (r) => fha(r).trapped - bank.cashIn; let a = 0.005, b = 0.20, cashInRate;
  if (g(a) > 0) cashInRate = null; else if (g(b) <= 0) cashInRate = b; else { for (let i = 0; i < 80; i++) { const m = (a + b) / 2; if (g(m) <= 0) a = m; else b = m; } cashInRate = a; }
  const extra = { cashInRate, bankCashIn: bank.cashIn };
  const target = bank.trapped, f = (r) => fha(r).trapped - target;
  let lo = 0.005, hi = 0.20; if (f(lo) > 0) return { ...extra, rate: null, bankTrapped: target, note: "on trapped cash FHA never wins: its 87% LTC caps proceeds below the bank route's refinance" };
  if (f(hi) <= 0) return { ...extra, rate: hi, bankTrapped: target, note: "FHA beats the bank route even at a 20% note rate" };
  for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (f(m) <= 0) lo = m; else hi = m; }
  const at = fha(lo); return { ...extra, rate: lo, bankTrapped: target, fhaLoan: at.loan, binds: at.binds };
}

export function inventoryLines(ctx) {
  // ctx: { units, unitsAff, inMIH, landmark, conversion, D }
  const L = ["PROGRAM INVENTORY (Job 11; coverage table bounty/data/program_coverage.md)"];
  const th = fhaThreshold(ctx.D);
  const pct = (r) => r == null ? "no rate" : (r * 100).toFixed(2) + "%";
  L.push(`  FHA 221(d)(4): MISSING: insured note rate (a market rate set at rate lock) · terms: +0.25% MIP, 87% LTC / 1.15x DSCR / 40 yr, non-recourse. Deciding numbers: less equity in during construction than the bank route (bank cash in $${Math.round(th.bankCashIn).toLocaleString()}) at a note rate at or below ${pct(th.cashInRate)}; less cash trapped after stabilization (bank traps ${th.bankTrapped > 0 ? "$" + Math.round(th.bankTrapped).toLocaleString() : "nothing"} at $${CFG.build_floor_psf}/SF) at ${pct(th.rate)}${th.note ? " (" + th.note + ")" : ""}`);
  const u = ctx.units;
  if (u <= 45) L.push(`  HPD NCP: qualifies on size (${u} units <= 45; up to $100,000/unit at 1% paid, no LIHTC needed), but the 2016 sheet states no affordability mix and NCP is not on HPD's current term-sheet list: does not price`);
  else L.push(`  HPD NCP: does not qualify (${u} units > 45)`);
  L.push(`  HPD NCF: ${ctx.unitsAff >= 120 ? "4% lane (120+ units)" : "9% lane only (under 120 units)"}; ELLA / Mix & Match (2020 sheets) superseded by NCF, never stacked with it or with NCP; all need LIHTC inputs: MISSING: LIHTC equity price (market figure, not sourced)`);
  L.push(`  FHLBNY AHP: 2027 round opens Feb 8, 2027 (max $80,000 per targeted unit, $2.5M per project); member participation agreement due Jan 8, 2027; rental targeting: at least 20% of units at or below 50% AMI (the 9% scenario's mix meets it); never an assumed award: priced only inside the 9% IF-AWARDED scenario`);
  L.push(`  Tax exemptions: 485-x priced above; 420-c and Article XI ride on LIHTC / HPD subsidy (not priced); 467-m n/a (${ctx.conversion ? "conversion lane: VERIFY" : "ground-up, not a conversion"}); PILOT none on record`);
  L.push(`  Credits: 45L and 179D terminated (after June 30, 2026); 48E solar expired for any project not begun by July 4, 2026; geothermal VERIFY; historic credits ${ctx.landmark ? "FLAGGED: lot carries a landmark / historic-district record" : "n/a (no landmark record)"}; BCP: ${ctx.dec == null ? "read not done (DEC remediation snapshot missing)" : ctx.dec.length ? "FLAGGED: DEC remediation site on this lot (" + ctx.dec.join(" | ") + "); treatment on a B2 route: " + SP.bcp_treatment.text + "; flag only, no cost assumed; credit amounts site-specific: MISSING: BCP credit amount (site-specific)" : "no DEC remediation (BCP / Superfund / ERP / VCP) site resolved to this lot (NYS DEC snapshot " + (ctx.decDate || "n/a") + "), so no BCP credit"}`);
  L.push(`  Lanes not in play for this deal: senior (SARA), supportive (SHLP, 15/15, ESSHI/HHAP), preservation (LAMP/PLP, CIF), conversion (467-m)`);
  L.push(`  Discretionary capital (not assumed): Bronx Borough President FY2028 capital, LOI + form due Jan 29, 2027, 5 PM; minimum request $500,000 per project and $35,000 per unit (${ctx.units} units: ${"$" + Math.max(500000, 35000 * ctx.units).toLocaleString("en-US")} minimum ask); City first lien, 2.5% admin + 15% contingency in TDC, green certification; needs an elected sponsor. Council FY2028 deadline NOT PUBLISHED`);
  L.push(`  Not priced: C-PACE (lender rate NOT PUBLISHED; cap 35% of stabilized value), NYC Acquisition Fund / CPC (rate NOT PUBLISHED) / LISC (2026 rates NOT PUBLISHED) / NYCEEC (rates from a secondary quote only), NYSERDA amounts, Con Edison (retrofit lane only)`);
  return { lines: L, fha: th };
}

// ---------------- Job 11 update (Muse sweep 2026-12-06) ----------------
const Cc = CFG.construction_loan, bankF = Cc.origination + Cc.rate * (Cc.build_months / 12) * Cc.avg_drawn;
const bis = (f, lo, hi) => { let a = lo, b = hi, fa = f(a); if (fa * f(b) > 0) return null; for (let i = 0; i < 80; i++) { const m = (a + b) / 2, fm = f(m); if (fa * fm <= 0) b = m; else { a = m; fa = fm; } } return (a + b) / 2; };

/** HAF construction layer on a priced B1 stack (no LIHTC, no bonds, 50+ units): one project loan up to 80% LTC and $30M (NYC);
 *  HCR share up to 50% and $15M at 3% paid; co-lender share at the planning-band construction convention; same refinance. */
export function hafRun(d, hard) {
  const H = SP.haf, r = proforma({ ...d, hard }), S = r.uses - r.financing;
  let uses = S, L = 0, hcr = 0;
  for (let i = 0; i < 60; i++) { L = Math.min(H.combined_ltc_max * uses, H.nyc_total_max); hcr = Math.min(H.hfa_participation_max_share * L, H.nyc_hcr_component_max);
    uses = S + hcr * H.hcr_paid_rate * (Cc.build_months / 12) * Cc.avg_drawn + (L - hcr) * bankF; }
  return { uses, loan: L, hcr, cashIn: uses - L, trapped: uses - r.refi, refi: r.refi, bankTrapped: r.trapped, bankCashIn: r.cashIn, equityOk: (uses - L) >= H.min_equity_pct_tdc * uses - 1 };
}
export const hafBreakeven = (d) => { const f = (h) => hafRun(d, h).trapped; return f(0) > 0 ? null : bis(f, 0, 1000); };

/** 9% LIHTC SCENARIO (if awarded; never an assumed award): 100% affordable at 20% of units at 50% AMI and 80% at 60% (HOME/LIHTC table;
 *  avg 58%, meets HCR's 20-80% bands, HTF's 80% NYC cap and AHP's 20%-at-50% rental test). Sources: DSCR 1.15 perm at the bank-rule perm
 *  terms, LIHTC equity at the NYC OBSERVED 9% price (lihtc_equity.price_9pct, Melrose Concourse Dec 2025) on eligible basis (TDC less land and closing, no QCT/DDA boost: tract status not pulled), capped
 *  at HCR's $35,000/unit and $2.8M/project annual; HTF $140,000/unit to $10.5M; AHP $80,000/unit to $2.5M (separate gate). */
/** Job 16: the equity price is NYC observed or MISSING; a MISSING price stops the scenario, it is never filled from a national survey. */
export const EQ_MISSING = (t) => `MISSING: ${t}% LIHTC equity price (NYC observed only; ${t === "4" ? "no NYC 4% closing documents both equity and credit amount" : "no documented NYC 9% closing"}; national survey averages removed under the Job 16 rule)`;
export const eqLabel = (t) => { const E = SP.lihtc_equity, o = E[`observations_${t}pct`]; return E[`price_${t}pct`] == null ? EQ_MISSING(t) : `$${E[`price_${t}pct`]} NYC OBSERVED (${o.map((d) => d.deal.split(" (")[0] + ", " + (d.equity_source.match(/[A-Z][a-z]{2} \d+, \d{4}/) || [""])[0]).join("; ")}; ${o.length} deal${o.length > 1 ? "s" : ""})`; };
export function nineRun(x, mix, bsf, hard, noFee = false) {
  const u = mix.reduce((t, [, n]) => t + n, 0), E = SP.lihtc_equity, H9 = SP.hcr_9pct_2026, HT = SP.htf, A = SP.ahp;
  let rent = 0, miss = [];
  for (const [br, n] of mix) { for (const [b, w] of [[50, 0.2], [60, 0.8]]) { const v = amiRent("HOME-LIHTC 2026", String(b), br); if (v.missing) miss.push(`${br} ${b}%`); else rent += n * w * v.rent; } }
  if (miss.length) return { missing: `MISSING: HOME/LIHTC rent cells (${miss.join(", ")})` };
  if (E.price_9pct == null) return { missing: EQ_MISSING("9") };
  const noi = rent * 12 * (1 - CFG.vacancy) - u * (CFG.opex_per_unit + CFG.taxes_per_unit_stacked);
  const S0 = x.price * (1 + CFG.closing_pct_of_price) + hard * bsf * (1 + CFG.soft_pct_of_hard + CFG.carry_pct_of_hard);
  const tdc = S0 / (1 - Cc.max_ltc_of_total_uses * bankF);
  const basis = tdc - x.price * (1 + CFG.closing_pct_of_price);
  const credit = Math.min(Math.min(basis * BB(x), SP.qap_2026.basis_cap_9pct * u) * SP.lihtc_9pct.credit_rate, H9.per_unit_max_annual_nyc * u, H9.per_project_max_annual_nyc);   // QAP Feb 23, 2026 basis cap $300,000/unit
  const fee = H9.allocation_fee_pct_of_annual * credit, uses = tdc + fee;
  const perm = noi / 1.15 / permK, htf = Math.min(HT.per_unit_max_nyc * u, HT.per_project_max_nyc), ahp = Math.min(A.per_targeted_unit_max * u, A.per_project_max);
  const acq = x.price * (1 + CFG.closing_pct_of_price), dfee = noFee ? { total: 0, paid: 0, deferred: 0, cut: 0, rec: 0, defCap: 0 } : devFee(u, tdc, acq, 0, noi - perm * permK, "hcr9");
  const credit2 = Math.min(Math.min((basis + dfee.rec) * BB(x), SP.qap_2026.basis_cap_9pct * u) * SP.lihtc_9pct.credit_rate, H9.per_unit_max_annual_nyc * u, H9.per_project_max_annual_nyc);
  const equity = credit2 * 10 * E.price_9pct, eqFee = equity - credit * 10 * E.price_9pct, uses2 = tdc + H9.allocation_fee_pct_of_annual * credit2 + dfee.rec;
  const need = Math.max(0, uses2 - perm - dfee.deferred);     // subsidy the deal needs after its perm loan and deferred fee; credits / HTF are sized to need (IRC §42(m)(2)), never to cash out
  return { units: u, noi, uses: uses2, credit: credit2, equity, eqFee, fee: dfee, perm, htf, ahp, need, cap: equity + htf, capA: equity + htf + ahp, gap: need - equity - htf, gapAHP: need - equity - htf - ahp };
}
export const nineBreakeven = (x, mix, bsf, key = "gap", noFee = false) => { const lo = CFG.build_floor_psf, f = (h) => nineRun(x, mix, bsf, h, noFee)[key]; return nineRun(x, mix, bsf, lo, noFee).missing || f(lo) > 0 ? null : bis(f, lo, 3000); };

/** 4% LIHTC + HDC BOND SCENARIO (as-of-right credits; subject to HDC bond allocation and the 25% bond test). Same income as the 9%
 *  scenario (20% at 50% / 80% at 60% AMI, HOME/LIHTC 2026). Sources: HDC senior perm at the latest published rate (2026 Series K/L/M
 *  final OS dated Dec 9, 2026, read 2026-12-16; Preliminary OS Dec 2, 2026 swapped in 2026-12-13 from G/H June 11, 2026; Bronx 7.000%-7.100%) sized at 1.15x DSCR (NCF rule); 4% equity at lihtc_equity.price_4pct (MISSING until an NYC 4% closing documents equity and credits) on eligible basis (no
 *  QCT/DDA boost); HDC second at 1% up to $65,000/unit and $20M (100+ units). NCF subsidy is not in this scenario: under 120 units it is an unpriced case-by-case option (Table 2 publishes no 4% figure there); at 120+ units it prices as the NCF routes.
 *  Construction rate MISSING in the OS: carried at the planning-band convention. HDC 1% commitment fee in uses. */
const k40 = (rate) => { const r = rate / 12, n = SP.hdc_nc.term_sheet.first_amort_years * 12; return 12 * r / (1 - Math.pow(1 + r, -n)); };
/** DEVELOPER FEE (tax-credit deals only): HPD QAP §IX cap = 15% of improvement costs (excluding fee, reserves, syndication) + 10% of
 *  acquisition. Paid share: NCF Table 4 schedule ($50,000/unit to 100, $20,000 to 250, $10,000 above) on NCF routes; NOT PUBLISHED on an
 *  HDC-only 4% deal and on the HCR 9% path, so priced fully deferred there. Deferred fee is a source only up to 15 years of cash flow after
 *  all debt service (HPD / NCF rule); any excess is not recognized. The recognized fee goes into uses and eligible basis. */
/** QCT / DDA basis boost (IRC §42(d)(5)(B)): 130% of eligible basis where the lot is in a 2026 HUD QCT or Small DDA (x.qctdda from the
 *  snapshot). Applied before the QAP per-unit basis caps. No status on record = no boost (never assumed). */
const BB = (x) => (x && x.qctdda && (x.qctdda.qct === "Y" || x.qctdda.dda === "Y") ? 1.3 : 1);
export const boostLine = (x) => !x || !x.qctdda ? "MISSING: QCT / DDA status (the HUD 2026 snapshot step is added and has not landed): no basis boost applied"
  : `QCT / DDA (HUD 2026, effective Jan 1, 2026): tract ${x.qctdda.tract_geoid || "n/a"} ${x.qctdda.qct === "Y" ? "IS" : "is not"} a Qualified Census Tract; ZCTA ${x.qctdda.dda === "Y" ? x.qctdda.dda_zcta + " IS a Small DDA" : "not a Small DDA"} · ${BB(x) > 1 ? "130% eligible-basis boost APPLIED to every 4% / 9% line (IRC §42(d)(5)(B)), before the QAP per-unit basis caps" : "no basis boost"}`;
export function devFee(u, tdcNoFee, acq, reserves, cashFlow, mode) {
  const D = SP.developer_fee, total = D.cap_improvement * Math.max(0, tdcNoFee - acq - reserves) + D.cap_acquisition * acq;
  let sched = 0; if (mode === "ncf") { let left = u, prev = 0; for (const [hi, per] of D.ncf_paid_schedule) { const n = hi == null ? left : Math.min(left, hi - prev); sched += Math.max(0, n) * per; left -= Math.max(0, n); prev = hi ?? prev; if (left <= 0) break; } }
  const paid = Math.min(total, sched), defCap = D.deferred_years * Math.max(0, cashFlow), deferred = Math.min(total - paid, defCap);
  return { total, paid, deferred, cut: total - paid - deferred, rec: paid + deferred, defCap, mode };
}
export function fourRun(x, mix, bsf, hard, rate = SP.hdc_nc.first_mortgage_rate.bronx_high, pw = false, noFee = false) {
  const u = mix.reduce((t, [, n]) => t + n, 0), E = SP.lihtc_equity, HN = SP.hdc_nc, F = HN.first_mortgage_rate, T = HN.term_sheet, Q = SP.qap_2026;
  let rent = 0, miss = [];
  for (const [br, n] of mix) { for (const [b, w] of [[50, 0.2], [60, 0.8]]) { const v = amiRent("HOME-LIHTC 2026", String(b), br); if (v.missing) miss.push(`${br} ${b}%`); else rent += n * w * v.rent; } }
  if (miss.length) return { missing: `MISSING: HOME/LIHTC rent cells (${miss.join(", ")})` };
  if (E.price_4pct == null) return { missing: EQ_MISSING("4") };
  const noi0 = rent * 12 * (1 - CFG.vacancy) - u * (CFG.opex_per_unit + CFG.taxes_per_unit_stacked);
  const S0 = x.price * (1 + CFG.closing_pct_of_price) + hard * bsf * (1 + CFG.soft_pct_of_hard + CFG.carry_pct_of_hard);
  const elig = u >= T.min_units_program ? "eligible" : u >= T.case_by_case_min_units ? "case-by-case" : "none";
  const hdc2raw = elig === "none" ? 0 : Math.min(HN.second_mortgage_per_unit_max * u, HN.second_mortgage_project_max);
  let tdc = S0 / (1 - Cc.max_ltc_of_total_uses * bankF), perm = 0, hc = { uses: 0, noiOff: 0, bond: 0 }, noi = noi0;
  for (let i = 0; i < 30; i++) {
    hc = hdcCosts(u, perm, tdc - x.price * (1 + CFG.closing_pct_of_price), rent * 12); noi = noi0 - hc.noiOff;
    perm = Math.max(0, Math.min((noi / 1.15 - 0.01 * hdc2raw) / k40(rate), T.first_ltv_max * noi / CFG.exit_cap));   // 1.15x on all financing; 80% LTV
    tdc = S0 / (1 - Cc.max_ltc_of_total_uses * bankF) + F.commitment_fee_pct * perm + hc.uses;
  }
  const basis = tdc - x.price * (1 + CFG.closing_pct_of_price), capU = pw ? Q.basis_cap_4pct_prevailing_wage : Q.basis_cap_4pct_no_prevailing_wage;
  const credit = Math.min(basis * BB(x), capU * u) * SP.lihtc_4pct.credit_rate, equity = credit * 10 * E.price_4pct;
  const hdc2 = Math.max(0, Math.min(hdc2raw, T.overall_ltc_max * tdc - perm));   // 90% LTC overall cap on first + second
  const lim = SP.nys_home.per_unit_cap; let home = 0; for (const [br, n] of mix) home += n * (lim[br] ?? lim["4BR"]);
  const acq = x.price * (1 + CFG.closing_pct_of_price), fee = noFee ? { total: 0, paid: 0, deferred: 0, cut: 0, rec: 0, defCap: 0 } : devFee(u, tdc, acq, hc.uses, noi - perm * k40(rate) - 0.01 * hdc2, "hdc");
  const credit2 = Math.min((basis + fee.rec) * BB(x), capU * u) * SP.lihtc_4pct.credit_rate, equity2 = credit2 * 10 * E.price_4pct, uses = tdc + fee.rec;
  const need = Math.max(0, uses - perm);
  return { elig, units: u, noi, uses, perm, credit: credit2, equity: equity2, eqFee: equity2 - equity, fee, hdc2, home, need, cap: equity2 + hdc2 + fee.deferred, gap: need - equity2 - hdc2 - fee.deferred, rate, hdcUses: hc.uses, bond: hc.bond, capBinds: basis + fee.rec > capU * u };
}
export const fourBreakeven = (x, mix, bsf, rate, pw = false, noFee = false) => { const lo = CFG.build_floor_psf, f = (h) => fourRun(x, mix, bsf, h, rate, pw, noFee).gap; return fourRun(x, mix, bsf, lo, rate, pw, noFee).missing || f(lo) > 0 ? null : bis(f, lo, 3000); };

// ---------------- DATED-SHEET scenarios (Nikko's latest-published-sheet rule, 2026-12-07) ----------------
const BANDS_T = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130];
/** Rent at an HPD underwriting tier (27/47/57%...) from HPD's 2025 Affordable Monthly Rents table: the next band up, scaled by tier/band
 *  (the table is linear in AMI: rent = 30% of income at the band). Exact derivation from the official table, no estimate. */
function tierRent(tier, br) { const band = BANDS_T.find((b) => b >= tier); const v = amiRent("HPD AMR 2025", String(band), br); return v.missing ? v : { rent: v.rent * tier / band }; }
/** HDC New Construction costs the audit found unheld (Nov 2024 sheet, published Jan 2025): bond amount = the larger of the HDC first and 25%
 *  of aggregate basis (QAP 2026 25% test); 1.50% costs of issuance, 50 bp first-year MIP, NYS bond issuance charge 0.35% over $20M, $1,000/unit
 *  capitalized operating reserve (uses); $400/unit/yr replacement reserve and the LIHTC monitoring fee (0.75% of max annual LIHTC rent,
 *  capped $12,500 at <=150 units / $17,500 above, + $100/building) off NOI. LTV: HDC first <= 80% of value (NOI / engine exit cap). */
function hdcCosts(u, first, basis, lihtcRentAnnual) {
  const H = SP.hdc_nc.audit_2026_12_07, bond = Math.max(first, H.bond_test_share * basis);
  const uses = bond * (H.costs_of_issuance + H.mip_first_year + (bond > 20e6 ? H.nys_bond_issuance_charge : 0)) + H.operating_reserve_per_unit * u;
  const noiOff = H.replacement_reserve_per_unit_yr * u + Math.min(H.tc_monitoring_pct * lihtcRentAnnual, u <= 150 ? H.tc_monitoring_cap_150 : H.tc_monitoring_cap_over) + H.tc_monitoring_per_building;
  return { uses, noiOff, bond };
}
/** tiers: [[tierAMI, share, subsidyPerUnit, lihtc]]; first: {rate, years, hdc}; lihtc: "4" | "9" | false; pw: prevailing-wage election (4% basis cap). */
export function sheetRun(x, mix, bsf, hard, S) {
  const u = mix.reduce((t, [, n]) => t + n, 0), miss = [];
  let rent = 0, lRent = 0;
  for (const [br, n] of mix) for (const [t, w, , l] of S.tiers) { const v = tierRent(t, br); if (v.missing) miss.push(`${br} ${t}%`); else { rent += n * w * v.rent; if (l) lRent += n * w * v.rent; } }
  if (miss.length) return { missing: `MISSING: HPD rent cells (${miss.join(", ")})` };
  if (S.lihtc && SP.lihtc_equity[`price_${S.lihtc}pct`] == null) return { missing: EQ_MISSING(S.lihtc) };
  let noi = rent * 12 * (1 - CFG.vacancy) - u * (CFG.opex_per_unit + CFG.taxes_per_unit_stacked);
  const S0 = x.price * (1 + CFG.closing_pct_of_price) + hard * bsf * (1 + CFG.soft_pct_of_hard + CFG.carry_pct_of_hard);
  const HN = SP.hdc_nc, Q = SP.qap_2026;
  const kk = (r, yrs) => { const m = r / 12; return 12 * m / (1 - Math.pow(1 + m, -yrs * 12)); };
  let tdc = S0 / (1 - Cc.max_ltc_of_total_uses * bankF), hc = { uses: 0, noiOff: 0, bond: 0 }, first = 0, soft = 0;
  const sub = u * S.tiers.reduce((t, [, w, h]) => t + w * h, 0);
  const hdc2 = S.first.hdc ? Math.min(HN.second_mortgage_per_unit_max * u, HN.second_mortgage_project_max) : 0;
  for (let i = 0; i < 30; i++) {           // fixed point: HDC costs depend on the first, the first on NOI after reserves
    const basis0 = tdc - x.price * (1 + CFG.closing_pct_of_price);
    if (S.first.hdc) hc = hdcCosts(u, first, basis0, lRent * 12);
    const n2 = noi - hc.noiOff;
    soft = sub + hdc2;
    first = Math.max(0, (n2 / 1.15 - 0.01 * soft) / kk(S.first.rate, S.first.years));
    if (S.first.hdc) first = Math.min(first, HN.term_sheet.first_ltv_max * n2 / CFG.exit_cap);
    tdc = S0 / (1 - Cc.max_ltc_of_total_uses * bankF) + hc.uses + (S.first.hdc ? HN.first_mortgage_rate.commitment_fee_pct * first : 0);
    if (first + soft > 0.9 * tdc) soft = Math.max(0, 0.9 * tdc - first);
  }
  const lihtcShare = S.tiers.reduce((t, [, w, , l]) => t + (l ? w : 0), 0), basis = tdc - x.price * (1 + CFG.closing_pct_of_price);
  let credit = 0, fee = 0, price = 0, capBinds = false;
  if (S.lihtc === "4") { const cap = (S.pw ? Q.basis_cap_4pct_prevailing_wage : Q.basis_cap_4pct_no_prevailing_wage) * u; capBinds = basis * BB(x) > cap; credit = SP.lihtc_4pct.credit_rate * Math.min(basis * BB(x), cap) * lihtcShare; price = SP.lihtc_equity.price_4pct; }
  if (S.lihtc === "9") { const cap = Q.basis_cap_9pct * u, H9 = SP.hcr_9pct_2026; capBinds = basis * BB(x) > cap; credit = Math.min(SP.lihtc_9pct.credit_rate * Math.min(basis * BB(x), cap) * lihtcShare, H9.per_unit_max_annual_nyc * u, H9.per_project_max_annual_nyc); fee = H9.allocation_fee_pct_of_annual * credit; price = SP.lihtc_equity.price_9pct; }
  const acq = x.price * (1 + CFG.closing_pct_of_price);
  const dfee = !S.lihtc || S.noFee ? { total: 0, paid: 0, deferred: 0, cut: 0, rec: 0, defCap: 0 } : devFee(u, tdc, acq, hc.uses, noi - hc.noiOff - first * kk(S.first.rate, S.first.years) - 0.01 * soft, S.ncf ? "ncf" : S.lihtc === "9" ? "hcr9" : "hdc");
  const eq0 = credit * 10 * price;
  if (dfee.rec) { const b2 = basis + dfee.rec;
    if (S.lihtc === "4") { const cap = (S.pw ? Q.basis_cap_4pct_prevailing_wage : Q.basis_cap_4pct_no_prevailing_wage) * u; capBinds = b2 * BB(x) > cap; credit = SP.lihtc_4pct.credit_rate * Math.min(b2 * BB(x), cap) * lihtcShare; }
    if (S.lihtc === "9") { const cap = Q.basis_cap_9pct * u, H9 = SP.hcr_9pct_2026; capBinds = b2 * BB(x) > cap; credit = Math.min(SP.lihtc_9pct.credit_rate * Math.min(b2 * BB(x), cap) * lihtcShare, H9.per_unit_max_annual_nyc * u, H9.per_project_max_annual_nyc); fee = H9.allocation_fee_pct_of_annual * credit; } }
  const softCap = Math.max(soft, Math.min(sub + hdc2, 0.9 * (tdc + dfee.rec) - first));   // subsidy sized to need within the 90% LTC cap
  const equity = credit * 10 * price, uses = tdc + fee + dfee.rec;
  return { units: u, noi: noi - hc.noiOff, uses, first, sub: Math.min(sub, softCap), hdc2: Math.max(0, softCap - Math.min(sub, softCap)), equity, eqFee: equity - eq0, fee: dfee, credit, capBinds, hdcUses: hc.uses, bond: hc.bond, gap: uses - first - softCap - equity - dfee.deferred };
}
// searched from the build floor up: below it the 90% LTC cap makes the gap non-monotonic (land-only TDC)
export const sheetBreakeven = (x, mix, bsf, S) => { const lo = CFG.build_floor_psf, f = (h) => sheetRun(x, mix, bsf, h, S).gap; return sheetRun(x, mix, bsf, lo, S).missing || f(lo) > 0 ? null : bis(f, lo, 3000); };
/** NCF Table 2 routes (July 2025, settled by Muse's visual read of p.5): 4% LIHTC >= 120 units / 9% LIHTC < 120 units; the other two cells are
 *  NOT PUBLISHED. ELLA Option 100% LIHTC (50% target average AMI) and Mixed Income Option 60% LIHTC (60% target): minimum-compliance mixes from
 *  NCF's floors (50% ELI/VLI, 15% homeless, max four tiers), rents at NCF's underwritten tiers (27/47/57/77%) from HPD's 2025 table.
 *  Every unit gets the same subsidy (NCF). 4%: HDC first + HDC second + the HDC costs above. 9%: private first at the bank-rule perm. */
const feeLine = (tag, q, be, be0, how) => { const m = (v) => "$" + Math.round(v).toLocaleString(), f = q.fee;
  return `    DEVELOPER FEE, ${tag} (HPD QAP §IX: 15% of improvement costs + 10% of acquisition; tax-credit deals only): at $${CFG.build_floor_psf}/SF total ${m(f.total)} · paid ${how === "ncf" ? m(f.paid) + " (NCF Table 4: $50,000/unit to 100 units, $20,000 to 250, $10,000 above; 25% closing / 25% TCO / 50% conversion)" : "NOT PUBLISHED for this path (" + (how === "hdc" ? "HDC releases up to 10% of the paid fee at closing" : "MISSING: HCR's own developer-fee schedule for its rounds (HCR Capital Programs Manual not read; the QAP cap is applied)") + "), so priced fully deferred"} · deferred ${m(f.deferred)} (a source only up to 15 years of cash flow after debt service: ${m(f.defCap)})${f.cut > 1 ? " · " + m(f.cut) + " NOT RECOGNIZED (above the 15-year cash-flow test)" : ""} · in eligible basis: ${q.eqFee >= 0 ? "+" : ""}${m(q.eqFee)} credit equity${q.capBinds ? " (basis cap binding)" : ""}${how !== "hcr9" ? "; HPD may require removing deferred fee from basis on 4% deals" : ""} · covered up to ${be == null ? "none" : "$" + be.toFixed(2) + "/SF"} with the fee vs ${be0 == null ? "none" : "$" + be0.toFixed(2) + "/SF"} without · developer's take at break-even: paid ${how === "ncf" ? "fee in cash per the schedule" : "NOT PUBLISHED"} + deferred fee from cash flow`; };
export function datedSheetLines(x, R) {
  const D = SP.dated_sheets, F = SP.hdc_nc.first_mortgage_rate, fl = CFG.build_floor_psf, L = [], best = R.best?.be ?? null, T2 = SP.ncf.table2;
  const money = (v) => (v < 0 ? "-$" : "$") + Math.round(Math.abs(v)).toLocaleString();
  const uA = x.mixAff.reduce((t, [, n]) => t + n, 0), big = uA >= 120, hdcOk = uA >= SP.hdc_nc.term_sheet.case_by_case_min_units;
  const opts = { ELLA: { label: "ELLA Option (100% LIHTC, 50% target AMI)", key: "ella_100", tiers: (s) => [[27, 0.25, s, true], [47, 0.25, s, true], [57, 0.5, s, true]], mix: "25% at the 27% tier (15% homeless + 10% ELI; homeless rents at the 27% tier, no rental assistance assumed), 25% at 47%, 50% at 57%" },
    MIXED: { label: "Mixed Income Option (60% LIHTC, 60% target AMI)", key: "mixed_60", tiers: (s) => [[27, 0.25, s, true], [47, 0.25, s, true], [57, 0.1, s, true], [77, 0.4, s, false]], mix: "25% at 27% (15% homeless + 10% ELI), 25% at 47%, 10% at 57% (LIHTC 60%) + 40% at the 77% tier (80% AMI band; average 58%)" } };
  R.dated = {};
  for (const [k, o] of Object.entries(opts)) {
    const row = T2[o.key], col = big ? "4pct_120_plus" : "9pct_under_120", s = row[col];
    const avgAmi = o.tiers(0).reduce((a, [t, w]) => a + w * (t + 3), 0);   // underwriting tier X7 = income band X+3 0
    const eqLine = (tdc) => { const R0 = SP.ncf.gates.sponsor_equity_rule, over = Math.max(0, avgAmi - R0.threshold_avg_ami); return `sponsor equity (NCF): average AMI ${avgAmi.toFixed(0)}%${over ? `, ${over.toFixed(0)} points over 60%: required ${money(R0.pct_of_tdc_per_point * over * tdc)} (0.25% of TDC per point; a below-market land price can satisfy up to 50% of it)` : ", at or under 60%: none required (a below-market land price could satisfy up to 50% of any requirement)"}`; };
    const acqLine = `acquisition: HPD recognizes the lesser of the price and appraised value, never rezoning uplift; MISSING: appraised value (per deal; the line carries ${money(x.price)})`;
    const head = `  NCF ${o.label} (HPD NCF term sheet July 2025, Table 2 column "${big ? "4% LIHTC, >= 120 units" : "9% LIHTC, < 120 units"}": ${money(s)}/unit; the ${big ? "9% / 120+ unit" : "4% / under-120-unit"} cell is NOT PUBLISHED)`;
    if (big) {
      const run = (pw, noFee = false) => { const S = { tiers: o.tiers(s), first: { rate: F.bronx_high, years: SP.hdc_nc.term_sheet.first_amort_years, hdc: true }, lihtc: "4", pw, ncf: true, noFee }; return [sheetRun(x, x.mixAff, x.bsfAff, fl, S), sheetBreakeven(x, x.mixAff, x.bsfAff, S)]; };
      const [q, be] = run(false), [qp, beP] = run(true), [, be0] = run(false, true);
      R.dated[k] = { be, beP, be0, fee: q.fee, eqFee: q.eqFee, path: "4%" };
      if (q.missing) { L.push(`${head}: 4% route does not price (${q.missing})`); continue; }
      L.push(`${head}: ${q.units} units, mix ${o.mix} · 4% LIHTC + HDC: first ${money(q.first)} at ${(F.bronx_high * 100).toFixed(3)}% (${F.vintage} ${F.swap ? F.swap.route_line : F.label}), 30/30, 1.15x on all financing, 80% LTV on NOI / ${(CFG.exit_cap * 100).toFixed(2)}% (engine cap convention), 90% LTC · NCF ${money(q.sub)} + HDC second ${money(q.hdc2)} at 1% paid in perm (cap $65,000/unit, $20M/project) · ${eqLine(q.uses)} · ${acqLine} · HDC costs ${money(q.hdcUses)} (1.50% COI, 50 bp MIP${q.bond > 20e6 ? ", 0.35% NYS charge" : ""} on ${money(q.bond)} bonds, $1,000/unit reserve; $400/unit/yr replacement + monitoring fee off NOI) · equity ${money(q.equity)} at ${eqLabel("4")} · 25% bond test · at $${fl}/SF ${q.gap > 0 ? "short " + money(q.gap) : "covered (sized to need)"} · covered up to ${be == null ? "no hard cost" : "$" + be.toFixed(2) + "/SF"} without prevailing wage (basis cap $525,000/unit${q.capBinds ? ", BINDING" : ", not binding"}); ${beP == null ? "none" : "$" + beP.toFixed(2) + "/SF"} electing prevailing wage (cap $675,000/unit${qp.capBinds ? ", BINDING" : ", not binding"}), MISSING: prevailing-wage cost premium (Nikko's figure) vs best market stack $${best == null ? "none" : best.toFixed(2)} · BORROWER: HDFC vehicle required, alone or in partnership with a for-profit developer, + track record or JV (NCF) · not modeled: Our Space costs`);
      L.push(feeLine(`NCF ${k} 4%`, q, be, be0, "ncf"));
    } else {
      const S = { tiers: o.tiers(s), first: { rate: CFG.refi.perm_rate, years: CFG.refi.amort_years, hdc: false }, lihtc: "9", ncf: true };
      const q = sheetRun(x, x.mixAff, x.bsfAff, fl, S), be = sheetBreakeven(x, x.mixAff, x.bsfAff, S), be0 = sheetBreakeven(x, x.mixAff, x.bsfAff, { ...S, noFee: true });
      R.dated[k] = { be, be0, fee: q.fee, eqFee: q.eqFee, path: "9%" };
      L.push(`${head}: ${q.units} units · 4% path: NCF subsidy: available in principle on this route; HPD publishes no per-unit figure for 4% projects under 120 units (Table 2 prices 4% at 120+ units and 9% under 120), so any award is case-by-case with HPD and is NOT priced in this scenario · 9% path (IF AWARDED, competitive), MISSING: 2027 HCR dates (not published): mix ${o.mix} · private first ${money(q.first)} at the bank-rule perm (${(CFG.refi.perm_rate * 100).toFixed(2)}%, ${CFG.refi.amort_years}-yr; no HDC bonds on a 9% deal), 1.15x on all financing, 90% LTC · NCF ${money(q.sub)} · ${eqLine(q.uses)} · ${acqLine} · 9% credits ${money(q.credit)}/yr (basis cap $300,000/unit, QAP Feb 23, 2026${q.capBinds ? ", BINDING" : ""}; HCR $35,000/unit, $2.8M/project) x 10 at ${eqLabel("9")} = ${money(q.equity)} · at $${fl}/SF ${q.gap > 0 ? "short " + money(q.gap) : "covered (sized to need)"} · covered up to ${be == null ? "no hard cost" : "$" + be.toFixed(2) + "/SF"} vs best market stack $${best == null ? "none" : best.toFixed(2)} · BORROWER: HDFC vehicle required, alone or in partnership with a for-profit developer, + track record or JV (NCF) · not modeled: Our Space costs`);
      L.push(feeLine(`NCF ${k} 9%`, q, be, be0, "ncf"));
    }
    if (!hdcOk && big) L.push(`  (note: under HDC's 50-unit floor)`);
  }
  L.push(`  Superseded (dated sheets, terms per the agencies' published sheets; not on the current index: confirm availability before relying): HPD's ELLA and Mix & Match sheets (3.10.2020) by NCF (July 2025), which carries ELLA Options and a Mixed Income Option as Table 2 tiers (audit §0.11); HDC's stand-alone ELLA ($15M) and Mix & Match (02/28/2018, $75,000/unit, $15M) sheets by the HDC New Construction sheet (Nov 2024 / Jan 2025)`);
  // NCP: reference only (Muse audit 2026-12-07: unusable as documented); the cap conflict is stated, never resolved
  { const N = D.ncp_hpd, mixS = x.mixStd, uS = mixS ? mixS.reduce((t, [, n]) => t + n, 0) : 0, lab = "terms per HPD's published sheet dated 06/21/2016; not on the agency's current index: confirm availability before relying";
    const cnt = `${uS} units on the standard tier, ${uA} on the qualifying affordable tier (an all-affordable NCP building would use the affordable tier)`;
    const conflict = (n) => n > 30 && n <= 45 ? `CAP CONFLICT UNRESOLVED: ${n} units is over the 30-unit cap on HPD's current NCP page and under the 45-unit cap in the 2016 sheet; neither document supersedes the other` : n > 45 ? `${n} units is over both caps (30 on HPD's page, 45 in the 2016 sheet)` : `${n} units is under both caps (30 on HPD's page, 45 in the 2016 sheet)`;
    if (!mixS) L.push(`  NCP (${lab}): not priced: no standard-tier unit mix`);
    else { const S = { tiers: [[57, 1, N.subsidy_per_unit, false]], first: { rate: CFG.refi.perm_rate, years: CFG.refi.amort_years, hdc: false }, lihtc: false }, q = sheetRun(x, mixS, x.bsfStd, fl, S);
      R.dated.ncp = { cashIn: q.gap, uS, uA };
      L.push(`  NCP (${lab}), REFERENCE ONLY, not a usable route: a pure-NCP deal earns no developer fee (sheet: fee only with tax credits or fee-allowing subsidy) · ${cnt} · affordable tier: ${conflict(uA)} · standard tier: ${conflict(uS)} · standard-tier reference at the sheet's terms (HPD $100,000/unit at 1%, private first at the bank-rule perm, 1.15x on all financing, 90% LTC, 95% combined LTV): at $${fl}/SF ${money(q.gap)} stays in (TDC ${money(q.uses)}) vs the best market stack ${R.best?.trapped == null ? "n/a" : R.best.trapped > 0 ? "trapping " + money(R.best.trapped) : "clearing by " + money(-R.best.trapped)} · BORROWER: HDFC required, for-profits eligible in partnership`); } }
  return L;
}

export function updateLines(x, R) {
  const L = [], money = (v) => (v < 0 ? "-$" : "$") + Math.round(Math.abs(v)).toLocaleString(), fl = CFG.build_floor_psf;
  L.push(`    DEVELOPER FEE, market stacks (485-x / UAP / MIH) and HAF: no program fee cap applies: the QAP §IX cap governs tax-credit projects only; HAF's term sheet states no fee rule (NOT PUBLISHED); on these routes the developer's return is the recycled cash and the building it keeps`);
  L.push(`  ${boostLine(x)}`);
  { const s0 = amiRent("HPD AMR 2025", "60", "0BR"), s1 = amiRent("HPD AMR 2025", "60", "1BR"), r = !s0.missing && !s1.missing ? s0.rent / s1.rent : null;
    const hhf = r == null ? null : Math.abs(r - 0.7 / 0.75) < 0.002 ? "0.7" : Math.abs(r - 0.6 / 0.75) < 0.002 ? "0.6" : null;
    L.push(`  IH studio-rent basis (UAP / MIH lines): ${hhf === "0.7" ? "HPD 2025 AMI at the 0.7 household factor, the election HPD allows until the 2027 AMI is adopted; the alternative is the 2026 AMI at 0.6, which lowers studio rents" : hhf === "0.6" ? "HPD 2026 AMI at the 0.6 household factor" : "MISSING: studio household factor (the rent table's studio / 1BR ratio matches neither 0.7 nor 0.6)"} (HPD Inclusionary Housing page, read 2026-12-08)`); }
  { const G = (id) => SP.inventory.find((p) => p.id === id)?.borrower_gate ?? "NOT PUBLISHED";
    L.push(`  BORROWER GATES BY ROUTE (audit 2026-12-07; the HDFC requirement attaches only to HPD city capital): market stacks (485-x / UAP / MIH): ${G("485x").split(" (")[0]} · HAF: ${G("haf")} · HDC New Construction (4% route): ${G("hdc_nc").split(" (audit")[0]} · 4% LIHTC: ${G("lihtc4")} · 9% LIHTC: ${G("lihtc9")} · NCF: ${G("ncf")} · NCP: ${G("ncp")} · NYS HOME: ${G("nys_home")} · NYCAF: ${G("nycaf")}`); }
  // HAF on each priced zoning-program stack
  for (const s of R.stacks.filter((s) => s.be !== undefined && s.units >= SP.haf.min_units)) {
    const d = s.d, h = hafRun(d, fl), be = hafBreakeven(d);
    s.haf = { be, ...h };
    L.push(`  HAF construction layer on ${s.name}: project loan ${money(h.loan)} (HCR share ${money(h.hcr)} at 3%), 80% LTC / $30M cap · cash in ${money(h.cashIn)} vs bank ${money(h.bankCashIn)} · at $${fl}/SF ${h.trapped > 0 ? "traps " + money(h.trapped) : "clears by " + money(-h.trapped)} (bank route ${h.bankTrapped > 0 ? "traps " + money(h.bankTrapped) : "clears by " + money(-h.bankTrapped)}) · recycle break-even ${be == null ? "none" : "$" + be.toFixed(2)} vs $${s.be == null ? "none" : s.be.toFixed(2)} bank · co-lender share at the planning-band rate (lender pricing not published) · non-competitive, through CPC / Merchants / Enterprise / LISC`);
  }
  if (!R.stacks.some((s) => s.be !== undefined && s.units >= SP.haf.min_units)) L.push(`  HAF: no priced stack reaches its 50-unit minimum`);
  // 9% scenario
  const n = nineRun(x, x.mixAff, x.bsfAff, fl);
  if (n.missing) L.push(`  9% LIHTC SCENARIO: does not price (${n.missing})`);
  else { const be = nineBreakeven(x, x.mixAff, x.bsfAff), beA = nineBreakeven(x, x.mixAff, x.bsfAff, "gapAHP");
    const be0 = nineBreakeven(x, x.mixAff, x.bsfAff, "gap", true);
    R.nine = { ...n, be, beA, be0 };
    L.push(`  9% LIHTC SCENARIO (IF AWARDED; competitive; MISSING: 2027 HCR round dates (not published), so never an assumed award): ${n.units} units 100% affordable (20% at 50% / 80% at 60% AMI, HOME/LIHTC 2026 rents) · TDC ${money(n.uses)} at $${fl}/SF · perm ${money(n.perm)} (1.15x DSCR) leaves a subsidy need of ${money(n.need)} · capacity: LIHTC equity up to ${money(n.equity)} (${money(n.credit)}/yr x 10 at ${eqLabel("9")}; no QCT/DDA boost; basis capped at $300,000/unit, QAP Feb 23, 2026) + HTF up to ${money(n.htf)}${n.need <= n.equity ? " · LIHTC alone covers the need" : n.gap <= 0 ? " · LIHTC + HTF cover the need" : " · short " + money(n.gap) + " before AHP"}; credits and HTF are sized to need (IRC §42(m)(2)), so excess capacity is not cash out · AHP up to ${money(n.ahp)} adds a separate gate (member agreement due Jan 8, 2027; opens Feb 8, 2027) · the need is covered up to ${be == null ? "no hard cost" : "$" + be.toFixed(2) + "/SF"} hard cost (${beA == null ? "none" : "$" + beA.toFixed(2)} with AHP) · lane ${n.units >= 100 ? "JOHN" : n.units >= 40 ? "MICHAEL" : "SOLO"} · not modeled: HCR scoring and set-asides, prevailing-wage rules · BORROWER: for-profit and nonprofit both eligible; experience scored, no numeric track-record gate`); }
    if (R.nine) L.push(feeLine("9% HCR scenario", R.nine, R.nine.be, R.nine.be0, "hcr9"));
  // 4% LIHTC + HDC bonds scenario
  const F = SP.hdc_nc.first_mortgage_rate, q = fourRun(x, x.mixAff, x.bsfAff, fl);
  if (q.missing) L.push(`  4% LIHTC + HDC BOND SCENARIO: does not price (${q.missing})${x.mixAff.reduce((t, [, n]) => t + n, 0) < 120 ? ` · ${x.mixAff.reduce((t, [, n]) => t + n, 0)} units: NCF subsidy: available in principle on this route; HPD publishes no per-unit figure for 4% projects under 120 units (Table 2 prices 4% at 120+ units and 9% under 120), so any award is case-by-case with HPD and is NOT priced in this scenario` : ""}`);
  else { const be = fourBreakeven(x, x.mixAff, x.bsfAff, F.bronx_high), beLo = fourBreakeven(x, x.mixAff, x.bsfAff, F.bronx_low), bePW = fourBreakeven(x, x.mixAff, x.bsfAff, F.bronx_high, true);
    const best = R.best?.be ?? null, small = q.elig === "none", beats = !small && be != null && best != null && be > best;
    const be0 = fourBreakeven(x, x.mixAff, x.bsfAff, F.bronx_high, false, true);
    R.four = { ...q, be, beLo, bePW, beats, small, be0 };
    L.push(`  4% LIHTC + HDC BOND SCENARIO (as-of-right credits; subject to HDC bond allocation and the 25% bond test): ${q.units} units 100% affordable (20% at 50% / 80% at 60% AMI, HOME/LIHTC 2026) · HDC senior perm ${money(q.perm)} at ${(F.bronx_high * 100).toFixed(3)}%, 30-yr amortization per the Jan 2025 HDC NC term sheet, 1.15x DSCR (HDC rate vintage: ${F.label}, Bronx loans ${(F.bronx_low * 100).toFixed(3)}%-${(F.bronx_high * 100).toFixed(3)}%${F.swap ? `; ${F.swap.route_line}` : ""}) · TDC ${money(q.uses)} at $${fl}/SF incl. HDC 1% commitment fee and the HDC costs ${money(q.hdcUses)} (1.50% COI, 50 bp MIP${q.bond > 20e6 ? ", 0.35% NYS charge" : ""} on ${money(q.bond)} bonds, $1,000/unit operating reserve; $400/unit/yr replacement reserve and LIHTC monitoring fee off NOI) · HDC first held to 80% LTV (NOI / ${(CFG.exit_cap * 100).toFixed(2)}%, engine cap convention) · 25% bond test (QAP Feb 23, 2026) · basis cap $525,000/unit without prevailing wage${q.capBinds ? " (BINDING)" : " (not binding)"}, $675,000 with: covered up to ${bePW == null ? "none" : "$" + bePW.toFixed(2) + "/SF"} electing prevailing wage, MISSING: prevailing-wage cost premium (Nikko's figure) · need after perm ${money(q.need)} · sources: 4% equity ${money(q.equity)} (${money(q.credit)}/yr x 10 at ${eqLabel("4")}; no QCT/DDA boost)${q.hdc2 ? " + HDC second " + money(q.hdc2) + " at 1% ($65,000/unit to $20M, held to 90% LTC overall)" : " · no HDC second (under 50 units, or 90% LTC reached)"} · ${q.gap <= 0 ? "covered (excess not cash out: credits sized to need)" : "short " + money(q.gap)} · covered up to ${be == null ? "no hard cost" : "$" + be.toFixed(2) + "/SF"} hard cost at 6.100% (${beLo == null ? "none" : "$" + beLo.toFixed(2)} at 5.875%) vs best market stack $${best == null ? "none" : best.toFixed(2)}: ${small ? `NOT COMPARED: ${q.units} units is under 50, below the HDC New Construction term sheet's case-by-case floor (100 units, 50-99 case-by-case; Jan 2025), so no HDC path at this size (economics shown for reference)` : (beats ? "4% ROUTE CARRIES MORE HARD COST" : "best market stack carries more") + (q.elig === "case-by-case" ? " (HDC case-by-case at 50-99 units, Jan 2025 term sheet)" : "")} · NYS HOME (if awarded, 0%): up to ${money(q.home)}, HUD's 2025 per-unit ceiling (FR 2026-06926): a statutory ceiling, not an award size; not in the figure above; HOME at 12+ assisted units brings Davis-Bacon: MISSING: Davis-Bacon premium (Nikko's cost figure, never assumed) · ${q.units < 120 ? "NCF subsidy: available in principle on this route; HPD publishes no per-unit figure for 4% projects under 120 units (Table 2 prices 4% at 120+ units and 9% under 120), so any award is case-by-case with HPD and is NOT priced in this scenario" : "NCF subsidy: priced separately as the NCF ELLA / Mixed Income routes below (Table 2's 4% column, 120+ units); not added to this scenario"} · HDC construction-period mortgage rate: NOT PUBLISHED (the June 11, 2026 OS states only the 2026 G-2 construction bonds at 3.00% / 3.15% to their 2029 / 2030 tenders); planning-band convention carried · not modeled: prevailing wage, NCF ELI/homeless set-asides · BORROWER: no HDFC required by HDC (an HDFC enters only if electing 420-c / Article XI); track record or JV; financial stability and liquidity; 4% credits open to for-profit and nonprofit`); }
    if (R.four) L.push(feeLine("4% + HDC", R.four, R.four.be, R.four.be0, "hdc"));
  // 9% scenario gets the HOME capacity line
  if (R.nine) L.push(`  NYS HOME on the 9% scenario (if awarded, 0%, 30-50 yr): up to ${money(fourRun(x, x.mixAff, x.bsfAff, fl).home ?? 0)} at HUD's 2025 per-unit limits (240% of Section 234 elevator; FR 2026-06926, 2025 vintage)`);
  // NYSERDA heat pump incentive
  if (x.bsfStd < SP.nyserda_hp.max_project_sf) L.push(`  NYSERDA heat pump incentive (PON 6242): under 50,000 SF, so eligible; per-unit amounts NOT PUBLISHED on NYSERDA's program page (declining-block schedule, capped at 35% of installed equipment cost): no dollar figure until the PON document is read; not in the verdict`);
  else L.push(`  NYSERDA heat pump incentive: not eligible (${Math.round(x.bsfStd).toLocaleString()} SF is over the 50,000 SF limit)`);
  L.push(`  FHA note rate: MISSING: insured note rate (set at rate lock; lender and third-party indications pulled under the Job 16 rule): the deciding rates above stand`);
  return L;
}
