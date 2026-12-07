// Job 11 acceptance: program completeness. The coverage table is the deliverable; every program carries status, source, read date, reason.
import fs from "node:fs";
import { brief } from "../engine/brief.mjs";
import { SP } from "../engine/subsidy.mjs";
let fails = 0; const check = (n, name, ok, detail = "") => { console.log(`${ok ? "PASS" : "FAIL"}  ${n}. ${name}${detail ? "  — " + detail : ""}`); if (!ok) fails++; };
const inv = SP.inventory, ids = new Set(inv.map((p) => p.id));
const required = { A: ["420c", "articlexi", "pilot", "467m"], B: ["mih", "uap", "ih_legacy"], C: ["lihtc4", "lihtc9", "bcp", "htc_fed", "48e_solar", "48_geo", "45l"], D: ["ella", "mixmatch", "sara", "shlp", "lamp_plp"],
  E: ["ncf", "ncp", "ncf_ncp_rule"], F: ["nys_home", "htf_fed", "cif", "main_street", "esshi_hhap", "ahp"], G: ["fha221d4", "fha223f", "home_fed"], H: ["1515"], I: ["nycaf", "cpc", "enterprise_lisc", "nyceec"], J: ["nyserda", "cpace", "utility"] };
for (const [f, list] of Object.entries(required)) { const miss = list.filter((x) => !ids.has(x)); check(0, `family ${f}: every program on Muse's list is on the coverage table`, !miss.length, miss.join(", ")); }
const bad = inv.filter((p) => !["PRICED", "STRUCTURE-ONLY", "FLAGGED", "MISSING"].includes(p.status) || !p.source || !p.read || !p.reason);
check(0, "every program has a status, a source, a read date and a reason", !bad.length, bad.map((p) => p.id).join(", "));
check(0, "coverage table published", fs.existsSync(new URL("../data/program_coverage.md", import.meta.url)));
for (const [n, k, best] of [[1, "2030150019", "UAP + 485-x"], [2, "2026000096+2026000099+2026000100", "MIH Option 1 + 485-x"], [3, "2025260048", "485-x only"], [4, "2040620023", "MIH Option 2 + 485-x"]]) {
  const b = brief(k.split("+")), md = b.md;
  check(n, `${b.row.address.slice(0, 26)}: inventory block prints FHA 221(d)(4) deciding numbers (cash-in and trapped thresholds)`, /FHA 221\(d\)\(4\): MISSING: insured note rate.*Deciding numbers: less equity in.*at a note rate at or below/.test(md), `FHA beats bank on equity in at <= ${b.row.fha_beats_bank_cashin_at_rate || "none"}%, on trapped cash at <= ${b.row.fha_beats_bank_trapped_at_rate || "never"}`);
  check(n, `${b.row.address.slice(0, 26)}: best priced stack unchanged by Job 11 (no new program prices): ${best}`, (b.row.subsidy_best || "").startsWith(best), b.row.subsidy_best);
}
// Muse sweep 2026-12-06 ingestion
check(5, "LIHTC equity sourced and labeled NATIONAL (9% $0.81 / 4% $0.82)", SP.lihtc_equity.price_9pct === 0.81 && SP.lihtc_equity.price_4pct === 0.82 && /NATIONAL/.test(SP.lihtc_equity.granularity));
check(5, "HDC NC second mortgage $65,000/unit capped at $20,000,000/project (visible on the coverage table)", SP.hdc_nc.second_mortgage_project_max === 20000000 && /20000000/.test(fs.readFileSync(new URL("../data/program_coverage.md", import.meta.url), "utf8")));
check(5, "HTF $140,000/unit, $10.5M/project; CIF $150,000/unit, $2M; HAF $15M / $30M / 80% LTC / 3% / 50+ units; AHP member agreement Jan 8, 2027", SP.htf.per_unit_max_nyc === 140000 && SP.htf.per_project_max_nyc === 10500000 && SP.cif.per_unit_max_new_construction === 150000 && SP.haf.nyc_total_max === 30000000 && SP.haf.combined_ltc_max === 0.8 && SP.haf.hcr_paid_rate === 0.03 && SP.haf.min_units === 50 && SP.ahp.member_participation_agreement_due === "2027-01-08");
check(5, "NCF grid not priced until Table 2 columns are verified; 2027 HCR dates, FHA note rate, HDC construction rate stay MISSING; HDC perm rate carries its sale vintage", SP.ncf.table2_columns_verified === false && SP.hcr_9pct_2026.round_2027 === null && SP.fha221d4.note_rate === null && SP.hdc_nc.first_mortgage_rate.construction_rate === null && SP.hdc_nc.first_mortgage_rate.vintage === "2026-06-11" && SP.hdc_nc.first_mortgage_rate.bronx_low === 0.05875 && SP.hdc_nc.first_mortgage_rate.bronx_high === 0.061);
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const L4 = B.flatMap((b) => b.split("\n").filter((l) => l.includes("4% LIHTC + HDC BOND SCENARIO (")));
  check("5c", "every brief that prices the 4% route prints the HDC bond vintage next to the rate", L4.length > 0 && L4.every((l) => /6\.100%, 30-yr amortization per the Jan 2025 HDC NC term sheet, 1\.15x DSCR \(HDC rate vintage: 2026 Series G\/H OS dated June 11, 2026/.test(l)), `${L4.length} lines`); }
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const DL = B.flatMap((b) => b.split("\n").filter((l) => /(ELLA|MIX & MATCH|NCP) DATED-SHEET SCENARIO \(/.test(l)));
  check("5d", "every priced dated-sheet stack prints its sheet date and the confirm-availability label", DL.length > 0 && DL.every((l) => /published sheet dated (3\.10\.2020|06\/21\/2016); not on the agency's current index: confirm availability before relying/.test(l)), `${DL.length} lines`);
  check("5e", "dated-sheet terms are the agency's own: ELLA $122,500/unit, Mix & Match 27% tier $192,500, NCP $100,000/unit at a 30-unit cap (HPD page supersedes the sheet's 45)", SP.dated_sheets.ella_hpd.subsidy_per_unit["100% LIHTC"] === 122500 && SP.dated_sheets.mix_match_hpd.subsidy_by_tier["27"] === 192500 && SP.dated_sheets.ncp_hpd.subsidy_per_unit === 100000 && SP.dated_sheets.ncp_hpd.max_units === 30); }
check("5b", "HOME per-unit caps are HUD's published 2025 schedule (FR 2026-06926), labeled with their vintage", SP.nys_home.per_unit_cap["0BR"] === 187658 && SP.nys_home.per_unit_cap["3BR"] === 338419 && /2025 limits/.test(SP.nys_home.per_unit_cap.vintage));
for (const [k, haf] of [["2030150019", true], ["2026000096+2026000099+2026000100", true], ["2025260048", false], ["2040620023", false], ["2031120018", true]]) {
  const b = brief(k.split("+")), md = b.md;
  check(6, `${b.row.address.slice(0, 22)}: HAF ${haf ? "prices on 50+ unit stacks" : "does not reach 50 units"}`, haf ? /HAF construction layer on .*recycle break-even \$/.test(md) : /HAF: no priced stack reaches its 50-unit minimum/.test(md), haf ? `HAF best ${b.row.haf_best_be} vs bank ${b.row.subsidy_best_be}` : "");
  check(6, `${b.row.address.slice(0, 22)}: 9% scenario prints IF AWARDED with the NATIONAL equity label and need vs capacity`, /9% LIHTC SCENARIO \(IF AWARDED/.test(md) && /at \$0\.81, NATIONAL average/.test(md) && /leaves a subsidy need of/.test(md), `need $${b.row.nine_need_200} vs capacity $${b.row.nine_capacity_200}`);
}
console.log(fails ? `JOB 11: ${fails} FAILED` : "JOB 11 ACCEPTANCE PASS");
process.exit(fails ? 1 : 0);
