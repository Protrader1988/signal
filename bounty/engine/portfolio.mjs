// Portfolio view (Job 10, Part 5): every live brief in one sequenced table, from the same regeneration as the briefs.
// Reads bounty/data/briefs/briefs.csv and subsidy_params.json; writes bounty/data/portfolio.md. Nothing is estimated here:
// every figure is a brief field; a blank brief field prints as "n/a".
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped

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
const OM = (() => { try { return parseCSV(fs.readFileSync(path.join(ROOT, "data", "offmarket", "index.csv"), "utf8")); } catch { return []; } })();
const asOf = (() => { const b = B.map((r) => String(r.generated_utc || "").slice(0, 10)).filter(Boolean).sort(); return b[b.length - 1] || "n/a"; })();
const ACRIS_THRU = (() => { try { const f = fs.readdirSync(path.join(ROOT, "data", "briefs")).find((x) => x.endsWith(".md")); return /ACRIS recordings through (\d{4}-\d{2}-\d{2})/.exec(fs.readFileSync(path.join(ROOT, "data", "briefs", f), "utf8"))?.[1] || "n/a"; } catch { return "n/a"; } })();
const live = B.filter((r) => !/KILLED/i.test(r.status + " " + r.state + " " + r.recommendation));
const n = (v) => (v === "" || v == null || isNaN(+v) ? null : +v);
const SPE = JSON.parse(fs.readFileSync(path.join(ROOT, "engine", "subsidy_params.json"), "utf8")).lihtc_equity;
const $ = (v) => (n(v) == null ? "n/a" : (n(v) < 0 ? "-$" : "$") + Math.round(Math.abs(n(v))).toLocaleString());
const psf = (v) => (n(v) == null ? "n/a" : "$" + n(v).toFixed(2));
const order = { PURSUE: 0, "IN-SCREEN": 1, "OVER-SCREEN": 2, PASS: 3, UNVERIFIABLE: 4 };   // Dec 18: two-lines bands (OVER-ASK retired)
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
  `**Data as of:** briefs regenerated ${asOf}; each brief prints its own city-snapshot and ACRIS dates (ACRIS recordings through ${ACRIS_THRU}).`,
  ``,
  `Generated ${new Date().toISOString().slice(0, 10)} from bounty/data/briefs/briefs.csv (same regeneration as the briefs; acceptance run bounty/data/acceptance_run.md). ${live.length} live briefs; KILLED briefs excluded. Sequenced PURSUE, then HOLD, then PASS; within each, by the best market-route break-even, highest first.`,
  ``,
  `Cash columns are the base case at the $200/SF build floor (bank rule). "Trapped" is cash left in after the refinance; a negative figure is cash out. Affordable routes (4%, NCF, 9%) are scenarios outside the verdict and print here as the hard cost each covers.`,
  ``,
  `| # | Site | Verdict | Lane | Price basis | Base break-even | Best market stack (break-even) | With HAF | Cash in at $200 | Trapped / cash out at $200 | 4% + HDC | NCF (path) | 9% HCR | Funding gates |`,
  `|---|---|---|---|---|---|---|---|---|---|---|---|---|---|`,
  ...live.map((r, i) => `| ${i + 1} | ${r.address} (${r.key}) | ${r.recommendation || "n/a"} | ${r.lane || "n/a"} | ${$(r.price)} (${r.price_basis || "n/a"}) | ${psf(r.recycle_breakeven_psf)} | ${r.subsidy_best ? `${r.subsidy_best} (${psf(r.subsidy_best_be)})` : "n/a"} | ${psf(r.haf_best_be)} | ${$(r.cash_in_200)} | ${n(r.trapped_200) == null ? "n/a" : n(r.trapped_200) > 0 ? "trapped " + $(r.trapped_200) : "cash out " + $(-n(r.trapped_200))} | ${(n(r.four_be) == null && SPE.price_4pct == null ? "MISSING (4% equity price, Job 16)" : psf(r.four_be))} | ${n(r.ncf_ella_be) == null ? (r.ncf_path === "4%" && SPE.price_4pct == null ? "MISSING (4% equity price, Job 16)" : "n/a") : psf(r.ncf_ella_be) + " ELLA / " + psf(r.ncf_mixed_be) + " Mixed (" + r.ncf_path + ")"} | ${psf(r.nine_be)} | ${gates(r)} |`),
  ``,
  ...(OM.length ? [`## Off-market: our computed offers (${OM.length.toLocaleString()} lots, ranked)`, ``,
    `No seller price exists for these lots. Each brief computes our offer on the two lines: opening offers $80-$100/BSF of governing floor area, negotiating up toward the ceiling ($125/BSF max, $120/BSF standard: the most payable, not offers); the ladder comes from the break-evens. Ranked PURSUE first, then by break-even room over the $200 floor. The DOF market-value proxy only selected them. Full briefs: ranks 1-500 in bounty/data/offmarket/top/, all ranks in the GitHub release "offmarket-briefs". The first 500 rows print below; all rows are in bounty/data/offmarket/index.csv and the HTML view.`, ``,
    `| Rank | Site | Verdict | Units | Ask | Ceiling $125 absolute / $120 std | Rung @$110 / @$100 / @$90 / @$80 (no ask: off-market, no discount figure) | Open | Settle | Walk | Recycle break-even | Room over $200 | Best stack | Lane |`, `|---|---|---|---|---|---|---|---|---|---|---|---|---|---|`,
    ...OM.slice(0, 500).map((r) => `| ${r.om_rank} | ${r.address} (${r.key}) | ${r.verdict} | ${r.units_lawful} | none (off-market) | ${$(r.ceiling_125)} / ${$(r.ceiling_120)} | ${$(r.rung_110)} / ${$(r.rung_100 || r.opening_high)} / ${$(r.rung_90)} / ${$(r.rung_80 || r.opening_low)} | ${$(r.open)} | ${$(r.settle)} | ${$(r.walk)} | ${psf(r.recycle_breakeven_psf)} | ${r.room_over_floor_psf === "" ? "n/a" : "$" + r.room_over_floor_psf} | ${r.best_stack || "n/a"} (${psf(r.best_stack_be)}) | ${r.lane} |`), ``] : []),
  `## Funding calendar`,
  ``,
  ...CAL.map(([k, d]) => `- ${d}: ${k}`),
  `- Dec 13, 2026: HDC 2026 Series K/L/M swap EXECUTED early (Nikko); priced on the K/L/M Preliminary OS of Dec 2, 2026 (anticipated Bronx rates 7.000%-7.100%, replacing June G/H 5.875%-6.100%); final OS terms replace it when read`,
  `- Dec 16, 2026: HDC K/L/M final OS (dated Dec 9, 2026; delivered Dec 15) read: Bronx new-construction rates unchanged at 7.000%-7.100%; vintage moved to the final OS`,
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
writeAtomic(path.join(ROOT, "data", "portfolio.md"), lines.join("\n") + "\n");
console.log(`portfolio: ${live.length} live briefs written to bounty/data/portfolio.md`);

