// Job 8 acceptance: the decision brief engine. Run: node bounty/envelope/brief_test.mjs
// Writes bounty/data/briefs/acceptance.json; every brief prints a NOT DECISION-GRADE banner while any test fails.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { brief, recycleBreakeven, proforma, CFG } from "../engine/brief.mjs";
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
// 4. Poplar break-even
{ const b = brief(["2040620023"]); const r = b.row;
  const p175 = proforma(r.bsf_std, r.price, 175);
  check(4, "Poplar recycle break-even just above $175 (±$3)", Math.abs(r.recycle_breakeven_psf - 175) <= 3 && r.recycle_breakeven_psf >= 175,
    `engine $${r.recycle_breakeven_psf}/SF on ${r.bsf_std} BSF at $${r.price.toLocaleString()} land; at $175: uses $${Math.round(p175.uses).toLocaleString()} vs refi $${Math.round(p175.refi).toLocaleString()} (${p175.refi - p175.uses >= 0 ? "+" : ""}${Math.round(p175.refi - p175.uses).toLocaleString()}); ` +
    `max possible under these inputs at zero land: $${(CFG.refi.ltv_of_value * CFG.noi_per_bsf / CFG.exit_cap - CFG.soft_and_financing_per_bsf).toFixed(2)}/SF`); }
// 5. Cold finder candidate
{ const cand = parseCSV(fs.readFileSync(path.join(HERE, "..", "data", "finder_candidates.csv"), "utf8"));
  const c = cand.find((x) => x.kind === "off-market") || cand[0];
  const b = brief(c.bbls.split("+"));
  const bad = b.md.split("\n").filter((l) => /undefined|NaN|\bnull\b|Infinity/.test(l) || (/MISSING/.test(l) && !/MISSING: [^(]+\([^)]+\)/.test(l)));
  check(5, `cold brief, finder #${c.rank} ${c.address}: every field populated or MISSING with its blocker`, b.kind === "full" && !bad.length, bad.slice(0, 2).join(" | ") || `${b.row.recommendation} · break-even $${b.row.recycle_breakeven_psf}`); }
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
