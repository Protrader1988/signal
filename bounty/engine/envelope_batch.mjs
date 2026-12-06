// BOUNTY Envelope Engine — Level 1 write-back to bounty/inbox/zoning.csv (NYC rows).
// Adds / refreshes: fittable_sf, fit_ratio, fit_verdict (FITS / ENVELOPE-LIMITED / UPSIDE FOUND), plate_units (Level 2+, blank now),
// plus envelope_note (governing figure, upside tiers, data caveats). Every other cell is written back byte-for-byte.
// Run in GitHub Actions (needs network to NYC Open Data / DCP):  node bounty/engine/envelope_batch.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { analyze, csvFields } from "../../site/envelope/engine.js";
import * as D from "../../site/envelope/data_nyc.js";
import * as R from "../../site/envelope/rules_nyc.js";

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

let clipper = null;
try { clipper = (await import("polygon-clipping")).default; } catch { /* split lots fall back to the row's stated split */ }

async function lotRecord(bbl, row) {
  const lot = D.lotFromPluto(await D.plutoByBBL(bbl));
  try { const st = await D.streetWidths(lot); lot.wide = st.frontWidth != null && st.frontWidth >= R.WIDE_STREET_FT; lot.sideWide = st.crossWidth != null && st.crossWidth >= R.WIDE_STREET_FT; lot.streetNote = st.frontWidth != null ? `${st.street} ${st.frontWidth} ft` : "street width not found, narrow assumed"; }
  catch { lot.wide = false; lot.streetNote = "street width lookup failed, narrow assumed"; }
  if (lot.split) {
    try { lot.portions = (await D.splitPortions(bbl, clipper)).portions; lot.splitNote = "split from DCP GIS"; }
    catch (e) {
      // the reviewer often states the split in the district cell, e.g. "R7X 8,424 SF ... M1-2 8,322 SF"
      const m = [...String(row.district || "").matchAll(/\b([RMC]\d[\w\-\/]*)\s+([\d,]{3,})\s*SF/gi)].map((x) => ({ district: x[1].toUpperCase(), area: +x[2].replace(/,/g, "") }));
      if (m.length > 1) { lot.portions = m; lot.splitNote = "split from zoning.csv district cell"; }
      else { lot.splitNote = `SPLIT LOT, portions unknown (${e.message}); verdict uses first district only`; lot.portions = [{ district: lot.zonedist, area: lot.lotArea }]; }
    }
  }
  try { lot.mih = await D.inMIH(lot); } catch { lot.mih = undefined; }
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
  while (r.length < header.length) r.push({ v: "", raw: "" });
  const rec = Object.fromEntries(header.map((h, i) => [h, r[i].v]));
  if (!NYC.test((rec.town || "").trim()) || (only && !only.has(rec.id))) { skipped++; continue; }
  const bbls = bblsOf(rec);
  if (!bbls.length) { skipped++; continue; }
  try {
    const lots = [];
    for (const b of bbls) lots.push(await lotRecord(b, rec));
    const inMIH = lots.some((l) => l.mih?.inMIH) ? true : lots.every((l) => l.mih && l.mih.inMIH === false) ? false : undefined;
    const site = analyze(lots, { inMIH });
    const f = csvFields(site);
    const s = site.result.tiers.std;
    const note = [
      `governing ${s.governing} SF std (${s.governingUnitsPlanning} u @795 / ${s.governingUnitsDUF} @680)`,
      site.result.upside.length ? "upside: " + site.result.upside.map((u) => `${u.tier} +${u.delta}`).join("; ") : "",
      s.note || "", ...lots.map((l) => [l.splitNote, l.streetNote].filter(Boolean).join(", ")),
      `engine ${new Date().toISOString().slice(0, 10)}`,
    ].filter(Boolean).join(" | ");
    const vals = { ...f, envelope_note: note };
    for (const k of NEW) r[col[k]] = { v: vals[k], raw: enc(vals[k]) };
    done++;
    console.log(`✓ ${rec.id} ${bbls.join("+")} → ${f.fit_verdict} fittable ${f.fittable_sf} ratio ${f.fit_ratio}`);
  } catch (e) { failed++; console.log(`✗ ${rec.id} ${bbls.join("+")}: ${e.message}`); }
}
fs.writeFileSync(FILE, serialize(rows, eol));
console.log(`envelope: ${done} NYC rows written, ${failed} failed, ${skipped} skipped (non-NYC or no BBL)`);
if (done === 0 && failed > 0) process.exit(1);
