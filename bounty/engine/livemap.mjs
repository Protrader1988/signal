// Live map read gate (Nikko, Dec 13): no NYC lot reaches a decision on data alone. Reads are logged in bounty/rules/live_map_reads.json.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const F = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "rules", "live_map_reads.json");
const norm = (s) => String(s || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
export function makeLiveMap(zolaListOf) {
  let R = {}; try { R = JSON.parse(fs.readFileSync(F, "utf8")).reads || {}; } catch {}
  // dataset: { zonedist: {bbl: "R7A"}, owner: {bbl: "..."} }
  function gate(bbls, dataset = {}) {
    const lines = [], missing = [], disagree = [];
    for (const b of bbls) {
      const r = R[String(b)];
      if (!r) { missing.push(b); lines.push(`BBL ${b}: NOT READ. Required before a decision: a worked ZoLa session (navigate by BBL, reconcile lot lines with the tax map, toggle each intersecting layer, read the context, Show Owner)`); continue; }
      lines.push(`BBL ${b}: read ${r.date} by ${r.reader}; ${r.method}`);
      lines.push(`  Zoning seen: ${r.zoning_seen}; lot lines: ${r.lot_lines}`);
      lines.push(`  Layers seen: ${(r.layers_seen || []).join(", ") || "none"}; owner as displayed: ${r.owner_as_displayed}`);
      if (r.context) lines.push(`  Context: ${r.context}`);
      const dz = dataset.zonedist?.[b], dl = zolaListOf ? zolaListOf(b) : null, dow = dataset.owner?.[b];
      if (dz && !norm(r.zoning_seen).includes(norm(dz))) disagree.push(`BBL ${b} zoning: map shows "${r.zoning_seen}", dataset (MapPLUTO) ${dz}`);
      if (dz && /\/|line crosses|cuts/i.test(r.zoning_seen + " " + r.lot_lines)) disagree.push(`BBL ${b} zoning: map shows a district line across the lot; dataset (MapPLUTO) carries one district, ${dz}`);
      if (dl) { const a = new Set(dl), m = new Set(r.layers_seen || []); const only = [...m].filter((x) => !a.has(x)), miss = [...a].filter((x) => !m.has(x));
        if (only.length || miss.length) disagree.push(`BBL ${b} layers: map only ${only.join(", ") || "none"}; dataset only ${miss.join(", ") || "none"}`); }
      if (dow && !String(dow).split(/;\s*/).some((o) => norm(o) === norm(r.owner_as_displayed))) disagree.push(`BBL ${b} owner: map shows "${r.owner_as_displayed}", dataset deed owner "${dow}"`);
      if (!/^MATCH/i.test(r.lot_lines || "") && /bleed|overlap|differ|mismatch/i.test(r.lot_lines || "") && !/no neighbor bleeds/i.test(r.lot_lines)) disagree.push(`BBL ${b} lot lines: ${r.lot_lines}`);
    }
    const passed = missing.length === 0;
    const head = passed ? `LIVE MAP READ GATE: PASSED for every lot (${bbls.length})${disagree.length ? `; ${disagree.length} disagreement(s) with the dataset printed below` : "; no disagreement with the dataset"}`
                        : `LIVE MAP READ GATE: NOT PASSED: ${missing.length} of ${bbls.length} lot(s) not read live (${missing.join(", ")}). Not decision-grade until each is read`;
    return { passed, missing, disagree, lines: [head, ...lines, ...disagree.map((d) => `DISAGREEMENT: ${d}`)] };
  }
  return { gate, reads: R };
}
