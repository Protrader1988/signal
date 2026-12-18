import { fileURLToPath } from "node:url";
// Job 16: input provenance register. Walks every numeric leaf of the param files, classes it from input_classes.json (overrides)
// or from the nearest source / date on its own record, adds the code literals and the input tables, writes
// bounty/data/input_register.md + input_register.json, and prints PASS / FAIL lines for the acceptance run.
// FAIL = a numeric input with no class, no source or no date; a MISSING row that still carries a number; a NATIONAL VERIFIED row
// older than national_max_age_days; an input-table row with an empty source or date; a lihtc_equity price not equal to the low
// end of its NYC observations.
import fs from "node:fs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
const R = (p) => JSON.parse(fs.readFileSync(new URL(p, import.meta.url), "utf8"));
const C = R("./input_classes.json"), FILES = { subsidy_params: R("./subsidy_params.json"), cost_params: R("./cost_params.json"), brief_config: R("./brief_config.json") };
const TODAY = new Date().toISOString().slice(0, 10);
const SRC_K = /^(source|sources|src)$/i, DATE_K = /^(read|vintage|verified|pulled|as_of|effective|effective_date|date|confirmed)$/i;
const DATE_RE = /(20\d\d-\d\d-\d\d)|((Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}, 20\d\d)|(\d{1,2}\/\d{1,2}\/20\d\d)/;
const toIso = (s) => { if (!s) return null; const m = String(s).match(DATE_RE); if (!m) return null; if (m[1]) return m[1]; const d = new Date(m[0]); return isNaN(d) ? null : d.toISOString().slice(0, 10); };
const rows = [], fails = [];
function walk(o, path, anc) {
  if (o && typeof o === "object" && !Array.isArray(o)) {
    let src = null, date = null;
    for (const [k, v] of Object.entries(o)) { if (SRC_K.test(k) && typeof v === "string" && v) src = v; if (DATE_K.test(k) && v && typeof v === "string") date = toIso(v) || date; }
    if (src && !date) date = toIso(src);
    const a = src ? [...anc, { src, date }] : anc;
    for (const [k, v] of Object.entries(o)) walk(v, `${path}.${k}`, a);
  } else if (Array.isArray(o)) o.forEach((v, i) => walk(v, `${path}[${i}]`, anc));
  else if (typeof o === "number") {
    const ov = C.overrides.filter((x) => path.startsWith(x.path)).sort((a, b) => b.path.length - a.path.length)[0];
    const near = anc[anc.length - 1];
    const dateAnc = [...anc].reverse().find((x) => x.date)?.date || null;
    rows.push(ov ? { path, value: o, class: ov.class, source: ov.source, date: ov.date, confirm: "" }
      : near ? { path, value: o, class: "PUBLISHED TERMS", source: near.src, date: near.date || dateAnc, confirm: "" }
      : { path, value: o, class: null, source: null, date: null, confirm: "" });
  }
}
for (const [f, d] of Object.entries(FILES)) walk(d, f, []);
for (const r of rows) {
  if (!r.class || !C.classes.includes(r.class)) fails.push(`${r.path} = ${r.value}: no register class / source (unsourced inputs do not stay in the engine)`);
  else if (!r.source) fails.push(`${r.path}: class ${r.class} without a source`);
  else if (!r.date) fails.push(`${r.path}: source without a date (${r.source.slice(0, 60)})`);
  if (r.class === "MISSING" && r.value != null) fails.push(`${r.path}: MISSING but carries ${r.value}`);
  if (r.class === "NATIONAL VERIFIED" && r.date && (Date.parse(TODAY) - Date.parse(r.date)) / 864e5 > C.national_max_age_days) fails.push(`${r.path}: NATIONAL VERIFIED is stale (${r.date})`);
}
for (const l of C.literals) if (!C.classes.includes(l.class) || !l.source || !l.date) fails.push(`literal ${l.id}: incomplete register entry`);
const tables = C.tables.map((t) => {
  const txt = fs.readFileSync(new URL("../../" + t.file, import.meta.url), "utf8").trim().split("\n"), hdr = txt[0].split(","), idx = t.needs.map((n) => hdr.indexOf(n));
  if (idx.some((i) => i < 0)) { fails.push(`${t.file}: missing column ${t.needs.filter((n, j) => idx[j] < 0).join(", ")}`); return { ...t, rows: txt.length - 1, bad: "column missing" }; }
  const parse = (line) => { const out = []; let f = "", q = false; for (let i = 0; i < line.length; i++) { const c = line[i]; if (q) { if (c === '"' && line[i + 1] === '"') { f += '"'; i++; } else if (c === '"') q = false; else f += c; } else if (c === '"') q = true; else if (c === ",") { out.push(f); f = ""; } else f += c; } out.push(f); return out; };
  const bad = txt.slice(1).filter((l) => l.trim()).filter((l) => { const v = parse(l); return idx.some((i) => !(v[i] || "").trim()); });
  if (bad.length) fails.push(`${t.file}: ${bad.length} row(s) with an empty ${t.needs.join(" / ")}`);
  return { ...t, rows: txt.length - 1, bad: bad.length };
});
{ const E = FILES.subsidy_params.lihtc_equity, o = E.observations_9pct || [];
  if (E.price_9pct != null && (!o.length || E.price_9pct !== Math.min(...o.map((d) => d.price_per_credit_dollar)))) fails.push("lihtc_equity.price_9pct is not the low end of its NYC observations");
  if (E.price_4pct != null && !(E.observations_4pct || []).some((o) => o.price_per_credit_dollar === E.price_4pct)) fails.push("lihtc_equity.price_4pct is not one of its documented NYC 4% observations"); }
