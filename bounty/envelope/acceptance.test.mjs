// BOUNTY Envelope Engine — acceptance tests (spec §7). Run: node bounty/envelope/acceptance.test.mjs
// Lot records are the MapPLUTO 26v3 values already verified in the pipeline (bounty/inbox/offmarket.csv,
// listings.csv, zoning.csv). Tests 1-4 and 6 are Phase 1; test 5 (Level 2 rear-yard plate) is Phase 2.
import { analyze } from "../../site/envelope/engine.js";
import { testFit } from "../../site/envelope/testfit.js";

let fail = 0;
const near = (a, b, tol) => Math.abs(a - b) <= tol;
function check(name, ok, detail) { console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? "  — " + detail : ""}`); if (!ok) fail++; }

// 1. 1337 Inwood Ave, Bronx — BBL 2028640021, R8A, 12,696 SF, 72 ft x 177.56 ft (offmarket.csv 2026-12-05)
{
  const s = analyze([{ bbl: "2028640021", address: "1337 Inwood Ave", lotArea: 12696, frontage: 72, depth: 177.56, lotType: "interior", zonedist: "R8A", wide: false }]);
  const t = s.result.tiers.std;
  check("1. 1337 Inwood Ave standard ZFA = 76,430 BSF", t.zfa === 76430, `${t.zfa} BSF`);
  check("1. 1337 Inwood Ave ~96 units @795", t.unitsDesign795 === 96, `${t.unitsDesign795} units @795, ${t.unitsLawful} legal max @680`);
  console.log(`      fittable ${t.fittable} SF, ratio ${t.fitRatio}, verdict ${s.result.verdict}`);
}
// 2. 121 E 169th St, Bronx — BBL 2028390081, R8 (narrow street), 4,200 SF, 50 x 84 ft
{
  const s = analyze([{ bbl: "2028390081", address: "121 E 169th St", lotArea: 4200, frontage: 50, depth: 84, lotType: "interior", zonedist: "R8", wide: false }]);
  const t = s.result.tiers.std;
  check("2. 121 E 169th St standard ZFA ~ 25,280 BSF", near(t.zfa, 25280, 10), `${t.zfa} BSF (4,200 x 6.02)`);
  check("2. 121 E 169th St: lawful max 37 (25,284 / 680 = 37.18, ZR §23-52); design scenario @795 = 31.80, rounds up to 32 under the Dec 17 >= 0.75 rule", t.unitsLawful === 37 && t.unitsDesign795 === 32, `${t.unitsLawful} lawful / ${t.unitsDesign795} design`);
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
  const lot = (n, lotno) => ({ bbl: `203096000${lotno}`, address: `${n} E 180th St`, lotArea: 2713, frontage: 20, depth: 135.67, lotType: "interior", zonedist: "R7-1", wide: true, streetInfo: { street: "East 180 Street", frontWidth: 80 } });   // E 180th verified 80 ft (Dec 17 ruling: the wide row needs a verified width)
  const s = analyze([lot(745, 7), lot(747, 8), lot(749, 9)]);
  const t = s.result.tiers.std;
  check("6. one merged envelope", s.summary.frontage === 60 && s.summary.lotArea === 8139, `${s.summary.frontage} ft x ${s.summary.depth} ft, ${s.summary.lotArea} SF`);
  check("6. one combined BSF ~ 31,362 (pipeline)", near(t.zfa, 31362, 32), `${t.zfa} BSF, wide-street blend`);
  check("6. per-lot contributions shown and sum to total", s.lots.length === 3 && Math.abs(s.lots.reduce((a, l) => a + l.zfa.std, 0) - t.zfa) <= 2,
        s.lots.map((l) => `${l.address} ${l.zfa.std}`).join(", "));
  console.log(`      fittable ${t.fittable} SF, ratio ${t.fitRatio}, verdict ${s.result.verdict}; upside ${JSON.stringify(s.result.upside)}`);
}
// 5. Rear-yard flag case (Level 2): a lot whose compliant rear yard cannot be met gets flagged floors, not a clean plate.
//    Interior 50 x 100 ft R7A lot; an existing condition / proposal leaves a 5 ft rear yard. ZR §23-372 needs legally
//    required windows 20 ft from the rear lot line (the 15 N Main failure mode).
{
  const lot = { bbl: "test-5", address: "rear-yard flag fixture", lotArea: 5000, frontage: 50, depth: 100, lotType: "interior", zonedist: "R7A", wide: false };
  const site = analyze([lot]);
  const ok = testFit(site);
  check("5. compliant rear yard: clean plate", ok.clean && ok.totalUnits > 0, `${ok.totalUnits} units, typical floor ${ok.typical.units} units, efficiency ${(ok.efficiency * 100).toFixed(0)}%`);
  const bad = testFit(site, { rearYardOverride: 5 });
  const flagged = bad.flags.filter((f) => f.code === "light-and-air");
  check("5. 5 ft rear yard: affected floors flagged, no clean plate", !bad.clean && flagged.length === bad.floors.length && bad.totalUnits < ok.totalUnits,
        `${flagged.length} floors flagged; units ${ok.totalUnits} -> ${bad.totalUnits}; e.g. ${flagged[0]?.text}`);
  const shallow = testFit(analyze([{ ...lot, depth: 60, lotArea: 3000 }]));
  check("5. shallow lot (60 ft): window distance follows the shallow rear yard (min 10 ft), still clean", shallow.clean, `rear yard ${shallow.floors[1]?.rearYard} ft`);
}
// 7. Jerome Corridor height question (Job 7), settled from the ZR text:
//    §141-22 / §141-25 swap in R8 wide-street FAR and height ONLY for R8A within 100 ft of a wide street outside MIH areas.
//    1337 Inwood Ave fronts Inwood Ave (60 ft mapped, narrow) and is inside an MIH area (Options 1 and 3), so the underlying
//    R8A row of §23-432 governs: 95 ft base / 125 ft max standard, 105 / 145 qualifying affordable. 165 ft appears in
//    §141-24(b)(3) only as a maximum street-wall WIDTH above the transition height (R9A, Subdistrict A), not a height.
{
  const inwood = { bbl: "2028640021", lotArea: 12696, frontage: 72, depth: 177.56, lotType: "interior", zonedist: "R8A", wide: false, special: ["J"] };
  const s = analyze([inwood], { inMIH: true });
  check("7. Inwood (J, narrow, MIH): 125 ft standard / 145 ft affordable", s.result.tiers.std.heights.height === 125 && s.result.tiers.uap.heights.height === 145,
        `${s.result.tiers.std.heights.base}/${s.result.tiers.std.heights.height} std, ${s.result.tiers.uap.heights.base}/${s.result.tiers.uap.heights.height} aff (ZR §23-432 R8A)`);
  const w = analyze([{ ...inwood, wide: true, streetInfo: { street: "seed wide street", frontWidth: 100 } }], { inMIH: false });   // verified width (Dec 17 ruling)
  const share = 100 / 177.56, blend = Math.round((share * 7.2 + (1 - share) * 6.02) * 1e4) / 1e4;   // 7.20 on the first 100 ft (§141-22 -> §23-22 fn 1)
  check("7. J R8A on a wide street outside MIH: R8 wide-street rules (§141-22 / §141-25)", w.lots[0].portions[0].far.std === blend && w.result.tiers.std.heights.height === 135 && w.cites.includes("ZR §141-25"),
        `FAR ${w.lots[0].portions[0].far.std} / ${w.lots[0].portions[0].far.uap}, height ${w.result.tiers.std.heights.height} std, ${w.result.tiers.uap.heights.height} aff`);
}
console.log(fail ? `\n${fail} FAILED` : "\nALL ACCEPTANCE TESTS PASS (spec 1-6, plus 7: Jerome height regression)");
process.exit(fail ? 1 : 0);
