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
  const mixAff = scaleMix(x.mixStd, Math.floor(x.bsfAff / 680));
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
      const r = proforma({ ...d, hard: CFG.build_floor_psf });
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
    "MISSING: LIHTC equity price (market figure, no sourced observation)", "MISSING: HDC bond rate and terms (not sourced)", "MISSING: QCT / DDA basis boost (tract status not pulled)"].filter(Boolean),
    notes: [`bond test 25% of aggregate basis (P.L. 119-21, placed in service after 2025, 5%+ of basis from post-2025 bonds); NCF rules: 50%+ ELI/VLI, 15%+ homeless, average LIHTC AMI under 60%, DSCR 1.15; paid developer fee cap $50,000/unit for units 1-100`] });
  out.push({ name: "9% LIHTC (HPD / HCR competitive round)", units: lihtcUnits, lane: lane9, blockers: [
    "MISSING: 2027 HCR round dates (application due, TA session and site-control dates not found in an official source; the calendar gate cannot be confirmed)", "MISSING: LIHTC equity price (market figure, no sourced observation)"],
    notes: [lihtcUnits <= L9.hpd_ncf_subsidy_per_unit_9pct_under_120_units.max_units ? `HPD NCF 9% subsidy at under 120 units: $380,000-$420,000/unit by LIHTC share (Table 2)` : "120+ units: HPD NCF pairs 9% with under-120-unit projects only"] });
  // --- PBV, BCP, PILOT
  const pbvCap = Math.max(25, Math.floor(0.25 * lihtcUnits));
  lines.push(`PBV slice: up to ${Math.min(pbvCap, lihtcUnits)} units (greater of 25 units or 25%, 24 CFR §983.54); rent to owner capped by the reasonable rent and 110% FMR (§983.301), so on this rent case (market leg = lower of payment standard and market check) it adds no NOI. 9+ PBV units bring Davis-Bacon (§983.4): MISSING: Davis-Bacon premium (Nikko's cost figure).`);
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
  L.push(`  FHLBNY AHP: 2027 round opens Feb 8, 2027 (max $80,000 per targeted unit, $2.5M per project); never an assumed award: rental targeting test and deadline not pulled`);
  L.push(`  Tax exemptions: 485-x priced above; 420-c and Article XI ride on LIHTC / HPD subsidy (not priced); 467-m n/a (${ctx.conversion ? "conversion lane: VERIFY" : "ground-up, not a conversion"}); PILOT none on record`);
  L.push(`  Credits: 45L and 179D terminated (after June 30, 2026); 48E solar expired for any project not begun by July 4, 2026; geothermal VERIFY; historic credits ${ctx.landmark ? "FLAGGED: lot carries a landmark / historic-district record" : "n/a (no landmark record)"}; BCP awaiting the DEC snapshot`);
  L.push(`  Lanes not in play for this deal: senior (SARA), supportive (SHLP, 15/15, ESSHI/HHAP), preservation (LAMP/PLP, CIF), conversion (467-m)`);
  L.push(`  Not priced (market terms not sourced): C-PACE (rate), NYC Acquisition Fund / CPC / Enterprise / LISC / NYCEEC (lender terms), NYSERDA and utility incentives (amounts), NYS Housing Acceleration Fund (term sheet not pulled)`);
  return { lines: L, fha: th };
}
