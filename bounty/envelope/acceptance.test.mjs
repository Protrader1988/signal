// BOUNTY Envelope Engine — acceptance tests (spec §7). Run: node bounty/envelope/acceptance.test.mjs
// Lot records are the MapPLUTO 26v3 values already verified in the pipeline (bounty/inbox/offmarket.csv,
// listings.csv, zoning.csv). Tests 1-4 and 6 are Phase 1; test 5 (Level 2 rear-yard plate) is Phase 2.
import { analyze } from "../../site/envelope/engine.js";

let fail = 0;
const near = (a, b, tol) => Math.abs(a - b) <= tol;
function check(name, ok, detail) { console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? "  — " + detail : ""}`); if (!ok) fail++; }

// 1. 1337 Inwood Ave, Bronx — BBL 2028640021, R8A, 12,696 SF, 72 ft x 177.56 ft (offmarket.csv 2026-12-05)
{
  const s = analyze([{ bbl: "2028640021", address: "1337 Inwood Ave", lotArea: 12696, frontage: 72, depth: 177.56, lotType: "interior", zonedist: "R8A", wide: false }]);
  const t = s.result.tiers.std;
  check("1. 1337 Inwood Ave standard ZFA = 76,430 BSF", t.zfa === 76430, `${t.zfa} BSF`);
  check("1. 1337 Inwood Ave ~96 units @795", t.unitsPlanning === 96, `${t.unitsPlanning} units @795, ${t.unitsDUF} legal max @680`);
  console.log(`      fittable ${t.fittable} SF, ratio ${t.fitRatio}, verdict ${s.result.verdict}`);
}
// 2. 121 E 169th St, Bronx — BBL 2028390081, R8 (narrow street), 4,200 SF, 50 x 84 ft
{
  const s = analyze([{ bbl: "2028390081", address: "121 E 169th St", lotArea: 4200, frontage: 50, depth: 84, lotType: "interior", zonedist: "R8", wide: false }]);
  const t = s.result.tiers.std;
  check("2. 121 E 169th St standard ZFA ~ 25,280 BSF", near(t.zfa, 25280, 10), `${t.zfa} BSF (4,200 x 6.02)`);
  check("2. 121 E 169th St ~31 units @795", t.unitsPlanning === 31, `${t.unitsPlanning} units`);
  console.log(`      fittable ${t.fittable} SF, ratio ${t.fitRatio}, verdict ${s.result.verdict}`);
}
// 3. Any R6 lot reads 2.20 / 3.90, never 2.43 (narrow street; ZR §23-22). PLUTO residfar 2.43 is ignored.
for (const [area, front] of [[5000, 50], [4278, 31], [2500, 25]]) {
  const s = analyze([{ lotArea: area, frontage: front, lotType: "interior", zonedist: "R6", wide: false, residfar: 2.43 }]);
  const p = s.lots[0].portions[0];
  check(`3. R6 ${area} SF reads 2.20 / 3.90`, p.far.std === 2.2 && p.far.uap === 3.9 && p.far.std !== 2.43, `${p.far.std} / ${p.far.uap}`);
}
// 4. Split lot, 458 Southern Blvd pattern — 16,746 SF: R7X 8,424 SF / M1-2 8,322 SF (GIS split, listings.csv)
{
  const s = analyze([{ bbl: "2026000030", address: "458 Southern Blvd", lotArea: 16746, frontage: 213.6, lotType: "interior", wide: false,
                       portions: [{ district: "R7X", area: 8424 }, { district: "M1-2", area: 8322 }] }]);
  const [r, m] = s.lots[0].portions;
  check("4. R7X portion only: 8,424 x 5.00 = 42,120", Math.round(r.zfa.std) === 42120, `${Math.round(r.zfa.std)}`);
  check("4. M1-2 portion (no MX pairing) contributes zero", m.zfa.std === 0 && m.zfa.uap === 0, m.rule);
  check("4. total not double-counted (42,120, not 67,000 or 83,730)", s.result.tiers.std.zfa === 42120, `${s.result.tiers.std.zfa}`);
  check("4. affordable tier on R7X only: 50,544", s.result.tiers.uap.zfa === 50544, `${s.result.tiers.uap.zfa}`);
}
// 6. Assemblage, E 180th St pattern — 745 / 747 / 749 E 180th St, each 20 x 135.67 ft, 2,713 SF, R7-1, E 180th wide (80 ft)
{
  const lot = (n, lotno) => ({ bbl: `203096000${lotno}`, address: `${n} E 180th St`, lotArea: 2713, frontage: 20, depth: 135.67, lotType: "interior", zonedist: "R7-1", wide: true });
  const s = analyze([lot(745, 7), lot(747, 8), lot(749, 9)]);
  const t = s.result.tiers.std;
  check("6. one merged envelope", s.summary.frontage === 60 && s.summary.lotArea === 8139, `${s.summary.frontage} ft x ${s.summary.depth} ft, ${s.summary.lotArea} SF`);
  check("6. one combined BSF ~ 31,362 (pipeline)", near(t.zfa, 31362, 32), `${t.zfa} BSF, wide-street blend`);
  check("6. per-lot contributions shown and sum to total", s.lots.length === 3 && Math.abs(s.lots.reduce((a, l) => a + l.zfa.std, 0) - t.zfa) <= 2,
        s.lots.map((l) => `${l.address} ${l.zfa.std}`).join(", "));
  console.log(`      fittable ${t.fittable} SF, ratio ${t.fitRatio}, verdict ${s.result.verdict}; upside ${JSON.stringify(s.result.upside)}`);
}
console.log(fail ? `\n${fail} FAILED` : "\nALL PHASE 1 ACCEPTANCE TESTS PASS (1, 2, 3, 4, 6)");
process.exit(fail ? 1 : 0);
