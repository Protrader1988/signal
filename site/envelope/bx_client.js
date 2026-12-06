// BOUNTY Bronx client: snapshot tiles, address search and the pipeline layer, in the browser.
// Snapshot files: site/bx (built from bounty/snapshot by tiles.py). Pipeline states: read live from the CSVs in
// bounty/inbox, so the map is never a second source of truth.
import { lotFromSnapshot, parseCSV } from "./snapshot_nyc.js";

const BASE = new URL("../bx/", import.meta.url);
const INBOX = new URL("../../bounty/inbox/", import.meta.url);
const cache = { cells: new Map() };
const j = async (u) => { const r = await fetch(u); if (!r.ok) throw new Error(`${u} HTTP ${r.status}`); return r.json(); };

export async function index() { return cache.index ??= j(new URL("index.json", BASE)); }
export async function points() { return cache.pts ??= j(new URL("pts.json", BASE)); }
export async function addr() { return cache.addr ??= j(new URL("addr.json", BASE)); }

export async function cell(c) {
  if (!cache.cells.has(c)) cache.cells.set(c, j(new URL(`t/${c}.json`, BASE)).then((t) =>
    t.lots.map(([pv, cv, rings]) => ({ p: Object.fromEntries(t.pf.map((k, i) => [k, pv[i]])), c: Object.fromEntries(t.cf.map((k, i) => [k, cv[i]])), rings }))));
  return cache.cells.get(c);
}

export async function cellsInBounds(w, s, e, n) {
  const idx = await index();
  return Object.entries(idx.cells).filter(([, v]) => v.b[0] <= e && v.b[2] >= w && v.b[1] <= n && v.b[3] >= s).map(([k]) => k);
}

/** Raw snapshot record { p, c, rings } for a BBL (loads the cells its block sits in). */
export async function record(bbl) {
  bbl = String(bbl);
  const idx = await index();
  const cs = idx.blocks[String(+bbl.slice(1, 6))] || [];
  for (const c of cs) { const hit = (await cell(c)).find((x) => String(x.p.BBL) === bbl); if (hit) return hit; }
  return null;
}
export async function lot(bbl) { const r = await record(bbl); return r ? Object.assign(lotFromSnapshot(r.p, r.c), { rings: r.rings }) : null; }

// ---------------------------------------------------------------- address search
const ABBR = { AVENUE: "AVE", AV: "AVE", STREET: "ST", BOULEVARD: "BLVD", BLV: "BLVD", PLACE: "PL", ROAD: "RD", PARKWAY: "PKWY", PY: "PKWY", PKY: "PKWY", TERRACE: "TER", COURT: "CT",
  DRIVE: "DR", LANE: "LN", EXPRESSWAY: "EXPY", SQUARE: "SQ", EAST: "E", WEST: "W", NORTH: "N", SOUTH: "S", SAINT: "ST", CONCOURSE: "CONC", CONCOURS: "CONC", HIGHWAY: "HWY" };
export function normStreet(s) {
  // note: callers compare normalized names; "ST RAYMONDS AVE" and "SAINT RAYMOND AVENUE" both reduce to "ST RAYMOND AVE" via splitAddress
  return String(s || "").toUpperCase().replace(/[^A-Z0-9 ]/g, " ").replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1").split(/\s+/).filter(Boolean).map((t) => ABBR[t] || t).join(" ");
}
export function splitAddress(a) {
  a = String(a || "").replace(/\(.*?\)/g, " ").toUpperCase();
  const m = a.match(/^\s*((?:\d+[A-Z]?\s*(?:-|–|&|,|AND)\s*)*\d+)[A-Z]?\s+([^,]*)/);   // "860, 868 & 870 EAST 147 ST", "1347-1351 INTERVALE AVE"
  if (!m) return { nums: [], street: normStreet(a.split(",")[0]) };
  return { nums: (m[1].match(/\d+/g) || []).map(Number), street: normStreet(m[2].replace(/\b(BRONX|NY|NEW YORK)\b.*$/, "")).replace(/\b([A-Z]{3,})S\b(?= (AVE|ST|PL|RD)$)/, "$1") };
}

/** -> { bbl, method: exact|dof-range|fuzzy|bbl, matched, confirm? } or null. Fuzzy hits must be confirmed by the user. */
export async function resolve(q) {
  const b = String(q).match(/\b2\d{9}\b/); if (b) return { bbl: b[0], method: "bbl", matched: b[0] };
  const { nums, street } = splitAddress(q); if (!nums.length || !street) return null;
  const A = await addr();
  for (const n of nums) { const hit = A.exact[`${n}|${street}`]; if (hit) return { bbl: hit, method: "exact", matched: `${n} ${street}` }; }
  for (const n of nums) for (const [lo, hi, bb] of A.ranges[street] || []) if (lo <= n && n <= hi) return { bbl: bb, method: "dof-range", matched: `${lo}-${hi} ${street} (DOF range)` };
  let best = null;
  for (const [k, bb] of Object.entries(A.exact)) {
    const [h, st] = k.split("|"); if (st !== street) continue;
    const d = Math.abs(+h - nums[0]); if (+h % 2 === nums[0] % 2 && d <= 12 && (!best || d < best.d)) best = { d, bbl: bb, matched: `${h} ${st}` };
  }
  if (best) return { bbl: best.bbl, method: "fuzzy", matched: best.matched, confirm: true };
  // street spelled differently: try streets that contain every token of the query street
  const toks = street.split(" ");
  for (const [k, bb] of Object.entries(A.exact)) {
    const [h, st] = k.split("|");
    if (+h === nums[0] && toks.every((t) => st.split(" ").includes(t))) return { bbl: bb, method: "fuzzy", matched: `${h} ${st}`, confirm: true };
  }
  return null;
}

