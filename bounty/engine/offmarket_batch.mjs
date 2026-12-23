// Off-market decision briefs at finder scale (Muse Job 13, item 7). Off-market is the core play: no seller price exists, so the
// platform computes OUR offer: opening offers $80-$100/BSF, negotiating up toward the ceiling ($125/BSF max, $120 standard: the most payable, not offers); the ladder comes from the break-evens. The DOF
// assessed value is not an input (Nikko, Dec 17): it neither selects, ranks nor prices these rows.
//
// Selection: off-market finder candidates (no ask on file), taken in finder rank order. Lots already carrying a live brief in bounty/data/briefs are skipped (that brief governs).
// Outputs:
//   bounty/data/offmarket/index.csv        every briefed row: rank, verdict, the $125 / $120 ceilings, the $80-$100 opening band and ladder, break-evens, route, lane, blockers
//   bounty/data/offmarket/top/<key>.md      full briefs for the first TOP (default 500) ranks, committed
//   $OFFMARKET_ALL_DIR/<batch>/<key>.md     full briefs for every rank (CI packs these into a release asset)
// Usage: node bounty/engine/offmarket_batch.mjs [--limit N] [--top N]
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { brief, DATA_AS_OF } from "./brief.mjs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? +process.argv[i + 1] : d; };
const LIMIT = arg("--limit", Infinity), TOP = arg("--top", 500), BATCH = 500;
const parse = (t) => { const rows = []; let row = [], f = "", q = false;
  for (let i = 0; i < t.length; i++) { const c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; } else if (c === '"') q = true; else if (c === ",") { row.push(f); f = ""; } else if (c === "\n") { row.push(f); rows.push(row); row = []; f = ""; } else if (c !== "\r") f += c; }
  if (f || row.length) { row.push(f); rows.push(row); } const [h, ...r] = rows; return r.filter((x) => x.length > 1).map((x) => Object.fromEntries(h.map((k, i) => [k, x[i] ?? ""]))); };

const cand = parse(fs.readFileSync(path.join(ROOT, "data", "finder_candidates.csv"), "utf8"));
const live = new Set(fs.readdirSync(path.join(ROOT, "data", "briefs")).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3).replace(/_/g, "+")));
const seen = new Set();
// E3: name the filter that keeps each finder candidate out of the off-market index (appended to the finder's universe_exceptions.csv).
{
  const why = (r) => r.price_basis ? `OM1 price basis is ${r.price_basis} (a listed site: priced on its ask, not off-market)` : "";   // Dec 17 (Nikko A2): no DOF filter
  const ef = path.join(ROOT, "data", "universe_exceptions.csv");
  try {
    const keep = fs.readFileSync(ef, "utf8").split("\n").filter((l) => l && !/,OM\d /.test(l));
    const e = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
    const add = cand.filter((r) => r.kind === "off-market").map((r) => [r.bbls, r.address, r.district, "", r.lot_sf, "", why(r)?.split(" ")[0] + " " + "offmarket index", why(r)]).filter((x) => x[7]);
    writeAtomic(ef, [...keep, ...add.map((x) => x.map(e).join(","))].join("\n") + "\n");
  } catch {}
}
const pick = cand.filter((r) => !seen.has(r.bbls) && seen.add(r.bbls)).filter((r) => r.kind === "off-market" && !r.price_basis && !live.has(r.bbls))   // Dec 17 (Nikko A2): every off-market candidate, in finder rank order; DOF assessed value neither ranks nor filters
  .sort((a, b) => +a.rank - +b.rank)
  .slice(0, LIMIT);

