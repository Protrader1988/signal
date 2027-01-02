// BOUNTY listing intake (Job 6, on-market): every Bronx row in bounty/inbox/listings.csv is run through the Envelope
// Engine on the snapshot, so a listing's first appearance already carries what fits and what it is worth at the screen.
// Adds / refreshes columns: bbl_resolved, fittable_sf, bsf_governing, price_per_bsf, screen, fit_verdict, intake_note.
// Every other cell is written back exactly as it was (blank lines included). Non-Bronx rows are left untouched.
//   node bounty/engine/listing_intake.mjs
import { SNAP, ADDR_INDEX, TOWN_RE, ADDR_SUFFIX_RE, BBL_PREFIX, PACK } from "../rules/pack.mjs";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { analyze } from "../../site/envelope/engine.js";
import { loadSnapshotNode, parseCSV as parsePlain } from "../../site/envelope/snapshot_nyc.js";
import { churchState } from "../../site/envelope/church.js";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
import { applyLotOverrides } from "./lot_overrides.mjs";
// Jan 2, 2027 (Nikko, the offer ladder): no ceiling; offer range $80-$120/BSF; screen / track at $150/BSF. A listing's $/BSF at ask prints with
// its band: OFFERABLE (<= $120, inside the offer range), IN-SCREEN ($120-150), OVER-SCREEN (> $150); nothing is dropped on price. approvals_in_hand.csv sets no tier.
const APPROVED = (() => { const f = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "inbox", "approvals_in_hand.csv");
  try { return new Map(parsePlain(fs.readFileSync(f, "utf8")).filter((r) => /bronx/i.test(r.town || "") && (r.source || "").trim()).map((r) => [String(r.printkey).trim(), r])); } catch { return new Map(); } })();
const approvedFor = (bbls) => bbls.length > 0 && bbls.every((b) => APPROVED.has(String(b)));


const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(HERE, "..");
const FILE = process.env.LISTINGS_CSV || path.join(ROOT, "inbox", "listings.csv");
const NEW = ["bbl_resolved", "fittable_sf", "bsf_governing", "price_per_bsf", "screen", "fit_verdict", "intake_note"];
const OFFER_TOP = 120, SCREEN_TRACK = 150;   // the top of the offer range and the screen line (Nikko, Jan 2, 2027; no ceiling)
const S = await loadSnapshotNode(path.dirname(SNAP), path.basename(SNAP));
applyLotOverrides(S);   // verified lot areas from standing_corrections.json (Dec 17)
const ADDR = JSON.parse(fs.readFileSync(ADDR_INDEX, "utf8"));
const CLEARED = new Map((() => { try { return parsePlain(fs.readFileSync(path.join(ROOT, "inbox", "church_cleared.csv"), "utf8")).map((r) => [r.bbl, r]); } catch { return []; } })());
const CORR = JSON.parse(fs.readFileSync(path.join(ROOT, "rules", "standing_corrections.json"), "utf8")).corrections;
const corrFor = (rec) => CORR.find((c) => Object.entries(c.match).every(([k, v]) => String(rec[k] || "").trim().toUpperCase() === String(v).toUpperCase()));
const rel = `MapPLUTO ${S.manifest.datasets.pluto?.publisher_release} extracted ${String(S.manifest.datasets.pluto?.extracted_utc).slice(0, 10)}`;