// outputs
const by = (c) => rows.filter((r) => r.class === c).length + C.literals.filter((l) => l.class === c).length;
const esc = (s) => String(s ?? "").replace(/\|/g, "/").replace(/\n/g, " ");
const md = [`# BOUNTY input register (Job 16)`, ``,
  `Generated ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC by bounty/engine/input_register.mjs from subsidy_params.json, cost_params.json, brief_config.json, the code literals and the input tables listed in input_classes.json.`, ``,
  `Standing rule (Nikko, 2026-12-08): every numeric input is local to what is actually priced, a published term, Nikko's own convention, or a genuinely national figure verified current. Anything unsourced, stale or survey-blended where a local actual exists is MISSING, never estimated. A number that cannot be entered here with a source does not stay in the engine; the acceptance run fails on one.`, ``,
  `**${rows.length + C.literals.length} numeric inputs** (${rows.length} param values + ${C.literals.length} code literals) and ${tables.length} input tables: ${C.classes.map((c) => `${by(c)} ${c}`).join(" · ")}. Register violations: ${fails.length}.`, ``,
  `Null params (MISSING, they do not price) are listed in each program's own record and in program_coverage.md; they carry no number, so they have no row here.`, ``,
  `## Pulled or replaced in Job 16 (before / after)`, ``, `| Input | Before | After | Effect |`, `|---|---|---|---|`, ...(C.pulled || []).map((p) => `| ${esc(p.input)} | ${esc(p.before)} | ${esc(p.after)} | ${esc(p.effect)} |`), ``,
  `## Rulings (2026-12-08)`, ``, `- Conventions confirmed as Nikko's: construction loan (8.75% + 1.25% origination, 70% LTV / 85% LTC, 14 months, 55% average draw); RUBS $600; CityFHEPS +$300 on 20% (off in briefs); 300 SF per parking space; the 20% at 50% / 80% at 60% tax-credit mix.`, `- NCP (2016) and ELLA / Mix & Match (2020) stay under the latest-published-sheet rule: dated, reference only, confirm availability before relying.`, `- ${C.equity_rule}`, ``,
  `## Input tables`, ``, `| File | Class | Rows | Required per row | Rows missing a required field | Note |`, `|---|---|---|---|---|---|`,
  ...tables.map((t) => `| ${t.file} | ${t.class} | ${t.rows} | ${t.needs.join(", ")} | ${t.bad} | ${esc(t.note)} |`), ``,
  `## Code literals`, ``, `| Literal | File | Value | Class | Source | Date |`, `|---|---|---|---|---|---|`,
  ...C.literals.map((l) => `| ${l.id} | ${esc(l.file)} | ${esc(l.value)} | ${l.class} | ${esc(l.source)} | ${l.date} |`), ``,
  `## Legacy screens (not briefs)`, ``, ...C.legacy_screens.files.map((f) => `- ${f}`), ``, C.legacy_screens.status, ``,
  `## Param values`, ``, `| Input | Value | Class | Source | Source date |`, `|---|---|---|---|---|`,
  ...rows.map((r) => `| ${r.path} | ${r.value} | ${r.class ?? "**NONE**"} | ${esc((r.source || "").slice(0, 220))} | ${r.date ?? "**NONE**"} |`), ``];
writeAtomic(fileURLToPath(new URL("../data/input_register.md", import.meta.url)), md.join("\n"));   // Dec 18: writeAtomic takes a path, not a URL
writeAtomic(fileURLToPath(new URL("../data/input_register.json", import.meta.url)), JSON.stringify({ generated_utc: new Date().toISOString(), rows, literals: C.literals, tables, fails }, null, 1));
console.log(`${fails.length ? "FAIL" : "PASS"}  R16. input register: every numeric input carries a class, a source and a date; MISSING carries no number; national figures current; LIHTC equity is NYC observed or MISSING — ${rows.length + C.literals.length} inputs, ${fails.length} violations`);
for (const f of fails.slice(0, 25)) console.log(`FAIL  R16. ${f}`);
console.log(`REGISTER: ${C.classes.map((c) => `${by(c)} ${c}`).join(" · ")}`);
process.exitCode = fails.length ? 1 : 0;
