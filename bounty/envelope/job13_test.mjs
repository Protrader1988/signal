// Job 13 consistency audit: cross-checks inside every brief (Muse, 2026-12-08). Each check reads the brief text and its briefs.csv row;
// every failing brief is named, so a defect cannot hide behind a pass count.
import fs from "node:fs";

const dir = new URL("../data/briefs/", import.meta.url);
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".md"));
const csv = (t) => { const rows = []; let row = [], f = "", q = false;
  for (let i = 0; i < t.length; i++) { const c = t[i]; if (q) { if (c === '"' && t[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; } else if (c === '"') q = true; else if (c === ",") { row.push(f); f = ""; } else if (c === "\n") { row.push(f); rows.push(row); row = []; f = ""; } else if (c !== "\r") f += c; }
  if (f || row.length) { row.push(f); rows.push(row); } const [h, ...r] = rows; return r.filter((x) => x.length > 1).map((x) => Object.fromEntries(h.map((k, i) => [k, x[i] ?? ""]))); };
const rows = Object.fromEntries(csv(fs.readFileSync(new URL("briefs.csv", dir), "utf8")).map((r) => [r.key.replace(/\+/g, "_"), r]));
const num = (s) => +String(s).replace(/[$,]/g, "");
let pass = 0, fail = 0;
const check = (id, name, bad) => { if (bad.length) { fail++; console.log(`FAIL  ${id}. ${name} — ${bad.length} brief(s): ${bad.slice(0, 6).join(" | ")}`); } else { pass++; console.log(`PASS  ${id}. ${name}`); } };
const sec = (md, n) => { const m = md.split(/\n## /).find((s) => s.startsWith(`${n}.`)); return m || ""; };

const B = files.map((f) => ({ f, key: f.replace(/\.md$/, ""), md: fs.readFileSync(new URL(f, dir), "utf8") })).map((b) => ({ ...b, row: rows[b.key] || {} }));
const decided = B.filter((b) => /^- (PURSUE|IN-SCREEN|OVER-SCREEN|PASS|UNVERIFIABLE):/m.test(sec(b.md, 10)) && !/KILLED \(status\.csv\)/.test(b.md));

// C1 verdict vs break-even vs the $200 floor
check("C1", "verdict agrees with the recycle break-even and the $200 floor (PURSUE: break-even >= $200 and band OFFERABLE; PASS below floor: break-even < $200; Dec 18 two-lines bands)", decided.flatMap((b) => {
  const v = /^- (PURSUE|IN-SCREEN|OVER-SCREEN|PASS|UNVERIFIABLE):([^\n]*)/m.exec(sec(b.md, 10)), rbe = b.row.recycle_breakeven_psf === "" ? null : num(b.row.recycle_breakeven_psf);
  if (v[1] === "PURSUE" && (rbe == null || rbe < 200 || !/Screens OFFERABLE/.test(v[2]))) return [`${b.key} PURSUE at ${rbe}`];
  if (/below the \$200 floor/.test(v[2]) && (rbe == null ? false : rbe >= 200)) return [`${b.key} PASS-below-floor at ${rbe}`];
  const said = /recycles up to \$([\d,.]+)\/SF/.exec(v[2]) || /break-even \$([\d,.]+)\/SF/.exec(v[2]);
  if (said && rbe != null && Math.abs(num(said[1]) - rbe) > 0.01) return [`${b.key} says ${said[1]} vs row ${rbe}`];
  return []; }));

// C2 ladder ordering: open <= settle <= walk <= the $120/BSF top of the offer range (offer ladder, Jan 2, 2027; no ceiling)
check("C2", "offer ladder ordered open <= settle <= walk <= the $120/BSF top of the offer range (lower governs)", decided.flatMap((b) => {
  const l = /Offer ladder \(never above the \$120\/BSF top of the offer range \$([\d,]+);[^:]*?: open \$([\d,]+) · settle \$([\d,]+)[^·]*· walk \$([\d,]+)/.exec(sec(b.md, 10));
  if (!l) return /Offer ladder: (no price recycles|MISSING)/.test(sec(b.md, 10)) ? [] : [`${b.key} no ladder line`];
  const [c, o, s, w] = [l[1], l[2], l[3], l[4]].map(num);
  return o <= s && s <= w && w <= c ? [] : [`${b.key} ${o}/${s}/${w}/${c}`]; }));

// C3 every count a subsidy line multiplies carries its unit basis
check("C3", "every subsidy-route line that prints the standard- or affordable-tier unit count carries its [unit basis] label", B.flatMap((b) => {
  const u = num(b.row.units_lawful), ua = b.row.bsf_aff ? Math.floor(num(b.row.bsf_aff) / 680) : null;
  return sec(b.md, 7).split("\n").filter((l) => [u, ua].filter(Boolean).some((n) => new RegExp(`(^|[^\\d,])${n} units`).test(l)) && !/\[unit basis:/.test(l) && !/(under|over|at|minimum|of|(?<!built )to|than|first) \d+ units/.test(l)).map((l) => `${b.key}: ${l.slice(4, 70)}`); }));

// C4 provenance: price basis and status provenance on every brief
check("C4", "every brief prints its price basis and its status provenance (a SOLD lot prints its deed evidence; a held lot its owner of record and class)", B.flatMap((b) => (/Basis used for the economics:/.test(b.md) || /Economics below are run at the \$120\/BSF top of the offer range/.test(b.md) || /KILLED \(status\.csv\)/.test(b.md)) && /Status provenance:|KILLED \(status\.csv\)/.test(b.md) ? [] : (/Dead lot: no recommendation\./.test(b.md) && /^- Evidence: /m.test(b.md)) || (/No recommendation and no price ladder for a held lot\./.test(b.md) && /^- Owner of record: /m.test(b.md)) ? [] : [b.key]));

// C5 qualifiers where they bind: a parking shortfall or an (E) designation must qualify the verdict
check("C5", "parking shortfall and (E)-designation qualifiers appear in the verdict wherever they bind", decided.flatMap((b) => {
  const v = sec(b.md, 10), out = [];
  if (/Parking binds: \d+ required, \d+ fit at grade, shortfall [1-9]/.test(b.md) && !/parking/.test(v)) out.push(`${b.key} parking`);
  if (/\(E\) designation E-\d+/.test(b.md) && !/\(E\) remediation/.test(v)) out.push(`${b.key} (E)`);
  return out; }));

// C6 no stale template language and no superseded figure outside its note
check("C6", "no stale template language ('not modeled yet', 'read not done' where a read exists, 'not pulled' for a pulled item); superseded figures only inside superseded notes", B.flatMap((b) => {
  const out = [];
  if (/not modeled yet/.test(b.md)) out.push(`${b.key} 'not modeled yet'`);
  if (/BCP awaiting|BCP site data is not in the snapshot|spill read not done/.test(b.md)) out.push(`${b.key} DEC read`);
  if (/rental targeting test and deadline not pulled/.test(b.md)) out.push(`${b.key} AHP 'not pulled'`);
  const sup = [...b.md.matchAll(/Superseded: ask (\$[\d,]+)/g)].map((m) => m[1]);
  for (const s of sup) if (b.md.split("\n").filter((l) => l.includes(s) && !/Superseded:|price_updates\.csv|CONFLICT/.test(l)).length) out.push(`${b.key} ${s} outside its note`);
  return out; }));

// C7 data-as-of on every brief
check("C7", "every brief prints a data-as-of line", B.flatMap((b) => (/\*\*Data as of:\*\* city snapshot \d{4}-\d{2}-\d{2}/.test(b.md) ? [] : [b.key])));

// C8 the DOF market-value proxy never prints as a price basis
check("C8", "the DOF market-value proxy never prints as a price basis (finder filter only)", B.flatMap((b) => (/Basis used for the economics:[^\n]*DOF/i.test(b.md) ? [b.key] : [])));

// C9 off-market briefs (Job 13 item 7): every indexed row carries a verdict, the full offer ladder ($80-$150/BSF), and an ordered open / settle / walk never
// above the $120/BSF top of the offer range; committed top briefs run their economics at $120/BSF as a max-payable test (no seller price), print data-as-of, and never use the DOF proxy as a basis
{ const idxF = new URL("../data/offmarket/index.csv", import.meta.url);
  if (fs.existsSync(idxF)) {
    const idx = csv(fs.readFileSync(idxF, "utf8"));
    check("C9", "off-market index: every row has a verdict and its offer ladder ($80-$150/BSF), and open <= settle <= walk <= the $120/BSF top of the offer range where a ladder exists", idx.flatMap((r) => {
      if (!r.verdict) return [`${r.key} no verdict`];
      if (![80, 90, 100, 110, 120, 130, 140, 150].every((k) => num(r[`at_${k}`]) > 0)) return [`${r.key} offer ladder incomplete`];
      if (r.walk === "") return [];
      const [o, s, w, c] = [r.open, r.settle, r.walk, r.at_120].map(num);
      return o <= s && s <= w && w <= c ? [] : [`${r.key} ${o}/${s}/${w}/${c}`]; }));
    const topDir = new URL("../data/offmarket/top/", import.meta.url), T = fs.readdirSync(topDir).filter((f) => f.endsWith(".md")).map((f) => [f, fs.readFileSync(new URL(f, topDir), "utf8")]);
    check("C10", "committed off-market briefs run at the $120/BSF top of the offer range as a max-payable test (no seller price) or on an ask on record, print the offer range and data-as-of, never the DOF proxy", T.flatMap(([f, md]) => (/Economics below are run at the \$120\/BSF top of the offer range|Basis used for the economics: (ask |broker-confirmed)/.test(md)) && /Offer range: /.test(md) && /\*\*Data as of:\*\*/.test(md) && !/Basis used for the economics:[^\n]*DOF/i.test(md) ? [] : [f]));
  } }

console.log(`\nJOB 13: ${fail ? fail + " FAILED" : "ALL PASSED"} (${pass} passed, ${B.length} briefs)`);
process.exitCode = fail ? 1 : 0;