function parseCSV(text) {
  const rows = []; let row = [], cell = "", raw = "", q = false;
  const push = () => { row.push({ v: cell, raw }); cell = ""; raw = ""; };
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) { raw += c; if (c === '"') { if (text[i + 1] === '"') { cell += '"'; raw += '"'; i++; } else q = false; } else cell += c; }
    else if (c === '"') { q = true; raw += c; }
    else if (c === ",") push();
    else if (c === "\n" || c === "\r") { if (c === "\r" && text[i + 1] === "\n") i++; push(); rows.push(row); row = []; }
    else { cell += c; raw += c; }
  }
  if (raw.length || row.length) { push(); rows.push(row); }
  return rows;
}
const enc = (v) => (/[",\r\n]/.test(v) ? `"${String(v).replace(/"/g, '""')}"` : String(v));

const zoningRows = (() => { const t = parseCSV(fs.readFileSync(path.join(ROOT, "inbox", "zoning.csv"), "utf8")); const h = t[0].map((c) => c.v); return t.slice(1).map((r) => Object.fromEntries(h.map((k, i) => [k, r[i]?.v ?? ""]))); })();
const AB = { AVENUE: "AVE", AV: "AVE", STREET: "ST", BOULEVARD: "BLVD", BLV: "BLVD", PLACE: "PL", ROAD: "RD", PARKWAY: "PKWY", PY: "PKWY", PKY: "PKWY", TERRACE: "TER", COURT: "CT", DRIVE: "DR",
  LANE: "LN", EXPRESSWAY: "EXPY", SQUARE: "SQ", EAST: "E", WEST: "W", NORTH: "N", SOUTH: "S", SAINT: "ST", CONCOURSE: "CONC", CONCOURS: "CONC", HIGHWAY: "HWY" };
function resolve(rec) {
  const m = `${rec.url} ${rec.notes}`.match(/(?<!\d)2\d{9}(?!\d)/g);
  if (m) { const ok = [...new Set(m)].filter((b) => S.pluto.has(b)); if (ok.length) return { bbls: ok.slice(0, 8), how: "BBL in row" }; }
  const key = (x) => String(x || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  for (const z of zoningRows) if (key(z.address) === key(rec.address)) {
    const r = String(z.parcel_id).match(/\b2(\d{5})(\d{4})-2\1(\d{4})\b/);
    if (r) { const out = []; for (let n = +r[2]; n <= +r[3]; n++) out.push(`2${r[1]}${String(n).padStart(4, "0")}`); return { bbls: out, how: "zoning.csv parcel range" }; }
    const z2 = String(z.parcel_id).match(/2\d{9}/g); if (z2) return { bbls: [...new Set(z2)], how: "zoning.csv parcel_id" };
  }
  const a = String(rec.address || "").replace(/\(.*?\)/g, " ").toUpperCase();
  const mm = a.match(/^\s*((?:\d+[A-Z]?\s*(?:-|–|&|,|AND)\s*)*\d+)[A-Z]?\s+([^,]*)/); if (!mm) return null;
  const street = mm[2].replace(ADDR_SUFFIX_RE, "").replace(/[^A-Z0-9 ]/g, " ").replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1").split(/\s+/).filter(Boolean).map((t) => AB[t] || t).join(" ")
    .replace(/\b([A-Z]{3,})S\b(?= (AVE|ST|PL|RD)$)/, "$1");
  const nums = (mm[1].match(/\d+/g) || []).map(Number);
  for (const n of nums) { const b = ADDR.exact[`${n}|${street}`]; if (b) return { bbls: [b], how: "exact address" }; }
  for (const n of nums) for (const [lo, hi, b] of ADDR.ranges[street] || []) if (lo <= n && n <= hi) return { bbls: [b], how: `DOF range ${lo}-${hi}` };
  return null;
}

const text = fs.readFileSync(FILE, "utf8");
const eol = text.includes("\r\n") ? "\r\n" : "\n";
const rows = parseCSV(text.endsWith(eol) ? text.slice(0, -eol.length) : text);
const header = rows[0].map((c) => c.v);
for (const k of NEW) if (!header.includes(k)) { header.push(k); rows[0].push({ v: k, raw: k }); }
const col = Object.fromEntries(header.map((h, i) => [h, i]));
let done = 0, failed = 0;
for (const r of rows.slice(1)) {
  if (r.every((c) => c.raw === "")) continue;
  while (r.length < header.length) r.push({ v: "", raw: "" });            // every row keeps the header's field count
  const corr0 = corrFor(Object.fromEntries(header.map((h, i) => [h, r[i]?.v ?? ""])));
  if (corr0) for (const [k, v] of Object.entries(corr0.set)) if (k in col) r[col[k]] = { v: String(v), raw: enc(String(v)) };   // standing correction wins over any regenerated value
  const rec = Object.fromEntries(header.map((h, i) => [h, r[i]?.v ?? ""]));
  if (!TOWN_RE.test((rec.town || "").trim())) continue;
  const set = (vals) => { for (const k of NEW) r[col[k]] = { v: String(vals[k] ?? ""), raw: enc(String(vals[k] ?? "")) }; };
  const res = resolve(rec);
  if (!res) { failed++; set({ screen: "UNRESOLVED", intake_note: "address does not resolve to a Bronx BBL in the snapshot: add the BBL to url or notes" }); console.log(`✗ ${rec.address}`); continue; }
  const lots = res.bbls.map((b) => S.lot(b));
  const site = analyze(lots, { inMIH: lots.some((l) => l.mih.inMIH) });
  const t = site.result.tiers.std, price = +String(rec.price).replace(/[^\d.]/g, "") || 0;
  const psf = price && t.governing ? price / t.governing : 0;
  const screen = !price ? "NO PRICE" : !t.governing ? "NO RESIDENTIAL" : psf <= OFFER_TOP ? "OFFERABLE" : psf <= SCREEN_TRACK ? "IN-SCREEN" : "OVER-SCREEN";   // Jan 2, 2027: offer-range bands; every band is tracked, never dropped
  const cs = lots.map((l) => churchState(l.bbl, l.church, CLEARED)).find((c) => c.state !== "none");
  set({ bbl_resolved: res.bbls.join("+"), fittable_sf: t.fittable ?? "", bsf_governing: t.governing, price_per_bsf: psf ? psf.toFixed(2) : "",
        screen: cs && !cs.target ? "CHURCH-HELD" : cs ? `${screen} (CHURCH-CLEARED)` : screen, fit_verdict: site.result.verdict,
        intake_note: `${corr0 ? `standing correction ${corr0.id} (${corr0.confirmed_by}): ${corr0.basis}; ` : ""}${res.how}; ${site.farRow}; standard tier ${t.governingUnitsLawful} u lawful max (ZR §23-52) / ${t.governingUnitsDesign795} design @795; affordable ${site.result.tiers.uap.governing} BSF; ${lots[0].wideSource}; ${rel}` });
  done++;
  console.log(`✓ ${rec.address} ${res.bbls.join("+")} ${screen} ${psf ? "$" + psf.toFixed(2) : ""}`);
}
writeAtomic(FILE, rows.map((r) => r.map((c) => c.raw).join(",")).join(eol) + eol);
console.log(`intake: ${done} Bronx listings evaluated, ${failed} unresolved (named above)`);
