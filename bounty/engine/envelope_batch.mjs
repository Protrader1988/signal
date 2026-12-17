// BOUNTY Envelope Engine — Level 1 write-back to bounty/inbox/zoning.csv (NYC rows).
// Adds / refreshes: fittable_sf, fit_ratio, fit_verdict (FITS / ENVELOPE-LIMITED / UPSIDE FOUND), plate_units (Level 2+, blank now),
// plus envelope_note (governing figure, upside tiers, data caveats). Every other cell is written back byte-for-byte.
// Run in GitHub Actions (needs network to NYC Open Data / DCP):  node bounty/engine/envelope_batch.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { analyze, csvFields } from "../../site/envelope/engine.js";
import { loadSnapshotNode } from "../../site/envelope/snapshot_nyc.js";
import { testFit } from "../../site/envelope/testfit.js";
import { churchState } from "../../site/envelope/church.js";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
import { applyLotOverrides } from "./lot_overrides.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FILE = process.env.ZONING_CSV || path.join(HERE, "..", "inbox", "zoning.csv");
const NEW = ["fittable_sf", "fit_ratio", "fit_verdict", "plate_units", "envelope_note"];
const NYC = /^(bronx|brooklyn|queens|manhattan|new york|staten island|nyc|new york city)$/i;