const outTopFinal = path.join(ROOT, "data", "offmarket", "top");
const outTop = stageDir(outTopFinal);   // Dec 15: the top briefs are built in top.staging and swapped in after the batch completes
const allDir = process.env.OFFMARKET_ALL_DIR || null;
const sec = (md, n) => md.split(/\n## /).find((s) => s.startsWith(`${n}.`)) || "";
const esc = (v) => { const s = String(v ?? ""); return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };
const cols = ["om_rank", "finder_rank", "key", "address", "district", "units_lawful", "price_basis", "verdict", "ceiling_125", "ceiling_120", "rung_110", "rung_100", "rung_90", "rung_80", "opening_low", "opening_high", "open", "settle", "walk", "terms", "recycle_breakeven_psf", "room_over_floor_psf", "best_stack", "best_stack_be", "lane", "blockers", "brief"];
const t0 = Date.now(); let errs = 0; const done = [], promote = [];
// 1. brief every selected row (md kept only where it will be written)
const tmp = fs.mkdtempSync(path.join(process.env.RUNNER_TEMP || "/tmp", "om-"));
for (const r of pick) {
  let b; try { b = brief(r.bbls.split("+")); } catch (e) { errs++; console.log(`ERROR ${r.bbls}: ${e.message}`); continue; }
  // a lot whose brief finds a real price (our letter, a listing ask, a broker figure) is not off-market: it is promoted to the live
  // brief set (full_run reads promote.txt), so it carries one brief, priced on the real figure
  if (b.row.price_basis !== "NO ACTUAL PRICE") { promote.push(b.key); continue; }   // Dec 18: read from the brief row (the old text match no longer matched any brief)
  const fname = `${b.key.replace(/\+/g, "_")}.md`; writeAtomic(path.join(tmp, fname), b.md);
  const v = /^- (PURSUE|IN-SCREEN|OVER-SCREEN|PASS|UNVERIFIABLE|CLOSED-OR-STALE|NO RECOMMENDATION|NO ACTUAL PRICE):/m.exec(sec(b.md, 10))?.[1] || b.row.recommendation || b.row.state || "";
  const best = Math.max(+(b.row.recycle_breakeven_psf || -1e9), +(b.row.subsidy_best_be || -1e9));
  done.push({ r, b: { key: b.key, row: b.row, md: null }, fname, v, best, o125: b.row.ceiling_125 ?? "", o120: b.row.ceiling_120 ?? "", olo: b.row.opening_low ?? "", ohi: b.row.opening_high ?? "", r110: b.row.rung_110 ?? "", r100: b.row.rung_100 ?? "", r90: b.row.rung_90 ?? "", r80: b.row.rung_80 ?? "",
    basis: /Basis used for the economics: ([^\n$]*?) \$/.exec(b.md)?.[1] || "", blk: sec(b.md, 9).split("\n").slice(1).filter((l) => /^- /.test(l)).map((l) => l.slice(2, 90)).slice(0, 3).join(" | ") });
  if (done.length % 500 === 0) console.log(`${done.length} briefs, ${((Date.now() - t0) / done.length).toFixed(0)} ms each`);
}
// 2. rank by the economics (Job 13: the DOF proxy only filters, it never prices or ranks): PURSUE first, then by break-even room
//    over the $200 floor (best of the bank-route recycle break-even and the best market stack), then finder rank
const order = { PURSUE: 0, HOLD: 1, PASS: 2 };
done.sort((a, b) => (order[a.v] ?? 3) - (order[b.v] ?? 3) || b.best - a.best || +a.r.rank - +b.r.rank);
const lines = [cols.join(",")];
for (const [i, d] of done.entries()) {
  const batch = `b${String(Math.floor(i / BATCH) + 1).padStart(2, "0")}`, src = path.join(tmp, d.fname), row = d.b.row;
  if (i < TOP) fs.copyFileSync(src, path.join(outTop, d.fname));
  if (allDir) { fs.mkdirSync(path.join(allDir, batch), { recursive: true }); fs.copyFileSync(src, path.join(allDir, batch, d.fname)); }
  lines.push([i + 1, d.r.rank, d.b.key, row.address, d.r.district, d.r.units_lawful, d.basis, d.v, d.o125, d.o120, d.r110, d.r100, d.r90, d.r80, d.olo, d.ohi, row.open, row.settle, row.walk,
    row.walk === "" ? "" : +row.walk <= 2000000 ? "cash" : "financed", row.recycle_breakeven_psf, d.best > -1e8 ? (d.best - 200).toFixed(2) : "", row.subsidy_best, row.subsidy_best_be, row.lane, d.blk,
    i < TOP ? `bounty/data/offmarket/top/${d.fname}` : `release asset offmarket-briefs (${batch}/${d.fname})`].map(esc).join(","));
}
fs.rmSync(tmp, { recursive: true, force: true });   // this run's own scratch folder, not an output
commitDir(outTopFinal, "briefs", LIMIT < Infinity);   // a --limit test run may legitimately hold fewer briefs
const n = done.length;
writeAtomic(path.join(ROOT, "data", "offmarket", "promote.txt"), promote.join("\n") + (promote.length ? "\n" : ""));
writeAtomic(path.join(ROOT, "data", "offmarket", "index.csv"), lines.join("\n") + "\n");
writeAtomic(path.join(ROOT, "data", "offmarket", "README.md"), [
  "# Off-market decision briefs", "", DATA_AS_OF, "",
  `Generated ${new Date().toISOString().slice(0, 10)}. ${n} briefs for off-market finder candidates (no ask on file), taken in finder rank order and ranked here by the economics: PURSUE first, then by break-even room over the $200 floor (best of the bank-route recycle and the best market stack), then finder rank. The DOF proxy only selected the rows; it never prices or ranks. ${errs} errors. Lots already carrying a live brief are skipped; ${promote.length} lots whose brief found a real price (our letter, a listing ask, a broker figure) were promoted to the live brief set (promote.txt); duplicate finder rows were briefed once.`, "",
  "Each brief computes our offer on the two lines (Dec 18): opening offers start at $80-$100/BSF of governing floor area and negotiate up toward the ceiling ($125/BSF max, $120/BSF standard: the most payable, not offers); the open / settle / walk ladder comes from the break-evens and never exceeds the $125 ceiling. DOF assessed value does not select, rank or price any row.", "",
  `- index.csv: every row with verdict, the $125 / $120 ceilings, the opening band, ladder, break-evens, route, lane and blockers`,
  `- top/: full briefs for ranks 1-${Math.min(TOP, n)}`,
  `- all ranks: GitHub release "offmarket-briefs" (asset offmarket-briefs.tar.gz, batches of ${BATCH})`, "",
  "Nothing here feeds a letter until Muse verifies it against its test.", ""].join("\n"));
console.log(`offmarket: ${n} briefs, ${promote.length} promoted to the live set (${errs} errors) in ${((Date.now() - t0) / 60000).toFixed(1)} min; top ${Math.min(TOP, n)} committed`);
