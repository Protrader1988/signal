// Portfolio view (Job 10, Part 5): every live brief in one sequenced table, from the same regeneration as the briefs.
// Reads bounty/data/briefs/briefs.csv and subsidy_params.json; writes bounty/data/portfolio.md. Nothing is estimated here:
// every figure is a brief field; a blank brief field prints as "n/a".
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const SP = JSON.parse(fs.readFileSync(path.join(ROOT, "engine", "subsidy_params.json"), "utf8"));
const parseCSV = (t) => {
  const rows = []; let row = [], f = "", q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"' && t[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; }
    else if (c === '"') q = true; else if (c === ",") { row.push(f); f = ""; } else if (c === "\n") { row.push(f); rows.push(row); row = []; f = ""; } else if (c !== "\r") f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  const [h, ...r] = rows; return r.filter((x) => x.length > 1).map((x) => Object.fromEntries(h.map((k, i) => [k, x[i] ?? ""])));
};
const B = parseCSV(fs.readFileSync(path.join(ROOT, "data", "briefs", "briefs.csv"), "utf8"));
const live = B.filter((r) => !/KILLED/i.test(r.status + " " + r.state + " " + r.recommendation));
const n = (v) => (v === "" || v == null || isNaN(+v) ? null : +v);
const $ = (v) => (n(v) == null ? "n/a" : (n(v) < 0 ? "-$" : "$") + Math.round(Math.abs(n(v))).toLocaleString());
const psf = (v) => (n(v) == null ? "n/a" : "$" + n(v).toFixed(2));
const order = { PURSUE: 0, HOLD: 1, PASS: 2 };
live.sort((a, b) => (order[a.recommendation] ?? 3) - (order[b.recommendation] ?? 3) || (n(b.subsidy_best_be) ?? n(b.recycle_breakeven_psf) ?? 0) - (n(a.subsidy_best_be) ?? n(a.recycle_breakeven_psf) ?? 0));

// funding-calendar gates each deal depends on, from the params and the brief's own route fields
const CAL = [
  ["AHP member agreement", "Jan 8, 2027", SP.ahp?.member_agreement_due],
  ["Buildings of Excellence R7", "Jan 20, 2027", null],
  ["AHP round opens", "Feb 8, 2027", SP.ahp?.round_opens],
];
const gates = (r) => {
  const g = [];
  if (r.haf_best) g.push("HAF: rolling, non-competitive (50+ units)");
  if (n(r.four_be) != null && r.four_beats_best !== "UNDER_50_UNITS") g.push("4% + HDC: HDC bond allocation; HDC 2026 Series K/L/M terms due Dec 15");
  if (r.ncf_path === "9%" || n(r.nine_be) != null) g.push("9% / NCF-9%: HCR 2027 round dates MISSING; AHP Jan 8 / Feb 8, 2027");
  if (r.ncf_path === "4%") g.push("NCF 4%: HPD pipeline (rolling)");
  return g.join(" · ") || "none (market route)";
};
const lines = [
  `# BOUNTY portfolio view`,
  ``,
  `Generated ${new Date().toISOString().slice(0, 10)} from bounty/data/briefs/briefs.csv (same regeneration as the briefs; acceptance run bounty/data/acceptance_run.md). ${live.length} live briefs; KILLED briefs excluded. Sequenced PURSUE, then HOLD, then PASS; within each, by the best market-route break-even, highest first.`,
  ``,
  `Cash columns are the base case at the $200/SF build floor (bank rule). "Trapped" is cash left in after the refinance; a negative figure is cash out. Affordable routes (4%, NCF, 9%) are scenarios outside the verdict and print here as the hard cost each covers.`,
  ``,
  `| # | Site | Verdict | Lane | Price basis | Base break-even | Best market stack (break-even) | With HAF | Cash in at $200 | Trapped / cash out at $200 | 4% + HDC | NCF (path) | 9% HCR | Funding gates |`,
  `|---|---|---|---|---|---|---|---|---|---|---|---|---|---|`,
  ...live.map((r, i) => `| ${i + 1} | ${r.address} (${r.key}) | ${r.recommendation || "n/a"} | ${r.lane || "n/a"} | ${$(r.price)} (${r.price_basis || "n/a"}) | ${psf(r.recycle_breakeven_psf)} | ${r.subsidy_best ? `${r.subsidy_best} (${psf(r.subsidy_best_be)})` : "n/a"} | ${psf(r.haf_best_be)} | ${$(r.cash_in_200)} | ${n(r.trapped_200) == null ? "n/a" : n(r.trapped_200) > 0 ? "trapped " + $(r.trapped_200) : "cash out " + $(-n(r.trapped_200))} | ${psf(r.four_be)} | ${n(r.ncf_ella_be) == null ? "n/a" : psf(r.ncf_ella_be) + " ELLA / " + psf(r.ncf_mixed_be) + " Mixed (" + r.ncf_path + ")"} | ${psf(r.nine_be)} | ${gates(r)} |`),
  ``,
  `## Funding calendar`,
  ``,
  ...CAL.map(([k, d]) => `- ${d}: ${k}`),
  `- Dec 15, 2026: HDC 2026 Series K/L/M delivers; the 4% route swaps to its final official-statement terms`,
  `- MISSING: HCR 2027 9% round dates (not published)`,
  ``,
  `## Partner lanes (signed off by Nikko 2026-12-06)`,
  ``,
  `- MICHAEL: deep-subsidy (B2) in the Bronx at 40-100 units`,
  `- JOHN: B2 outside the Bronx, any deal at 100+ units, or an oversized market-rate loan`,
  `- SOLO: everything else`,
  ``,
  `Nothing in this view feeds a letter.`,
];
fs.writeFileSync(path.join(ROOT, "data", "portfolio.md"), lines.join("\n") + "\n");
console.log(`portfolio: ${live.length} live briefs written to bounty/data/portfolio.md`);
