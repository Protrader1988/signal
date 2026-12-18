// Job 8 acceptance: the decision brief engine. Run: node bounty/envelope/brief_test.mjs
// Writes bounty/data/briefs/acceptance.json; every brief prints a NOT DECISION-GRADE banner while any test fails.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { brief } from "../engine/brief.mjs";
import { proforma, recycleBreakeven, route2Max, CFG } from "../engine/proforma.mjs";
import { parseCSV } from "../../site/envelope/snapshot_nyc.js";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const results = []; let fail = 0;
const check = (id, name, ok, detail) => { console.log(`${ok ? "PASS" : "FAIL"}  ${id}. ${name}${detail ? "  — " + detail : ""}`); results.push({ id, name, ok, detail }); if (!ok) fail++; };
const text = (b) => b.md;
const has = (b, re) => re.test(b.md);

// 1. Inwood
{ const b = brief(["2028640021"]); const r = b.row;
  check(1, "Inwood 76,430 SF std / 91,411 MIH-UAP / 96 units @795", r.zfa_std === 76430 && r.bsf_aff === 91411 && r.units_design_795 === 96 && has(b, /MIH \/ UAP/), `${r.zfa_std} / ${r.bsf_aff} / ${r.units_design_795}`);
  check(1, "Inwood letter: built, not mailed, $4,127,220 financed", has(b, /INW-01 2026-12-05: built_not_mailed · \$4,127,220 financed/), (b.md.match(/Letter INW-01[^\n]*/) || [""])[0]);
  check(1, "Inwood E-442 named as a blocker covered by the 45-day diligence", has(b, /E-442[^\n]*covered by the 45-day diligence period/), (b.md.match(/\(E\) designation[^\n]*/) || [""])[0]); }
