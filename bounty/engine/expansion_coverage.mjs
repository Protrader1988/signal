// Job 15: renders the expansion program inventories (reference data, not live) to bounty/data/expansion_program_coverage.md
import fs from "fs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
const files = ["westchester_programs", "nj_programs", "ct_programs"];
const CLASSES = ["PRICED", "STRUCTURE-ONLY", "FLAGGED", "MISSING"];
const esc = s => String(s ?? "-").replace(/\|/g, "/").replace(/\n/g, " ");
let out = [`# BOUNTY expansion program inventories (Job 15)\n`, `Generated ${new Date().toISOString().slice(0,16).replace("T"," ")} UTC from bounty/rules/expansion/*.json. Reference data only: no geography is live, no parcels, briefs or verdicts. Status key as in program_coverage.md; PRICED here means the published figure would enter the stack as an IF-AWARDED scenario once the geography opens.\n`];
const counts = {};
for (const f of files) {
  const d = JSON.parse(fs.readFileSync(`bounty/rules/expansion/${f}.json`, "utf8"));
  const c = Object.fromEntries(CLASSES.map(k => [k, d.programs.filter(p => p.status === k).length]));
  const bad = d.programs.filter(p => !CLASSES.includes(p.status));
  if (bad.length) { console.error("bad status", f, bad.map(b => b.program)); process.exit(1); }
  counts[f] = { total: d.programs.length, ...c };
  out.push(`\n## ${d.geography}\n\nHub: ${d.hub.url} (${d.hub.read}). Inventory date ${d.inventory_date}. ${d.programs.length} programs: ${CLASSES.map(k => `${c[k]} ${k}`).join(", ")}.\n`);
  if (d.funding_gate) out.push(`\n**Funding gate:** ${d.funding_gate.name}. ${d.funding_gate.rule}\n`);
  if (d.county_requirements) out.push(`\n**County requirements:** universal design: ${d.county_requirements.universal_design.rule}. Affirmative marketing: ${d.county_requirements.affirmative_marketing.rule}.\n`);
  if (d.stack_with_nys_hcr) out.push(`\n**Stack with NYS HCR:**\n\n${d.stack_with_nys_hcr.map(s => `- ${s}`).join("\n")}\n`);
  if (d.town_note_8_30g) out.push(`\n**8-30g (program-side note):** ${d.town_note_8_30g.rule} ${d.town_note_8_30g.list_read}\n`);
  out.push(`\n| Program | Agency | Status | Key terms | Sponsor gates | Not published | Source | Read | Reason |\n|---|---|---|---|---|---|---|---|---|\n`);
  for (const p of d.programs) out.push(`| ${esc(p.program)} | ${esc(p.agency)} | ${p.status} | ${esc(p.key_terms.join("; ") || "-")} | ${esc(p.sponsor_gates)} | ${esc(p.not_published)} | ${esc(p.source)} | ${p.read} | ${esc(p.reason)} |\n`);
}
writeAtomic("bounty/data/expansion_program_coverage.md", out.join(""));
console.log(JSON.stringify(counts));
// Expansion zoning rule (2026-12-08; 6+ test from 2026-12-08 23:26 EST): a town counts as capable (6+ units; 20+ builds first) only with its own code's district and section cited from an official source.
{ const T = JSON.parse(fs.readFileSync("bounty/rules/expansion/town_scope_draft.json", "utf8")), bad = [];
  for (const g of T.sequence) for (const t of g.towns) { const z = t.zoning_record; if ((t.as_of_right_20_plus === true || t.as_of_right_6_plus === true) && !(z && z.district && z.code_section && /^https?:\/\//.test(z.official_source_url || "") && z.read_date)) bad.push(t.town); }
  console.log(`${bad.length ? "FAIL" : "PASS"}  X1. expansion zoning rule: every town counted 6+ or 20+ unit capable cites its own code's district, section and official source — ${bad.length ? bad.join(", ") : T.sequence.reduce((n, g) => n + g.towns.filter((t) => t.as_of_right_20_plus === true || t.as_of_right_6_plus === true).length, 0) + " towns counted"}`);
  if (bad.length) process.exitCode = 1; }
