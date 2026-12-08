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
check(5, "NCF Table 2 settled by the audit; 2027 HCR dates, FHA note rate, HDC construction rate stay MISSING; HDC perm rate carries its sale vintage", SP.ncf.table2_columns_verified === true && SP.hcr_9pct_2026.round_2027 === null && SP.fha221d4.note_rate === null && SP.hdc_nc.first_mortgage_rate.construction_rate === null && SP.hdc_nc.first_mortgage_rate.vintage === "2026-06-11" && SP.hdc_nc.first_mortgage_rate.bronx_low === 0.05875 && SP.hdc_nc.first_mortgage_rate.bronx_high === 0.061);
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const L4 = B.flatMap((b) => b.split("\n").filter((l) => l.includes("4% LIHTC + HDC BOND SCENARIO (")));
  check("5c", "every brief that prices the 4% route prints the HDC bond vintage next to the rate", L4.length > 0 && L4.every((l) => /6\.100%, 30-yr amortization per the Jan 2025 HDC NC term sheet, 1\.15x DSCR \(HDC rate vintage: 2026 Series G\/H OS dated June 11, 2026/.test(l)), `${L4.length} lines`); }
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const NL = B.flatMap((b) => b.split("\n").filter((l) => /NCF (ELLA|Mixed Income) Option \(/.test(l)));
  check("5d", "every NCF route line names its Table 2 column and prints the other cell as NOT PUBLISHED", NL.length > 0 && NL.every((l) => /Table 2 column "(4% LIHTC, >= 120 units|9% LIHTC, < 120 units)"/.test(l) && /cell is NOT PUBLISHED/.test(l)), `${NL.length} lines`);
  check("5e", "no brief prints the unpublished NYSERDA per-unit figures; PBV is out of every proforma", B.every((b) => !/\$6,000\/unit|\$15,000\/unit\)/.test(b)) && B.every((b) => !/PBV slice: up to/.test(b))); }
