// Job 11 coverage table: every program in the inventory with its status, lane, source, read date and reason.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { SP } from "./subsidy.mjs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "data", "program_coverage.md");
const FAM = { A: "Abatements / exemptions", B: "Zoning value", C: "Credits", D: "HDC / HPD shelf", E: "HPD capital", F: "HCR / NYS / FHLB", G: "Federal financing", H: "Operating", I: "Acquisition capital", J: "Energy" };
const inv = SP.inventory, counts = {};
for (const p of inv) counts[p.status] = (counts[p.status] || 0) + 1;
const esc = (s) => String(s ?? "").replace(/\|/g, "/");
let md = `# BOUNTY program coverage (Job 11)\n\nGenerated ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC from bounty/engine/subsidy_params.json. ${inv.length} programs: ${Object.entries(counts).map(([k, v]) => `${v} ${k}`).join(", ")}. The table is the deliverable, not a claim of completeness: a program that cannot be sourced stays here as MISSING with its reason.\n\nStatus key: PRICED = enters the stack math from sourced parameters. STRUCTURE-ONLY = sourced rules, but a needed input is MISSING or the program is not confirmed current. FLAGGED = belongs to a lane no current brief is in, or is expired / terminated / VERIFY. MISSING = the program's own terms were not sourced.\n`;
for (const f of Object.keys(FAM)) {
  const rows = inv.filter((p) => p.family === f); if (!rows.length) continue;
  md += `\n## ${f}. ${FAM[f]}\n\n| Program | Status | Lane | Borrower gate | Key parameters | Source | Read | Reason |\n|---|---|---|---|---|---|---|---|\n`;
  const kp = (o) => Object.entries(o || {}).filter(([k]) => k !== "see").map(([k, v]) => `${k}: ${typeof v === "object" && v !== null ? Object.entries(v).map(([a, b]) => `${a} ${b}`).join("; ") : v === null ? "MISSING" : v}`).join("; ");
  for (const p of rows) md += `| ${esc(p.name)} | ${p.status} | ${esc(p.lane)} | ${esc(p.borrower_gate) || "NOT PUBLISHED / not read"} | ${esc(kp(p.params)) || "-"} | ${esc(p.source)} | ${p.read} | ${esc(p.reason)} |\n`;
}
writeAtomic(OUT, md); console.log(`coverage table: ${inv.length} programs (${Object.entries(counts).map(([k, v]) => `${v} ${k}`).join(", ")}) -> ${OUT}`);