// ---------------------------------------------------------------- pipeline layer (CSV-driven)
const BX = /^(the )?bronx$/i;
async function csv(name) { try { const r = await fetch(new URL(name, INBOX), { cache: "no-cache" }); return r.ok ? parseCSV(await r.text()) : []; } catch { return []; } }
const firstBBL = (r) => { const m = Object.values(r).join(" ").match(/(?<!\d)(2\d{9})(?!\d)/g); return m ? [...new Set(m)] : []; };

/** Map of BBL -> { listing, offmarket, zoning, screen, status, letters[], sources[] } read straight from the CSVs. */
export async function churchCleared() { return new Map((await csv("church_cleared.csv")).map((r) => [r.bbl, r])); }

export async function pipeline() {
  const [listings, offmarket, zoning, screen, status, letters] = await Promise.all(
    ["listings.csv", "offmarket.csv", "zoning.csv", "screen.csv", "status.csv", "letters_log.csv"].map(csv));
  const P = new Map(); const unresolved = [];
  const put = async (r, key, file, i) => {
    let bbls = firstBBL(r);
    if (!bbls.length && r.address && (BX.test((r.town || "").trim()) || file === "status.csv" || file === "letters_log.csv")) {
      for (const a of String(r.address).split(";").map((x) => x.trim()).filter(Boolean)) {
        const hit = await resolve(a); if (hit && hit.method !== "fuzzy") bbls.push(hit.bbl); else if (file !== "letters_log.csv" || /^NY$/i.test(r.state || "")) unresolved.push(`${file}: ${a}`);
      }
      if (!bbls.length) return;
    }
    for (const b of bbls) {
      const e = P.get(b) || { letters: [], sources: [] };
      if (key === "letters") e.letters.push(r); else e[key] = r;
      e.sources.push(`${file} line ${i + 2}`); P.set(b, e);
    }
  };
  for (const [rows, key, file] of [[listings, "listing", "listings.csv"], [offmarket, "offmarket", "offmarket.csv"], [zoning, "zoning", "zoning.csv"],
                                   [screen, "screen", "screen.csv"], [status, "status", "status.csv"], [letters, "letters", "letters_log.csv"]]) {
    for (let i = 0; i < rows.length; i++) {
      const r = rows[i];
      if (file !== "status.csv" && file !== "letters_log.csv" && !BX.test((r.town || "").trim()) && !firstBBL(r).length) continue;
      await put(r, key, file, i);
    }
  }
  return { byBBL: P, unresolved, lettersLogPresent: letters.length > 0 };
}

/** Letter state: the state column when it holds BUILT / MAILED / REPLIED, else "STATUS xxx" in notes (Muse's log). */
export function letterState(l) {
  const st = String(l.state || "").trim().toUpperCase();
  if (["BUILT", "MAILED", "REPLIED"].includes(st)) return st;
  const m = String(l.notes || "").match(/STATUS\s+([A-Za-z_]+)/); if (!m) return "";
  const v = m[1].toLowerCase();
  return v.startsWith("mailed") ? "MAILED" : v.startsWith("repl") ? "REPLIED" : v.startsWith("built") ? "BUILT" : m[1].toUpperCase();
}

/** One state label for a lot, from its CSV rows. The ledger's class (e.g. CHURCH-HELD) is carried alongside the status. */
export function stateOf(e) {
  if (!e) return null;
  const r = stateCore(e);
  const cls = (e.status?.class || "").toUpperCase();
  return cls ? { ...r, key: /CHURCH/.test(cls) ? "church" : r.key, label: `${r.label} · ${cls}`, cls } : r;
}
function stateCore(e) {
  const st = (e.status?.status || e.offmarket?.status || "").toUpperCase();
  if (st === "HELD") return { key: "church", label: "HELD" };
  if (st === "CONFLICTED") return { key: "reviewed", label: "STATUS CONFLICTED" };
  if (/SOLD|KILLED|UNDER CONTRACT/.test(st) && st !== "NOT SOLD") return { key: "closed", label: st };
  const letter = e.letters.map((l) => letterState(l)).sort((a, b) => ["BUILT", "MAILED", "REPLIED"].indexOf(b) - ["BUILT", "MAILED", "REPLIED"].indexOf(a))[0];
  if (letter) return { key: "letter", label: `LETTER ${letter}` };
  if (e.listing) return { key: "listing", label: "ON MARKET" };
  if (e.offmarket) return { key: "target", label: /LETTER-READY/i.test(e.offmarket.notes || "") ? "LETTER-READY" : "OFF-MARKET TARGET" };
  if (e.zoning || e.screen) return { key: "reviewed", label: "REVIEWED" };
  return { key: "watched", label: "WATCHED" };
}