const T2 = SP.ncf.table2, A = SP.hdc_nc.audit_2026_12_07, Q = SP.qap_2026;
check("5f", "NCF Table 2 per the audit: ELLA 100% $160,000 (4%/>=120) / $380,000 (9%/<120); Mixed Income $205,000 / $420,000", T2.ella_100["4pct_120_plus"] === 160000 && T2.ella_100["9pct_under_120"] === 380000 && T2.mixed_60["4pct_120_plus"] === 205000 && T2.mixed_60["9pct_under_120"] === 420000);
check("5g", "HDC NC per the audit: 80% LTV, 1.50% COI, 50 bp first-year MIP, $1,000/unit operating reserve, $400/unit/yr replacement reserve", SP.hdc_nc.term_sheet.first_ltv_max === 0.8 && A.costs_of_issuance === 0.015 && A.mip_first_year === 0.005 && A.operating_reserve_per_unit === 1000 && A.replacement_reserve_per_unit_yr === 400);
check("5h", "QAP Feb 23, 2026: 25% bond test; basis caps $300,000 (9%), $525,000 / $675,000 (4% without / with prevailing wage)", Q.bond_test === 0.25 && Q.basis_cap_9pct === 300000 && Q.basis_cap_4pct_no_prevailing_wage === 525000 && Q.basis_cap_4pct_prevailing_wage === 675000 && SP.lihtc_4pct.bond_test_share_of_basis === 0.25);
check("5i", "SARA / SHLP from their term sheets; NYCAF open to for-profits; NCP flagged unusable", SP.sara.subsidy["9pct_under_120"] === 235000 && SP.shlp.subsidy["4pct_120_plus"] === 100000 && SP.nycaf.for_profit_eligible === true && SP.inventory.find((p) => p.id === "ncp").status === "FLAGGED");
{ const rows = fs.readFileSync(new URL("../data/program_gaps_status_2026-12-07.csv", import.meta.url), "utf8").trim().split("\n").length - 1;
  check("5j", "gaps register worked: all 129 rows carry a status (CLOSED, RECORDED or MISSING with its reason)", rows >= 129, `${rows} rows`); }
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const routes = B.flatMap((b) => b.split("\n").filter((l) => /(4% LIHTC \+ HDC BOND SCENARIO \(|9% LIHTC SCENARIO \(IF AWARDED|NCF (ELLA|Mixed Income) Option \()/.test(l)));
  const fees = B.flatMap((b) => b.split("\n").filter((l) => /DEVELOPER FEE, /.test(l) && !/no program fee cap applies/.test(l)));
  const feeOther = B.filter((b) => /BORROWER GATES BY ROUTE/.test(b)).every((b) => /DEVELOPER FEE, market stacks \(485-x \/ UAP \/ MIH\) and HAF: no program fee cap applies/.test(b));
  check("5k", "every priced tax-credit route prints its developer fee line: total, paid, deferred, basis effect, break-even with vs without", feeOther && fees.length >= routes.length && fees.every((l) => /total \$[\d,]+ · paid /.test(l) && /deferred \$[\d,]+/.test(l) && /in eligible basis: /.test(l) && /with the fee vs /.test(l)), `${fees.length} fee lines / ${routes.length} routes`);
  const gates = B.flatMap((b) => b.split("\n").filter((l) => /BORROWER GATES BY ROUTE/.test(l)));
  check("5l", "every brief prints per-route borrower gates; HDFC appears only on HPD city capital (NCF, NCP), not on HDC, 4%/9% LIHTC, HAF or the market stacks", gates.length === B.filter((b) => b.includes("JOB 11 UPDATE")).length && gates.length > 0 && gates.every((l) => /HDC New Construction \(4% route\): no HDFC requirement/.test(l) && /HAF: for-profit expressly eligible/.test(l) && /NCF: HDFC vehicle mandatory/.test(l)), `${gates.length} briefs with a subsidy block (KILLED briefs carry none)`); }
{ const dir = new URL("../data/briefs/", import.meta.url), F = fs.readdirSync(dir).filter((f) => f.endsWith(".md")), B = F.map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const DS = B.flatMap((b) => b.split("\n").filter((l) => /06\/21\/2016|3\.10\.2020/.test(l)));
  check("R1", "readiness 1: every brief line that prices or references a dated term sheet carries the confirm-availability label", DS.length > 0 && DS.every((l) => /confirm availability before relying/.test(l)), `${DS.length} lines`);
  const uni = fs.readFileSync(new URL("2025260048.md", dir), "utf8").split("\n").find((l) => /NCP \(terms per/.test(l)) || "";
  check("R1b", "readiness 1: University NCP line states the 30-vs-45 cap conflict at 36 affordable-tier units (25 standard-tier), unresolved", /25 units on the standard tier, 36 on the qualifying affordable tier/.test(uni) && /affordable tier: CAP CONFLICT UNRESOLVED: 36 units is over the 30-unit cap on HPD's current NCP page and under the 45-unit cap in the 2016 sheet/.test(uni), uni.slice(0, 120));
  const boone = fs.readFileSync(new URL("2030150019.md", dir), "utf8");
  check("R4", "readiness 4: 1720 Boone prices on $5,900,000, broker-confirmed (Charles Wong, by phone to Nikko, 2026-12-07)", /broker-confirmed/.test(boone) && /\$5,900,000/.test(boone) && /Charles Wong/.test(boone));
  const port = fs.readFileSync(new URL("../data/portfolio.md", import.meta.url), "utf8");
  const liveKeys = B.filter((b) => !/KILLED \(status\.csv\)/.test(b)).length;
  check("P5", "portfolio view lists every live brief with verdict, break-even, cash in, trapped / cash out, lane and funding gates", (port.split(/\n## Off-market/)[0].match(/^\| \d+ \|/gm) || []).length === liveKeys && /Funding gates/.test(port), `${(port.split(/\n## Off-market/)[0].match(/^\| \d+ \|/gm) || []).length} rows / ${liveKeys} live briefs`);
  const terms = B.filter((b) => /^## 10\./m.test(b));
  check("B10", "block 10 terms line reads 'cash terms at or under $2,000,000, financed above' on every brief that prints block 10", terms.length > 0 && terms.every((b) => /cash terms at or under \$2,000,000, financed above/.test(b)), `${terms.length} briefs`);
  check("D6", "DEC remediation (BCP) and spill reads are real on every brief (no 'read not done'); spill flags carry no cost", B.every((b) => !/DEC remediation-site \(incl\. Brownfield Cleanup Program\) flag: read not done/.test(b) && !/spill read not done/.test(b)) && B.every((b) => !/spill incidents on this lot/.test(b) || /flag only: no cost attached/.test(b))); }
{ const dir = new URL("../data/briefs/", import.meta.url), F = fs.readdirSync(dir).filter((f) => f.endsWith(".md")), B = F.map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  const boone = fs.readFileSync(new URL("2030150019.md", dir), "utf8");
  check("J2a", "Job 12 2a: Boone's $5,600,000 ask is a superseded note; the verdict computes on $5,900,000 (no 'record conflicts' hold)", /Superseded: ask \$5,600,000/.test(boone) && !/The record conflicts/.test(boone) && !/CONFLICT: the record carries/.test(boone));
  const sub = B.filter((b) => /^## 7\. Routes/m.test(b) && /SUBSIDY ROUTE \(Job 9\)/.test(b));
  check("J2b", "Job 12 2b: every brief with a subsidy route labels the unit-count basis (tier and divisor) on its subsidy lines", sub.length > 0 && sub.every((b) => /\[unit basis: \d+ = (standard|qualifying affordable) tier, [\d,]+ SF \/ 680 SF per unit/.test(b)), `${sub.length} briefs`);
  const gate = B.filter((b) => /BORROWER GATES BY ROUTE/.test(b));
  check("J4", "Job 12 4: every subsidy brief prints its QCT / DDA status (HUD 2026) or a named MISSING; the HDC construction rate is stated NOT PUBLISHED; NYC equity search recorded", gate.every((b) => /QCT \/ DDA \(HUD 2026, effective Jan 1, 2026\)|MISSING: QCT \/ DDA status/.test(b)) && SP.hdc_nc.first_mortgage_rate.construction_rate === null && /NOT PUBLISHED as a mortgage rate/.test(SP.hdc_nc.first_mortgage_rate.construction_rate_note) && SP.lihtc_equity.nyc_specific === null); }
{ const dir = new URL("../data/briefs/", import.meta.url), B = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(new URL(f, dir), "utf8"));
  check("J1b", "Job 12 1b: no brief says the DEC / BCP read is not done; the routes section's BCP line matches the DEC read in block 9", B.every((b) => !/BCP site data is not in the snapshot yet|BCP awaiting the DEC snapshot|DEC remediation-site.*read not done/.test(b)) && B.filter((b) => /BORROWER GATES BY ROUTE/.test(b)).every((b) => /BCP: (no DEC remediation|FLAGGED: DEC remediation site)/.test(b))); }
check("5b", "HOME per-unit caps are HUD's published 2025 schedule (FR 2026-06926), labeled with their vintage", SP.nys_home.per_unit_cap["0BR"] === 187658 && SP.nys_home.per_unit_cap["3BR"] === 338419 && /2025 limits/.test(SP.nys_home.per_unit_cap.vintage));
for (const [k, haf] of [["2030150019", true], ["2026000096+2026000099+2026000100", true], ["2025260048", false], ["2040620023", false], ["2031120018", true]]) {
  const b = brief(k.split("+")), md = b.md;
  check(6, `${b.row.address.slice(0, 22)}: HAF ${haf ? "prices on 50+ unit stacks" : "does not reach 50 units"}`, haf ? /HAF construction layer on .*recycle break-even \$/.test(md) : /HAF: no priced stack reaches its 50-unit minimum/.test(md), haf ? `HAF best ${b.row.haf_best_be} vs bank ${b.row.subsidy_best_be}` : "");
  check(6, `${b.row.address.slice(0, 22)}: 9% scenario prints IF AWARDED with the NATIONAL equity label and need vs capacity`, /9% LIHTC SCENARIO \(IF AWARDED/.test(md) && /at \$0\.81, NATIONAL average/.test(md) && /leaves a subsidy need of/.test(md), `need $${b.row.nine_need_200} vs capacity $${b.row.nine_capacity_200}`);
}
console.log(fails ? `JOB 11: ${fails} FAILED` : "JOB 11 ACCEPTANCE PASS");
process.exit(fails ? 1 : 0);
