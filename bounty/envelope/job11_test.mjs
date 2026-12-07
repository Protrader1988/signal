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
console.log(fails ? `JOB 11: ${fails} FAILED` : "JOB 11 ACCEPTANCE PASS");
process.exit(fails ? 1 : 0);
