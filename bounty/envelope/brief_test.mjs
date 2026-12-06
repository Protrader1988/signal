// Job 8 acceptance: the decision brief engine. Run: node bounty/envelope/brief_test.mjs
// Writes bounty/data/briefs/acceptance.json; every brief prints a NOT DECISION-GRADE banner while any test fails.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { brief } from "../engine/brief.mjs";
import { proforma, recycleBreakeven, route2Max } from "../engine/proforma.mjs";
import { parseCSV } from "../../site/envelope/snapshot_nyc.js";
const HERE = path.dirname(fileURLToPath(import.meta.url));
const results = []; let fail = 0;
const check = (id, name, ok, detail) => { console.log(`${ok ? "PASS" : "FAIL"}  ${id}. ${name}${detail ? "  — " + detail : ""}`); results.push({ id, name, ok, detail }); if (!ok) fail++; };
const text = (b) => b.md;
const has = (b, re) => re.test(b.md);

// 1. Inwood
{ const b = brief(["2028640021"]); const r = b.row;
  check(1, "Inwood 76,430 SF std / 91,411 MIH-UAP / 96 units @795", r.zfa_std === 76430 && r.bsf_aff === 91411 && r.units_795 === 96 && has(b, /MIH \/ UAP/), `${r.zfa_std} / ${r.bsf_aff} / ${r.units_795}`);
  check(1, "Inwood letter: built, not mailed, $4,127,220 financed", has(b, /INW-01 2026-12-05: built_not_mailed · \$4,127,220 financed/), (b.md.match(/Letter INW-01[^\n]*/) || [""])[0]);
  check(1, "Inwood E-442 named as a blocker covered by the 45-day diligence", has(b, /E-442[^\n]*covered by the 45-day diligence period/), (b.md.match(/\(E\) designation[^\n]*/) || [""])[0]); }
// 2. E 169th
{ const b = brief(["2028390081"]); const r = b.row;
  check(2, "E 169th 30,240 SF / 38 units on the standard wide-street tier", r.bsf_std === 30240 && r.units_795 === 38 && /wide-street row/.test(r.tier_basis), r.tier_basis.slice(0, 40));
  check(2, "E 169th ceiling $3,628,800", r.ceiling_120 === 3628800, `$${r.ceiling_120.toLocaleString()}`);
  const line = (b.md.match(/letter E169-01[^\n]*/) || [""])[0];
  check(2, "E 169th $1,365,336 letter on the corrected basis (1,365,336 / 30,240 = $45.15 exactly; brief text said $45.14)", /\$1,365,336 = \$45\.15\/BSF/.test(line), line); }
// 3. 742 E 214th
{ const b = brief(["2046610051"]); const r = b.row;
  check(3, "742 E 214th NOT SOLD / live candidate, owner Stalin Abreu, $98.00/BSF at $980,000, ~12 units",
    r.status === "NOT SOLD" && has(b, /live candidate/) && /ABREU, STALIN/.test(r.deed_owner) && r.price === 980000 && r.price_per_bsf === 98 && r.units_795 === 12,
    `${r.status} · ${r.deed_owner} · $${r.price_per_bsf}/BSF · ${r.units_795} units`); }
// 4. Calibration (Job 8 amendment): the Dec 4 planning-band benchmarks, matched as a set (±$8,100; Poplar break-even $173-180).
//    Needs each benchmark deal's own rent and unit program in bounty/inbox/deal_inputs.csv (from Muse's Dec 4 memo).
{ const di = new Map(parseCSV(fs.readFileSync(path.join(HERE, "..", "inbox", "deal_inputs.csv"), "utf8")).filter((r) => r.bbl).map((r) => [r.bbl, r]));
  const TOL = 8100;
  const near = (a, b) => Math.abs(a - b) <= TOL;
  const P = di.get("2040620023");
  if (!P || !+P.rent_per_unit_month) {
    check(4, "calibration: Poplar / Belmont / Morris benchmarks", false, "PENDING: deal_inputs.csv has no rent for 2411 Poplar (BBL 2040620023); benchmarks cannot run until Muse supplies the Dec 4 memo inputs");
    // diagnostic only (not acceptance): rent back-solved from Poplar's $225 trapped-cash benchmark
    const d = { bsf: 7500, units: 11, rent: 2010.70, price: 405000 };
    const t = [175, 200, 225].map((h) => Math.round(proforma({ ...d, hard: h }).trapped));
    console.log(`      diagnostic, back-solved rent $2,010.70/unit/mo (NOT an input): trapped ${t.join(" / ")} vs benchmark -13,434 / 201,600 / 405,037; ` +
      `break-even $${recycleBreakeven(d).toFixed(2)}; Route 2 max $${route2Max(d, 200).toLocaleString()} @200 / $${route2Max(d, 225).toLocaleString()} @225 vs $680,000 / $480,000`);
  } else {
    const d = { bsf: 7500, units: +P.units || 11, rent: +P.rent_per_unit_month, price: 405000 };
    const t = [175, 200, 225].map((h) => proforma({ ...d, hard: h }).trapped);
    const be = recycleBreakeven(d), r200 = route2Max(d, 200), r225 = route2Max(d, 225);
    check(4, "Poplar trapped cash -13,434 / 201,600 / 405,037 (±$8,100)", near(t[0], -13434) && near(t[1], 201600) && near(t[2], 405037), t.map((x) => Math.round(x).toLocaleString()).join(" / "));
    check(4, "Poplar recycle break-even inside $173-180", be >= 173 && be <= 180, `$${be?.toFixed(2)}`);
    check(4, "Poplar Route 2 max $680,000 @200 / $480,000 @225 (±$8,100)", near(r200, 680000) && near(r225, 480000), `$${r200.toLocaleString()} / $${r225.toLocaleString()}`);
    const B = [...di.values()].find((r) => /2304 BELMONT/i.test(r.address));
    if (!B) check(4, "Belmont benchmarks", false, "PENDING: no 2304 Belmont Ave row in deal_inputs.csv");
    else { const db = { bsf: +B.bsf || 0, units: +B.units, rent: +B.rent_per_unit_month, price: 479844 };
      const rs = [175, 200, 225].map((h) => route2Max(db, h)), tr = proforma({ ...db, hard: 200 }).trapped;
      check(4, "Belmont Route 2 max $900,000 / $665,000 / $430,000; traps $435,909 @200 (±$8,100)", near(rs[0], 900000) && near(rs[1], 665000) && near(rs[2], 430000) && near(tr, 435909), `${rs.map((x) => "$" + x.toLocaleString()).join(" / ")}; traps $${Math.round(tr).toLocaleString()}`); }
    const Mo = [...di.values()].find((r) => /MORRIS/i.test(r.address));
    if (!Mo) check(4, "Morris Ave benchmark", false, "PENDING: no Morris Ave row in deal_inputs.csv");
    else { const dm = { bsf: +Mo.bsf || 0, units: +Mo.units, rent: +Mo.rent_per_unit_month, price: 0 };
      const r = route2Max(dm, 175); check(4, "Morris Ave Route 2 max $645,000 @175 (±$8,100)", near(r, 645000), `$${r.toLocaleString()}`); }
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