// --- RFC 4180 CSV that keeps each untouched cell exactly as written ---
export function parseCSV(text) {
  const rows = []; let row = [], cell = "", raw = "", q = false, i = 0;
  const push = () => { row.push({ v: cell, raw }); cell = ""; raw = ""; };
  for (; i < text.length; i++) {
    const c = text[i];
    if (q) {
      raw += c;
      if (c === '"') { if (text[i + 1] === '"') { cell += '"'; raw += '"'; i++; } else q = false; }
      else cell += c;
    } else if (c === '"') { q = true; raw += c; }
    else if (c === ",") push();
    else if (c === "\n" || c === "\r") { if (c === "\r" && text[i + 1] === "\n") i++; push(); rows.push(row); row = []; }
    else { cell += c; raw += c; }
  }
  if (raw.length || row.length) { push(); rows.push(row); }
  return rows;
}
const enc = (v) => (/[",\r\n]/.test(v) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
export const serialize = (rows, eol) => rows.map((r) => r.map((c) => c.raw).join(",")).join(eol) + eol;

function bblsOf(row) {
  const s = `${row.parcel_id || ""}`;
  const all = (s.match(/\b[1-5]\d{9}\b/g) || []);
  const range = s.match(/\b([1-5]\d{5})(\d{4})-([1-5]\d{5})(\d{4})\b/);       // 2029650225-2029650231
  if (range && range[1] === range[3]) {
    const out = []; for (let n = +range[2]; n <= +range[4]; n++) out.push(range[1] + String(n).padStart(4, "0")); return out;
  }
  const idm = String(row.id || "").match(/^nyc-([1-5]\d{9})$/);
  if (!all.length && idm) all.push(idm[1]);
  return [...new Set(all)];
}

// Job 1: run against the Bronx snapshot, never live city calls. Non-Bronx NYC rows are reported as not covered.
const S = await loadSnapshotNode(path.join(HERE, "..", "snapshot"));
applyLotOverrides(S);   // verified lot areas from standing_corrections.json (Dec 17)
const snapDate = (S.manifest.datasets.pluto || {}).publisher_release + " / extracted " + String((S.manifest.datasets.context || {}).extracted_utc || "").slice(0, 10);

const CLEARED = new Map((() => { try { const t = fs.readFileSync(path.join(HERE, "..", "inbox", "church_cleared.csv"), "utf8").trim().split("\n"); const h = t.shift().split(","); return t.map((l) => { const v = l.split(","); return [v[0], Object.fromEntries(h.map((k, i) => [k, v[i] || ""]))]; }); } catch { return []; } })());

function lotRecord(bbl) {
  const lot = S.lot(bbl);
  if (!lot) throw new Error(`BBL ${bbl} not in the Bronx snapshot (MapPLUTO ${snapDate})`);
  // Dec 17 (Part B2): a split lot names its portions (district and area), not just the source of the split; a one-district lot prints no split note
  const ps = (lot.portions || []).filter((x) => x && x.district);
  lot.splitNote = ps.length > 1 ? `split lot: ${ps.map((x) => `${x.district} ${Math.round(+x.area).toLocaleString()} SF`).join(" + ")} (${lot.portionSource || "portion source not stated"})` : "";
  lot.streetNote = lot.wideSource;
  return lot;
}

const text = fs.readFileSync(FILE, "utf8");
const eol = text.includes("\r\n") ? "\r\n" : "\n";
const rows = parseCSV(text.endsWith(eol) ? text.slice(0, -eol.length) : text);
const header = rows[0].map((c) => c.v);
for (const k of NEW) if (!header.includes(k)) { header.push(k); rows[0].push({ v: k, raw: k }); }
const col = Object.fromEntries(header.map((h, i) => [h, i]));
const only = process.env.ENVELOPE_ONLY ? new Set(process.env.ENVELOPE_ONLY.split(",")) : null;

let done = 0, skipped = 0, failed = 0;
for (const r of rows.slice(1)) {
  if (r.every((c) => c.raw === "")) { skipped++; continue; }          // blank line: left exactly as written
  while (r.length < header.length) r.push({ v: "", raw: "" });
  const rec = Object.fromEntries(header.map((h, i) => [h, r[i].v]));
  if (!NYC.test((rec.town || "").trim()) || (only && !only.has(rec.id))) { skipped++; continue; }
  const bbls = bblsOf(rec);
  if (!bbls.length) { skipped++; continue; }
  try {
    const lots = [];
    if (bbls.some((b) => b[0] !== "2")) throw new Error(`not a Bronx BBL (${bbls.join("+")}): outside the Bronx-only scope`);
    for (const b of bbls) lots.push(lotRecord(b));
    const cs = lots.map((l) => churchState(l.bbl, l.church, CLEARED)).find((c) => c.state !== "none");
    const inMIH = lots.some((l) => l.mih?.inMIH);
    const site = analyze(lots, { inMIH });
    const f = csvFields(site);
    const fit2 = testFit(site);
    if (!fit2.error) f.plate_units = String(fit2.totalUnits);
    const s = site.result.tiers.std;
    const note = [
      `governing ${s.governing} SF std (${s.governingUnitsLawful} u lawful max, ZR §23-52 / ${s.governingUnitsDesign795} design @795)`,
      !fit2.error ? `Level 2 plate ${fit2.totalUnits} u (typical floor ${fit2.typical.units}, efficiency ${Math.round(fit2.efficiency * 100)}%${fit2.flags.length ? "; " + fit2.flags.map((x) => x.code).join(", ") : ""})` : "",
      site.result.upside.length ? "upside: " + site.result.upside.map((u) => `${u.tier} +${u.delta}`).join("; ") : "",
      (site.result.included || []).length ? "included: " + site.result.included.map((u) => `${u.tier} +${u.delta} (in governing)`).join("; ") : "",
      site.farRow,
      s.note || "", ...[...new Set(lots.map((l) => [l.splitNote, l.streetNote].filter(Boolean).join(", ")))],   // Dec 17 (Part B2): one line per distinct street / split note, not one per lot
      cs ? `${cs.state}: ${cs.note}` : "",
      `snapshot MapPLUTO ${snapDate}`,
    ].filter(Boolean).join(" | ");
    const vals = { ...f, envelope_note: note };
    for (const k of NEW) r[col[k]] = { v: vals[k], raw: enc(vals[k]) };
    done++;
    console.log(`✓ ${rec.id} ${bbls.join("+")} → ${f.fit_verdict} fittable ${f.fittable_sf} ratio ${f.fit_ratio}`);
  } catch (e) { failed++; console.log(`✗ ${rec.id} ${bbls.join("+")}: ${e.message}`); }
}
writeAtomic(FILE, serialize(rows, eol));
console.log(`envelope: ${done} NYC rows written, ${failed} failed, ${skipped} skipped (non-NYC or no BBL)`);
if (failed > 0) console.log("::warning::envelope write-back: " + failed + " NYC rows could not be computed (named above)");
if (done === 0 && failed > 0) process.exit(1);