// 2. E 169th
{ const b = brief(["2028390081"]); const r = b.row;
  check(2, "E 169th 30,240 SF / 38 units on the standard wide-street tier", r.bsf_std === 30240 && r.units_design_795 === 38 && /wide-street row/.test(r.tier_basis), r.tier_basis.slice(0, 40));
  check(2, "E 169th two lines: ceiling (max) $3,780,000 at $125/BSF with the standard ceiling $3,628,800; opening offer $2,419,200-$3,024,000 ($80-$100/BSF)", r.ceiling_125 === 3780000 && r.ceiling_120 === 3628800 && r.opening_low === 2419200 && r.opening_high === 3024000 && has(b, /Ceiling \(max\): 30,240 lawful BSF x \$125 = \$3,780,000, with the standard ceiling \$3,628,800 \(x \$120\) alongside\. Opening offer: \$2,419,200\u2013\$3,024,000 \(lawful BSF \u00d7 \$80\u2013\$100\)/), `$${r.ceiling_125.toLocaleString()} / $${r.ceiling_120.toLocaleString()} / $${r.opening_low.toLocaleString()}-$${r.opening_high.toLocaleString()}`);
  const line = (b.md.match(/letter E169-01 \([^\n]*/) || [""])[0];
  check(2, "E 169th: the $1,365,336 letter is Nikko's offer, printed as a reference line only; no price basis, no screen (Nikko's LA4 ruling, Dec 13)", /Nikko's offer, [^\n]*\$1,365,336\): not a price basis/.test(b.md) && r.price_basis === "NO ACTUAL PRICE" && r.recommendation === "NO ACTUAL PRICE", r.price_basis); }
// 3. 742 E 214th
{ const b = brief(["2046610051"]); const r = b.row;
  check(3, "742 E 214th NOT SOLD / live candidate, owner Stalin Abreu, $98.00/BSF at $980,000, ~12 units",
    r.status === "NOT SOLD" && has(b, /live candidate/) && /ABREU, STALIN/.test(r.deed_owner) && r.price === 980000 && r.price_per_bsf === 98 && r.units_design_795 === 12,
    `${r.status} · ${r.deed_owner} · $${r.price_per_bsf}/BSF · ${r.units_design_795} units`); }
// 4. Calibration (Job 8 completion package §3): the three calibration deals in bounty/inbox/deal_inputs.csv (case = calibration),
//    CD market rents and the $1,600 affordable figure; these validate mechanics only and never feed a brief. Tolerance ±$8,100.
{ const cal = parseCSV(fs.readFileSync(path.join(HERE, "..", "inbox", "deal_inputs.csv"), "utf8")).filter((r) => r.case === "calibration");
  const TOL = 8100, near = (a, b) => a != null && Math.abs(a - b) <= TOL, f$ = (x) => x == null ? "none" : "$" + Math.round(x).toLocaleString();
  // refiSizing "ltv": the Dec 4 benchmarks were produced with the refi at 70% of stacked value; briefs run the bank rule (lesser of 70% and DSCR)
  const D = (r) => ({ bsf: +r.bsf, units: +r.units, mkt: +r.market_rent_calibration * +r.units, aff: CFG.stacked.affordable_rent_calibration * +r.units, price: +r.price, refiSizing: "ltv" });
  const get = (re) => cal.find((r) => re.test(r.address));
  const P = get(/2411 POPLAR/i), B = get(/2304 BELMONT/i), Mo = get(/1505 MORRIS/i);
  if (!P || !B || !Mo) check(4, "calibration rows present (Poplar, Belmont, Morris)", false, "deal_inputs.csv is missing a calibration row");
  else {
    const p = D(P), b = D(B), m = D(Mo);
    const t = [175, 200, 225].map((h) => proforma({ ...p, hard: h }).trapped), be = recycleBreakeven(p);
    const pr = [200, 225].map((h) => route2Max(p, h)), br = [175, 200, 225].map((h) => route2Max(b, h)), bt = proforma({ ...b, hard: 200 }).trapped, mr = route2Max(m, 175);
    check(4, "Poplar traps $201,600 at $200 and $405,037 at $225", near(t[1], 201600) && near(t[2], 405037), `${f$(t[1])} / ${f$(t[2])}`);
    check(4, "Poplar recycle +$5,302 at $175 (solver check only; restated by Muse 2026-12-06, vacancy on all income)", near(-t[0], 5302), `clears by ${f$(-t[0])}`);
    check(4, "Poplar break-even inside $173-180", be >= 173 && be <= 180, `$${be.toFixed(2)}`);
    check(4, "Poplar Route 2 max $680,000 @200 / $480,000 @225", near(pr[0].price, 680000) && near(pr[1].price, 480000), pr.map((x) => `${f$(x.price)} (binds ${x.binds})`).join(" / "));
    check(4, "Belmont Route 2 max $900,000 / $665,000 / $430,000 @175/200/225", near(br[0].price, 900000) && near(br[1].price, 665000) && near(br[2].price, 430000), br.map((x) => f$(x.price)).join(" / "));
    check(4, "Belmont recycle traps $435,909 @200", near(bt, 435909), f$(bt));
    check(4, "Morris Route 2 max $645,000 per lot @175", near(mr.price, 645000), `${f$(mr.price)} (binds ${mr.binds})`);
  } }
// 5. Cold finder candidate
{ const cand = parseCSV(fs.readFileSync(path.join(HERE, "..", "data", "finder_candidates.csv"), "utf8"));
  const c = cand.find((x) => x.kind === "off-market") || cand[0];
  const b = brief(c.bbls.split("+"));
  const bad = b.md.split("\n").filter((l) => !/^> NOT DECISION-GRADE/.test(l) && (/undefined|NaN|\bnull\b|Infinity/.test(l) || (/MISSING/.test(l) && !/MISSING: [^(]+\([^)]+\)/.test(l))));
  check(5, `cold brief, finder #${c.rank} ${c.address}: every field populated or MISSING with its blocker`, b.kind === "full" && !bad.length, bad.slice(0, 2).join(" | ") || `${b.row.recommendation} · break-even ${b.row.recycle_breakeven_psf ? "$" + b.row.recycle_breakeven_psf : "MISSING (rent input)"}`); }
// 6. Church-held short-circuit
for (const bb of [["2032710079"], ["2026400024", "2026400027"]]) {
  const b = brief(bb);
  check(6, `church-held short-circuit ${bb.join("+")}`, b.kind === "church-held" && /Failing limb/.test(b.md) && !/## 10\. Recommendation|Offer ladder|## 6\./.test(b.md), b.row.failing_limbs); }
// 7. Dead-lot short-circuit
for (const [bb, st] of [["2023440017", "KILLED"], ["2031640031", "SOLD"]]) {
  const b = brief([bb]);
  check(7, `dead-lot short-circuit ${bb} (${st})`, b.kind === "dead" && b.row.state === st && !b.row.recommendation && !/## 10\./.test(b.md), b.row.state); }

fs.mkdirSync(path.join(HERE, "..", "data", "briefs"), { recursive: true });
fs.writeFileSync(path.join(HERE, "..", "data", "briefs", "acceptance.json"), JSON.stringify({ run_utc: new Date().toISOString(), pass: !fail, failed: results.filter((r) => !r.ok).map((r) => `${r.id}. ${r.name}`), results }, null, 1));
console.log(fail ? `\nJOB 8: ${fail} FAILED — briefs carry a NOT DECISION-GRADE banner until every test passes` : "\nJOB 8 ACCEPTANCE PASS");
process.exit(fail ? 1 : 0);