// Sortable HTML view (site/bounty-portfolio.html): same rows, click a header to sort; filter by verdict and lane.
{
  const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const cols = ["#", "Site", "Verdict", "Lane", "Price basis", "Base break-even", "Best market stack", "With HAF", "Cash in at $200", "Trapped (+) / cash out (-) at $200", "4% + HDC", "NCF", "9% HCR", "Funding gates"];
  const rowsH = live.map((r, i) => [i + 1, `${r.address} (${r.key})`, r.recommendation || "n/a", r.lane || "n/a", `${$(r.price)} (${r.price_basis || "n/a"})`, psf(r.recycle_breakeven_psf), r.subsidy_best ? `${r.subsidy_best} (${psf(r.subsidy_best_be)})` : "n/a", psf(r.haf_best_be), $(r.cash_in_200), $(r.trapped_200), (n(r.four_be) == null && SPE.price_4pct == null ? "MISSING (4% equity price, Job 16)" : psf(r.four_be)), n(r.ncf_ella_be) == null ? (r.ncf_path === "4%" && SPE.price_4pct == null ? "MISSING (4% equity price, Job 16)" : "n/a") : `${psf(r.ncf_ella_be)} ELLA / ${psf(r.ncf_mixed_be)} Mixed (${r.ncf_path})`, psf(r.nine_be), gates(r)]);
  const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BOUNTY portfolio</title>
<style>body{font:14px/1.4 system-ui,sans-serif;margin:16px;color:#1b1f24}h1{font-size:20px;margin:0 0 4px}p{margin:4px 0 10px;color:#555}table{border-collapse:collapse;width:100%}th,td{border-bottom:1px solid #ddd;padding:6px 8px;text-align:left;vertical-align:top}th{position:sticky;top:0;background:#f4f5f7;cursor:pointer;white-space:nowrap}td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}.PURSUE{color:#0a6b2e;font-weight:600}.HOLD{color:#8a5a00;font-weight:600}.PASS{color:#8a1c1c;font-weight:600}select{margin-right:8px}.wrap{overflow-x:auto}</style></head><body>
<h1>BOUNTY portfolio</h1><p><b>Data as of:</b> briefs regenerated ${asOf}; ACRIS recordings through ${ACRIS_THRU}. Generated ${new Date().toISOString().slice(0, 10)} from the same regeneration as the briefs. ${live.length} live briefs (KILLED excluded). Cash figures: base case at the $200/SF build floor, bank rule. Affordable routes are scenarios outside the verdict. Nothing here feeds a letter.</p>
<p>Verdict <select id="fv"><option value="">all</option><option>PURSUE</option><option>IN-SCREEN</option><option>OVER-SCREEN</option><option>PASS</option><option>UNVERIFIABLE</option></select> Lane <select id="fl"><option value="">all</option><option>SOLO</option><option>MICHAEL</option><option>JOHN</option></select></p>
<div class="wrap"><table id="t"><thead><tr>${cols.map((c, i) => `<th data-i="${i}">${esc(c)}</th>`).join("")}</tr></thead><tbody>
${rowsH.map((r) => `<tr data-v="${esc(r[2])}" data-l="${esc(r[3])}">${r.map((c, i) => `<td class="${i === 2 ? esc(c) : /^[-$\d]/.test(String(c)) ? "n" : ""}">${esc(c)}</td>`).join("")}</tr>`).join("\n")}
</tbody></table></div>
${OM.length ? `<h2 style="font-size:16px">Off-market: our computed offers (${OM.length.toLocaleString()} lots, ranked)</h2><p>No seller price exists. Opening offers start at $80-$100/BSF and negotiate up toward the ceiling ($125/BSF max, $120/BSF standard: the most payable, not offers); the ladder comes from the break-evens. Ranked PURSUE first, then by break-even room over the $200 floor; the DOF proxy only selected them. Full briefs: ranks 1-500 in bounty/data/offmarket/top/, all ranks in the GitHub release "offmarket-briefs".</p><div class="wrap"><table id="t2"><thead><tr>${["Rank", "Site", "Verdict", "Units", "Ask", "Ceiling $125 absolute / $120 std", "Rung @$110 / @$100 / @$90 / @$80 (no ask, no discount figure)", "Open", "Settle", "Walk", "Recycle break-even", "Room over $200", "Best stack", "Lane"].map((c, i) => `<th data-i="${i}">${esc(c)}</th>`).join("")}</tr></thead><tbody>
${OM.map((r) => `<tr data-v="${esc(r.verdict)}" data-l="${esc(r.lane)}">${[r.om_rank, `${r.address} (${r.key})`, r.verdict, r.units_lawful, "none (off-market)", `${$(r.ceiling_125)} / ${$(r.ceiling_120)}`, `${$(r.rung_110)} / ${$(r.rung_100 || r.opening_high)} / ${$(r.rung_90)} / ${$(r.rung_80 || r.opening_low)}`, $(r.open), $(r.settle), $(r.walk), psf(r.recycle_breakeven_psf), r.room_over_floor_psf === "" ? "n/a" : "$" + r.room_over_floor_psf, `${r.best_stack || "n/a"} (${psf(r.best_stack_be)})`, r.lane].map((c, i) => `<td class="${i === 2 ? esc(c) : /^[-$\d]/.test(String(c)) ? "n" : ""}">${esc(c)}</td>`).join("")}</tr>`).join("\n")}
</tbody></table></div>` : ""}
<h2 style="font-size:16px">Funding calendar</h2><ul><li>Dec 13, 2026 (swap executed early on the K/L/M Preliminary OS of Dec 2, 2026; final OS pending). Dec 15, 2026: HDC 2026 Series K/L/M delivered; Dec 16: final OS (dated Dec 9) read, Bronx rates unchanged (7.000%-7.100%), vintage moved to the final OS</li><li>Jan 8, 2027: FHLBNY AHP member participation agreement due</li><li>Jan 20, 2027: NYSERDA Buildings of Excellence Round 7 due</li><li>Feb 8, 2027: AHP round opens</li><li>MISSING: HCR 2027 9% round dates and TA sessions (not published)</li><li>Site-control deadlines: none on record (no deal in letters_log.csv or live_deals.csv carries one)</li></ul>
<script>
let dir={};
const val=(td)=>{const s=td.textContent.trim();const m=s.replace(/[$,]/g,'').match(/^-?\\d+(\\.\\d+)?/);return m&&/^[-$\\d]/.test(s)?parseFloat(m[0]):s.toLowerCase();};
document.querySelectorAll('table').forEach(t=>t.tHead.addEventListener('click',e=>{const th=e.target.closest('th');if(!th)return;const tb=t.tBodies[0];const i=+th.dataset.i;const k=t.id+i;dir[k]=!dir[k];const rs=[...tb.rows];rs.sort((a,b)=>{const x=val(a.cells[i]),y=val(b.cells[i]);const c=(typeof x==='number'&&typeof y==='number')?x-y:String(x).localeCompare(String(y));return dir[k]?c:-c;});rs.forEach(r=>tb.appendChild(r));}));
const f=()=>{const v=document.getElementById('fv').value,l=document.getElementById('fl').value;document.querySelectorAll('tbody tr').forEach(r=>{r.style.display=(!v||r.dataset.v===v)&&(!l||r.dataset.l===l)?'':'none';});};
document.getElementById('fv').onchange=f;document.getElementById('fl').onchange=f;
</script></body></html>`;
  writeAtomic(path.join(ROOT, "..", "site", "bounty-portfolio.html"), html);
  console.log("portfolio: site/bounty-portfolio.html written");
}
