// BOUNTY Bronx-wide opportunity finder (Job 6). One pass over every Bronx tax lot in the snapshot.
const vsAsk = (ask, v) => !ask ? "no ask, no discount figure (off-market)" : v < ask ? `${((ask - v) / ask * 100).toFixed(1)}% below ask` : `$${Math.round(v - ask).toLocaleString("en-US")} headroom above ask`;   // the ladder against the ask (Dec 22): a rung under the ask is a discount, at or above it is headroom

//
// Off-market: underbuilt lots in as-of-right multifamily districts (R6 and up, commercial districts with an R6+
// equivalent, MX), i.e. vacant, or building coverage <= 30%, or pre-1970 low-rise (<= 3 floors), or one-story,
// with built FAR at most half the standard FAR; plus assemblage shapes (adjacent lots in tax-lot sequence on one
// block, combined >= 7,500 SF) and single-family clusters (3+ adjacent one-family lots). Church-owned lots, city /
// public lots, parks and transportation lots are excluded. On-market: every Bronx listing in listings.csv.
//
// Output (for Muse's review; the existing gate disposes, nothing reaches Nikko unreviewed):
//   bounty/data/finder_candidates.csv  ranked by units and by distance under the $125 ceiling (max) (two lines, Dec 18)
//   bounty/data/finder.md              top 50 + coverage stats + snapshot dates
// Run: node bounty/engine/finder.mjs        (snapshot only; no network)
import { SNAP, ADDR_INDEX, TOWN_RE, ADDR_SUFFIX_RE, BBL_PREFIX, PACK } from "../rules/pack.mjs";
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { fileURLToPath } from "node:url";
import { analyze } from "../../site/envelope/engine.js";
import { loadSnapshotNode, parseCSV } from "../../site/envelope/snapshot_nyc.js";
import { residentialDistrict } from "../../site/envelope/engine.js";
import * as R from "../../site/envelope/rules_nyc.js";
import { churchState } from "../../site/envelope/church.js";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
import { applyLotOverrides } from "./lot_overrides.mjs";
import { lawfulUnits, designUnits } from "../../site/envelope/units.js";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(HERE, "..");
const CEIL_MAX = 125, CEIL_STD = 120, OPEN_LO = 80, OPEN_HI = 100;   // two lines (Dec 18, as clarified): ceilings $120 standard, never above $125 (most payable); opening offers $80-$100; screen / track at $150
const S = await loadSnapshotNode(path.dirname(SNAP), path.basename(SNAP));
applyLotOverrides(S);   // verified lot areas from standing_corrections.json (Dec 17)
const gz = (f) => zlib.gunzipSync(fs.readFileSync(path.join(SNAP, f))).toString("utf8");
const csvIn0 = (f) => { try { return parseCSV(fs.readFileSync(path.join(ROOT, "inbox", f), "utf8")); } catch { return []; } };
const CLEARED = new Map(csvIn0("church_cleared.csv").map((r) => [r.bbl, r]));
const csvIn = (f) => { try { return parseCSV(fs.readFileSync(path.join(ROOT, "inbox", f), "utf8")); } catch { return []; } };
const num = (x) => (x == null || x === "" ? 0 : +x);

// ---------- reference data
const geom = JSON.parse(gz("lot_geom.json.gz"));
const dof = new Map();
for (const r of parseCSV(gz("dof_valuation.csv.gz"))) if (r.bbl && num(r.curmkttot) > 0 && !dof.has(r.bbl)) dof.set(r.bbl, num(r.curmkttot));
const legals = parseCSV(gz("acris_legals.csv.gz")), master = new Map(parseCSV(gz("acris_master.csv.gz")).map((m) => [m.document_id, m]));
const parties = new Map(); for (const p of parseCSV(gz("acris_parties.csv.gz"))) { if (!parties.has(p.document_id)) parties.set(p.document_id, []); parties.get(p.document_id).push(p); }
const acrisBBL = new Set(legals.map((l) => l.bbl));
const lastDeed = new Map();
for (const l of legals) {
  const m = master.get(l.document_id); if (!m || !String(m.doc_type).startsWith("DEED")) continue;
  const d = (m.recorded_datetime || m.document_date || "").slice(0, 10);
  if (!lastDeed.has(l.bbl) || d > lastDeed.get(l.bbl).date) {
    const g = (parties.get(l.document_id) || []).filter((p) => p.party_type === "2");
    lastDeed.set(l.bbl, { date: d, amount: num(m.document_amt), grantee: g.map((p) => p.name).join("; "),
      mailing: g[0] ? [g[0].address_1, g[0].address_2, g[0].city, g[0].state, g[0].zip].filter(Boolean).join(", ") : "", doc: l.document_id });
  }
}
const acrisGood = (S.manifest.datasets.acris_master || {}).publisher_release || "";
const acrisThru = (acrisGood.match(/\d{4}-\d{2}-\d{2}/) || [""])[0];
const closed = new Map(csvIn("status.csv").filter((r) => /SOLD|KILLED|UNDER CONTRACT/i.test(r.status) && !/NOT SOLD/i.test(r.status)).map((r) => [r.bbl, r.status]));
for (const r of csvIn("offmarket.csv")) if (/SOLD|KILLED/i.test(r.status || "")) { const m = (r.url || "").match(/2\d{9}/); if (m) closed.set(m[0], r.status); }
// Dec 17 (Nikko A3): a lot the platform has filed as a full-lot teardown target (an open offmarket.csv row) is not excluded for its
// built ratio; the candidate prints the ratio so nothing is hidden
const TEARDOWN = new Map();
for (const r of csvIn("offmarket.csv")) { if (/SOLD|KILLED|UNDER CONTRACT/i.test(r.status || "")) continue; const m = (r.url || "").match(/(?<!\d)2\d{9}(?!\d)/) || (r.notes || "").match(/BBL (2\d{9})\b/); const b = m ? (m[1] || m[0]) : null; if (b) TEARDOWN.set(b, r.date || ""); }

const STOP = new Set(["LLC", "INC", "CORP", "CO", "THE", "OF", "AND", "LP", "LTD"]);
const toks = (s) => new Set(String(s || "").toUpperCase().replace(/[^A-Z0-9 ]/g, " ").split(/\s+/).filter((t) => t.length > 1 && !STOP.has(t)));
const sameOwner = (a, b) => { const A = toks(a), B = toks(b); if (!A.size || !B.size) return false; let n = 0; for (const t of A) if (B.has(t)) n++; return n / Math.min(A.size, B.size) >= 0.6; };

// ---------- qualification
function stdFAR(d) { const f = R.FAR[d]; return Array.isArray(f) ? f[0] : f?.narrow?.[0] || 0; }
function qualifies(p) {
  const ds = [p.ZoneDist1, p.ZoneDist2, p.ZoneDist3, p.ZoneDist4].filter(Boolean);
  const res = ds.map((d) => residentialDistrict(d).district).filter((d) => d && /^R(6|7|8|9|10|11|12)/.test(d));
  return res.length ? res : null;
}
const EXCL_OWNER = new Set(["C", "M", "O"]);                // MapPLUTO OwnerType: C city, M mixed city & private, O public authority / state / federal. P is PRIVATE (DCP data dictionary): until Dec 17 it was excluded here as "public", dropping 66 private Bronx lots (D-6)
function exclusion(p, c) {
  if (c.church === "Y" && !churchState(p.BBL, true, CLEARED).target) return "church-held";
  if (EXCL_OWNER.has(String(p.OwnerType || "").trim())) return `public owner (type ${p.OwnerType})`;
  if (/CITY OF NEW YORK|NYC HOUSING|HOUSING AUTHORITY|METROPOLITAN TRANSPORTATION|TRANSIT AUTH|STATE OF NEW YORK|PEOPLE OF THE STATE|DEPT OF|DEPARTMENT OF|UNITED STATES|PORT AUTHORITY|BOARD OF EDUCATION|SCHOOL CONSTRUCTION|NYC DCAS|PARKS/.test(String(p.OwnerName || "").toUpperCase())) return "public owner (by name)";
  if (/HOUSING DEV|\bH\.?D\.?F\.?C\b|HOUSING COMP|HOUSING CO\b|MITCHELL[- ]LAMA|\bCO-?OP\b|COOPERATIVE/.test(String(p.OwnerName || "").toUpperCase())) return "regulated housing company / co-op";
  if (["08", "09", "8", "9"].includes(String(p.LandUse || "").replace(/\.0$/, ""))) return `land use ${p.LandUse}`;   // public facilities, open space
  if (/^[TU]/.test(p.BldgClass || "")) return `transport / utility (${p.BldgClass})`;          // garages and gas stations (G) stay in
  if (num(p.CondoNo) > 0 || /^R/.test(p.BldgClass || "")) return "condominium";
  if (num(p.UnitsRes) > 4) return "occupied multifamily (5+ units)";
  return null;
}
function underbuilt(p, res) {
  const la = num(p.LotArea); if (!la) return null;
  const ba = num(p.BldgArea), yb = num(p.YearBuilt), nf = num(p.NumFloors);
  const cov = la ? (num(p.BldgFront) * num(p.BldgDepth)) / la : 0;
  const far = Math.max(...res.map(stdFAR));
  if (num(p.BuiltFAR) > 0.5 * far) return null;
  if (String(p.BldgClass).startsWith("V") || ba === 0) return "vacant";
  if (cov > 0 && cov <= 0.30) return `coverage ${Math.round(cov * 100)}%`;
  if (yb > 0 && yb < 1970 && nf > 0 && nf <= 3) return `pre-1970 low-rise (${yb}, ${nf} fl)`;
  if (nf > 0 && nf <= 1) return "one-story";
  return null;
}

function evaluate(bbls, kind, shape, extra = {}) {
  const lots = bbls.map((b) => S.lot(b));
  const site = analyze(lots, { inMIH: lots.some((l) => l.mih.inMIH) });
  const t = site.result.tiers.std, u = site.result.tiers.uap;
  const owners = [...new Set(lots.map((l) => l.owner))];
  const dofTot = bbls.reduce((s, b) => s + (dof.get(b) || 0), 0);
  const ceil125 = t.governing * CEIL_MAX, ceil120 = t.governing * CEIL_STD;
  const price = extra.price || 0;
  const priceBasis = price ? "ask" : "";   // Dec 17 (Nikko A2): DOF assessed value is never a price input, so off-market rows carry no price
  const ref = price;
  const deedInfo = bbls.map((b) => lastDeed.get(b));
  const acrisChecked = bbls.every((b) => acrisBBL.has(b));
  const ownerOK = acrisChecked && bbls.every((b, i) => deedInfo[i] && sameOwner(deedInfo[i].grantee, lots[i].owner));
  const recentSale = deedInfo.filter(Boolean).find((d) => d.date >= "2025-12-01");
  return {
    kind, shape, bbls: bbls.join("+"), address: lots.map((l) => l.address).join(" + "), district: [...new Set(lots.flatMap((l) => l.districts))].join("/"),
    lot_sf: site.summary.lotArea, bsf_std: t.governing, bsf_aff: u.governing, units_design_795: t.governingUnitsDesign795, units_lawful: t.governingUnitsLawful,
    fittable_sf: t.fittable ?? "", fit_verdict: site.result.verdict, ceiling_125: Math.round(ceil125), ceiling_120: Math.round(ceil120), opening_low: Math.round(t.governing * OPEN_LO), opening_high: Math.round(t.governing * OPEN_HI),
    rung_110: Math.round(t.governing * 110), rung_100: Math.round(t.governing * 100), rung_90: Math.round(t.governing * 90), rung_80: Math.round(t.governing * 80),   // THE LADDER (Nikko, Dec 22): $10 steps below the $120 ceiling, each with the % below the ask (headroom where the ask is under it)
    ceiling_125_vs_ask: vsAsk(price, Math.round(ceil125)), ceiling_120_vs_ask: vsAsk(price, Math.round(ceil120)),
    rung_110_vs_ask: vsAsk(price, Math.round(t.governing * 110)), rung_100_vs_ask: vsAsk(price, Math.round(t.governing * 100)), rung_90_vs_ask: vsAsk(price, Math.round(t.governing * 90)), rung_80_vs_ask: vsAsk(price, Math.round(t.governing * 80)),
    price: price || "", price_basis: priceBasis, price_per_bsf: ref && t.governing ? +(ref / t.governing).toFixed(2) : "",
    under_line_pct: ref && ceil125 ? +((1 - ref / ceil125) * 100).toFixed(1) : "",
    owner: owners.join("; "), owner_check: acrisChecked ? (ownerOK ? "ACRIS-confirmed" : `ACRIS mismatch: last deed to ${deedInfo.map((d) => d?.grantee || "none").join(" / ")}`) : `pending: not in the ACRIS watch yet (added on the next weekly pull)`,
    mailing_address: ownerOK ? deedInfo.map((d) => d.mailing).filter(Boolean).join(" | ") : "",
    letter_ready: kind === "off-market" && ownerOK && !recentSale ? "Y" : "N",
    recent_sale: recentSale ? `deed ${recentSale.date}` : acrisChecked ? "" : "unchecked",
    flags: [lots.some((l) => l.special.length) ? `special district ${[...new Set(lots.flatMap((l) => l.special))].join(",")}` : "",
            lots.some((l) => l.edesig) ? `(E) ${[...new Set(lots.map((l) => l.edesig).filter(Boolean))].join(",")}` : "",
            lots.some((l) => l.landmark || l.histdist) ? "landmark/historic" : "", lots.some((l) => l.flood.sfhaOnLot) ? `flood ${lots.map((l) => l.flood.zone).filter(Boolean)[0] || "SFHA"}` : "",
            lots.some((l) => l.portionSource && /VERIFY/.test(l.portionSource)) ? "split lot unverified" : "",
            lots.some((l) => l.church) ? "CHURCH-CLEARED (both limbs verified in church_cleared.csv)" : "", extra.note || ""].filter(Boolean).join("; "),
    source: extra.source || "",
  };
}

// ---------- single lots
const cand = [], seen = new Set(), stats = { lots: 0, qualifying: 0, excluded: {}, underbuilt: 0 };
const byBlock = new Map();
// E3 universe exception report: every lot in an R6+ district that does not become a single-lot candidate gets the named filter that stopped it.
const EXC = [];
const exc = (b, p, filter, detail) => EXC.push({ bbl: b, address: p.Address || "", district: [p.ZoneDist1, p.ZoneDist2].filter(Boolean).join("/"), bldgclass: p.BldgClass || "", lot_sf: p.LotArea || "", built_far: p.BuiltFAR || "", filter, detail });
for (const [b, p] of S.pluto) {
  stats.lots++;
  const c = S.context.get(b) || {};
  const res = qualifies(p); if (!res) continue;
  stats.qualifying++;
  const ex = exclusion(p, c);
  if (ex) { stats.excluded[ex.split(" (")[0]] = (stats.excluded[ex.split(" (")[0]] || 0) + 1; exc(b, p, "F2 exclusion", ex); continue; }
  let why = underbuilt(p, res);
  const blk = b.slice(1, 6);
  if (!byBlock.has(blk)) byBlock.set(blk, []);
  byBlock.get(blk).push({ b, p, why, oneFamily: /^A/.test(p.BldgClass || "") });
  if (!why && TEARDOWN.has(b)) { const far = Math.max(...res.map(stdFAR)); why = `teardown target (offmarket.csv ${TEARDOWN.get(b)}): built FAR ${p.BuiltFAR} of standard ${far} = ${Math.round(num(p.BuiltFAR) / far * 100)}% built; counted full-lot`; byBlock.get(blk).at(-1).why = why; }
  if (!why) { const far = Math.max(...res.map(stdFAR)); exc(b, p, "F3 not underbuilt", num(p.BuiltFAR) > 0.5 * far ? `built FAR ${p.BuiltFAR} > half of standard ${far}` : `built FAR ${p.BuiltFAR} <= half of ${far} but no trigger: not vacant, coverage ${num(p.LotArea) ? Math.round(num(p.BldgFront) * num(p.BldgDepth) / num(p.LotArea) * 100) : "?"}% > 30%, built ${p.YearBuilt || "?"}, ${p.NumFloors || "?"} floors`); continue; }
  stats.underbuilt++;
  if (closed.has(b)) { exc(b, p, "F4 closed", closed.get(b)); continue; }
  const r = evaluate([b], "off-market", why);
  if (r.units_lawful < 5) { exc(b, p, "F5 under 5 units", `${r.units_lawful} lawful units (ZR §23-52) on ${r.lot_sf} SF (single lot; assemblage pass may still pick it up)`); continue; }
  cand.push(r); seen.add(b);
}
{
  const cols = ["bbl", "address", "district", "bldgclass", "lot_sf", "built_far", "filter", "detail"];
  const e = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
  writeAtomic(path.join(ROOT, "data", "universe_exceptions.csv"), [cols.join(","), ...EXC.map((r) => cols.map((k) => e(r[k])).join(","))].join("\n") + "\n");
}

// ---------- assemblages: consecutive tax lots on a block that touch, combined >= 7,500 SF
const bbox = (b) => { const pts = (geom[b] || []).flat(); if (!pts.length) return null; const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]); return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; };
const touch = (a, b) => { const A = bbox(a), B = bbox(b), t = 0.00002; return A && B && A[0] <= B[2] + t && B[0] <= A[2] + t && A[1] <= B[3] + t && B[1] <= A[3] + t; };
let asmCount = 0;
for (const [, lots] of byBlock) {
  lots.sort((x, y) => +x.b.slice(6) - +y.b.slice(6));
  for (const mode of ["underbuilt", "one-family"]) {
    let run = [];
    const flush = () => {
      const need = mode === "one-family" ? 3 : 2;
      if (run.length >= need) {
        const area = run.reduce((s, x) => s + num(x.p.LotArea), 0);
        if (area >= 7500 && !run.some((x) => closed.has(x.b))) {
          const r = evaluate(run.map((x) => x.b), "off-market", mode === "one-family" ? `single-family cluster (${run.length} lots)` : `assemblage (${run.length} lots)`);
          if (r.units_lawful >= 10) { cand.push(r); asmCount++; }
        }
      }
      run = [];
    };
    for (const x of lots) {
      const ok = mode === "one-family" ? x.oneFamily : !!x.why;
      if (ok && (!run.length || (touch(run[run.length - 1].b, x.b) && +x.b.slice(6) - +run[run.length - 1].b.slice(6) <= 3))) run.push(x);
      else { flush(); if (ok) run.push(x); }
      if (run.length >= 8) flush();
    }
    flush();
  }
}

// ---------- E2: same-owner zoning lots (owner-matched adjacent lots on a block, vacant and garage lots included), printed beside any wider cluster
let soCount = 0;
{
  const ownerLots = new Map();
  for (const [b, p] of S.pluto) {
    if (!qualifies(p)) continue;
    const c = S.context.get(b) || {};
    if (exclusion(p, c)) continue;
    const blk = b.slice(1, 6);
    if (!ownerLots.has(blk)) ownerLots.set(blk, []);
    ownerLots.get(blk).push({ b, p });
  }
  const done = new Set(cand.map((r) => r.bbls));
  for (const [, lots] of ownerLots) {
    lots.sort((x, y) => +x.b.slice(6) - +y.b.slice(6));
    const used = new Set();
    for (let i = 0; i < lots.length; i++) {
      if (used.has(i)) continue;
      const grp = [lots[i]];
      for (let j = i + 1; j < lots.length; j++) {
        const last = grp[grp.length - 1];
        if (sameOwner(lots[j].p.OwnerName, lots[i].p.OwnerName) && touch(last.b, lots[j].b)) { grp.push(lots[j]); used.add(j); }
      }
      if (grp.length < 2) continue;
      const key = grp.map((x) => x.b).join("+");
      if (done.has(key) || grp.some((x) => closed.has(x.b))) continue;
      if (!grp.some((x) => underbuilt(x.p, qualifies(x.p)) || /^[VG]/.test(x.p.BldgClass || ""))) continue;
      const r = evaluate(grp.map((x) => x.b), "off-market", `same-owner zoning lot (${grp.length} lots, owner-matched; vacant/garage lots included)`);
      if (r.units_lawful >= 5) { cand.push(r); done.add(key); soCount++; }
    }
  }
}
// ---------- E2: zoning lots as filed in DOB NOW (claimed, with review posture; never a verdict)
let claimedCount = 0;
try {
  const CZ = JSON.parse(fs.readFileSync(path.join(ROOT, "rules", "claimed_zoning_lots.json"), "utf8")).lots;
  for (const z of CZ) {
    const bbls = z.lots.map((l) => `2${z.block}${l}`).filter((b) => S.pluto.has(b));
    if (!bbls.length) continue;
    const r = evaluate(bbls, "filed", `filed zoning lot (DOB NOW ${z.job}): ${z.lots.length} tax lots, ${z.lot_area_sf} SF as filed, FAR ${z.filed_far} (${z.tier}), ${z.filed_units} units filed`,
      { note: `CLAIMED, not verified: ${z.posture}; certification ${z.certification}; engine prices the standard tier only on PLUTO areas` });
    cand.push(r); claimedCount++;
  }
} catch {}

// E2 (Muse amendment 2026-12-11): a cluster that spans owners is an assembly the market has not made; print it flagged, never as assembled.
for (const r of cand) if (r.kind === "off-market" && /assemblage|cluster/.test(r.shape) && r.owner.includes("; ")) r.flags = ["assembly-flagged: zoning lot not assembled (owners differ)", r.flags].filter(Boolean).join("; ");

// ---------- E1 lifted (Nikko, 2026-12-12): R4A / R5 / R5D house-lot screen, in the engine.
// Current-law tiers, ZR §§23-21/23-22 as amended 12-5-2024: R4A 1.00 standard / 1.50 QRS; R5 1.50 / 2.00; R5D 2.00 / 2.00 (no QRS uplift).
// Units: lawful max = lot area x FAR / 680 with the ZR §23-52 round-up (>=0.75); 795 = a design scenario only (Dec 17). QRS rows are conditional, never automatic.
const LD = { R4A: [1.0, 1.5], R5: [1.5, 2.0], R5D: [2.0, 2.0] };
const ldRows = [];
{
  const ldDist = (p) => [p.ZoneDist1, p.ZoneDist2].filter(Boolean).map((d) => residentialDistrict(d).district).find((d) => d in LD);
  // ZR §12-10 qualifying residential site (R1-R5): lot area >= 5,000 SF; within the Greater Transit Zone (DCP GTZ dataset, NOT the parking transit zone); frontage prong. Only the lot-area prong is machine-read here.
  const gtzOf = (lots) => { const v = lots.map((x) => (S.context.get(x.b) || {}).gtz || ""); return v.includes("Y") ? "Y" : v.every((x) => x === "N") ? "N" : ""; };   // DCP GTZ (vhqf-adkz) via lot_context; never the parking transit zone
  const qrsNote = (d, la, gz) => d === "R5D" ? "R5D: no QRS uplift" : la < 5000 ? `QRS tier unavailable: zoning lot ${Math.round(la)} SF is under the §12-10 5,000 SF minimum` : gz === "N" ? "QRS tier unavailable: outside the Greater Transit Zone (DCP layer)" : `QRS tier ${LD[d][1].toFixed(2)} CONDITIONAL (§12-10): lot area prong met; ${gz === "Y" ? "inside the Greater Transit Zone (DCP layer)" : "Greater Transit Zone membership unverified"}; frontage prong unverified; not automatic`;
  const row = (lots, shape, note) => {
    const d = ldDist(lots[0].p); if (!lots.every((x) => ldDist(x.p) === d)) return null;
    const la = lots.reduce((t, x) => t + num(x.p.LotArea), 0); if (!la) return null;
    const [fs, fq] = LD[d];
    const u = (far, div) => div === 680 ? lawfulUnits(la * far) : designUnits(la * far, div);   // Dec 17: ZR §23-52 rounding (>=0.75 up); 795 = design scenario
    const dofTot = lots.reduce((t, x) => t + (dof.get(x.b) || 0), 0);
    const owners = [...new Set(lots.map((x) => x.p.OwnerName))];
    const gz = gtzOf(lots), qOK = d !== "R5D" && la >= 5000 && gz !== "N";
    return { kind: "off-market (R4A/R5 screen)", shape, bbls: lots.map((x) => x.b).join("+"), address: lots.map((x) => x.p.Address).join(" + "), district: d, lot_sf: la,
      far_std: fs, far_qrs: d === "R5D" ? "" : fq, units_std_design_795: u(fs, 795), units_std_lawful: u(fs, 680), units_qrs_design_795: qOK ? u(fq, 795) : "", units_qrs_lawful: qOK ? u(fq, 680) : "",
      qrs_status: d === "R5D" ? "n/a (R5D)" : la < 5000 ? "unavailable (under 5,000 SF)" : gz === "N" ? "unavailable (outside GTZ)" : gz === "Y" ? "conditional (GTZ met; frontage unverified)" : "conditional (GTZ and frontage unverified)",
      dof_value: dofTot || "", owner: owners.join("; "),   // DOF assessed value: a tax anchor shown for reference, never a price, a rank or a filter (Dec 17)
      letter_ready: "N", flags: [note, qrsNote(d, la, gz), owners.length > 1 ? "assembly-flagged — zoning lot not assembled" : ""].filter(Boolean).join("; ") };
  };
  const byBlk = new Map();
  for (const [b, p] of S.pluto) {
    if (!ldDist(p)) continue;
    const c = S.context.get(b) || {};
    if (exclusion(p, c) || closed.has(b)) continue;
    const blk = b.slice(1, 6); if (!byBlk.has(blk)) byBlk.set(blk, []); byBlk.get(blk).push({ b, p });
  }
  const house = (p) => /^[ABV]|^C0|^G/.test(p.BldgClass || "");
  for (const [, lots] of byBlk) {
    lots.sort((x, y) => +x.b.slice(6) - +y.b.slice(6));
    for (const x of lots) {
      if (!house(x.p)) continue;
      const r = row([x], "house lot (single)", ""); if (r && r.units_std_lawful >= 5) ldRows.push(r);
    }
    // same-owner zoning lots (adjacent, owner-matched; vacant and garage lots included)
    const used = new Set();
    for (let i = 0; i < lots.length; i++) {
      if (used.has(i)) continue;
      const g = [lots[i]];
      for (let j = i + 1; j < lots.length; j++) if (sameOwner(lots[j].p.OwnerName, lots[i].p.OwnerName) && touch(g[g.length - 1].b, lots[j].b)) { g.push(lots[j]); used.add(j); }
      if (g.length > 1) { const r = row(g, `same-owner zoning lot (${g.length} lots)`, ""); if (r && r.units_std_lawful >= 5) ldRows.push(r); }
    }
    // assembly potential: each house lot with each adjacent house lot of a different owner (pairs), never priced as assembled
    for (let i = 0; i < lots.length; i++) for (let j = i + 1; j < lots.length; j++) {
      const a = lots[i], b = lots[j];
      if (!house(a.p) || !house(b.p) || sameOwner(a.p.OwnerName, b.p.OwnerName) || !touch(a.b, b.b)) continue;
      const r = row([a, b], "assembly potential (2 lots)", ""); if (r && r.units_std_lawful >= 10) ldRows.push(r);
    }
  }
  // filed zoning lots in these districts (claimed layer), priced on the filed lot area at the tier caps for comparison
  try {
    const CZ = JSON.parse(fs.readFileSync(path.join(ROOT, "rules", "claimed_zoning_lots.json"), "utf8")).lots;
    for (const z of CZ) if (z.district in LD) {
      const [fs0, fq] = LD[z.district];
      ldRows.push({ kind: "filed (DOB NOW, claimed)", shape: `filed zoning lot ${z.job}`, bbls: z.lots.map((l) => `2${z.block}${l}`).join("+"), address: z.address, district: z.district, lot_sf: z.lot_area_sf,
        far_std: fs0, far_qrs: z.district === "R5D" ? "" : fq, units_std_design_795: designUnits(z.lot_area_sf * fs0), units_std_lawful: lawfulUnits(z.lot_area_sf * fs0),
        units_qrs_design_795: z.district === "R5D" ? "" : designUnits(z.lot_area_sf * fq), units_qrs_lawful: z.district === "R5D" ? "" : lawfulUnits(z.lot_area_sf * fq),
        qrs_status: `filed FAR ${z.filed_far} vs cap ${z.district === "R5D" ? fs0 : fq}: ${z.filed_far <= (z.district === "R5D" ? fs0 : fq) ? "within cap" : "ABOVE cap"}`, dof_value: "", owner: "",
        letter_ready: "N", flags: `CLAIMED, not verified: ${z.posture}; certification ${z.certification}; ${z.filed_units} units filed` });
    }
  } catch {}
  // Dec 17 (Nikko A2): ranked by what the zoning allows (QRS units where available, else standard units, then lot area), not by assessed value
  const uu = (r) => +(r.units_qrs_lawful || r.units_std_lawful || 0);
  ldRows.sort((a, b) => uu(b) - uu(a) || +b.lot_sf - +a.lot_sf || String(a.bbls).localeCompare(String(b.bbls)));
  ldRows.forEach((r, i) => (r.rank = i + 1));
  const cols = ["rank", "kind", "shape", "bbls", "address", "district", "lot_sf", "far_std", "far_qrs", "units_std_design_795", "units_std_lawful", "units_qrs_design_795", "units_qrs_lawful", "qrs_status", "dof_value", "owner", "letter_ready", "flags"];
  const e = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
  writeAtomic(path.join(ROOT, "data", "finder_lowdensity.csv"), [cols.join(","), ...ldRows.map((r) => cols.map((k) => e(r[k] ?? "")).join(","))].join("\n") + "\n");
}

// ---------- on-market: every Bronx listing
const zoningRows = csvIn("zoning.csv");
const ADDR = JSON.parse(fs.readFileSync(ADDR_INDEX, "utf8"));
const listingRows = csvIn("listings.csv").filter((r) => TOWN_RE.test((r.town || "").trim()));
let listed = 0; const listingMiss = [];
for (const r of listingRows) {
  const m = (r.url + " " + r.notes).match(/(?<!\d)2\d{9}(?!\d)/g);
  // Dec 16: the intake's resolution (bbl_resolved: every lot of a package, standing corrections applied) wins; resolving the
  // address here took only the first lot of 3 multi-lot listings, so their works-at figure covered one lot
  const intake = String(r.bbl_resolved || "").split("+").filter((b) => /^2\d{9}$/.test(b) && S.pluto.has(b));
  let bbls = intake.length ? intake : m ? [...new Set(m)].filter((b) => S.pluto.has(b)) : [];
  if (!bbls.length) { const A = await addrResolve(r.address); if (A) bbls = Array.isArray(A) ? A : [A]; }
  bbls = bbls.filter((b) => S.pluto.has(b));
  if (!bbls.length) { listingMiss.push(r.address); continue; }
  const p = S.pluto.get(bbls[0]);
  const ex = exclusion(p, S.context.get(bbls[0]) || {});
  const out = evaluate(bbls, "on-market", qualifies(p) ? "listing" : "listing (district below R6)", { price: num(String(r.price).replace(/[^\d.]/g, "")), source: `listings.csv ${r.date} ${r.source}`, note: ex || (closed.get(bbls[0]) ? `ledger ${closed.get(bbls[0])}` : "") });
  out.letter_ready = "";
  cand.push(out); listed++;
}
async function addrResolve(a) {
  // 1) a zoning review for the same address already carries its BBL(s); 2) exact snapshot address; 3) DOF house-number range.
  // Fuzzy matches are never taken silently.
  const key = (x) => String(x || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  for (const z of zoningRows) if (key(z.address) === key(a)) { const m = String(z.parcel_id).match(/2\d{9}/g); if (m) return expandRange(z.parcel_id) || m[0]; }
  const sp = splitAddr(a); if (!sp) return null;
  for (const n of sp.nums) { const b = ADDR.exact[`${n}|${sp.street}`]; if (b) return b; }
  for (const n of sp.nums) for (const [lo, hi, b] of ADDR.ranges[sp.street] || []) if (lo <= n && n <= hi) return b;
  return null;
}
function expandRange(s) {
  const m = String(s).match(/\b2(\d{5})(\d{4})-2\1(\d{4})\b/); if (!m) return null;
  const out = []; for (let n = +m[2]; n <= +m[3]; n++) out.push(`2${m[1]}${String(n).padStart(4, "0")}`); return out;
}
function splitAddr(a) {
  a = String(a || "").replace(/\(.*?\)/g, " ").toUpperCase();
  const m = a.match(/^\s*((?:\d+[A-Z]?\s*(?:-|–|&|,|AND)\s*)*\d+)[A-Z]?\s+([^,]*)/); if (!m) return null;
  const AB = { AVENUE: "AVE", AV: "AVE", STREET: "ST", BOULEVARD: "BLVD", BLV: "BLVD", PLACE: "PL", ROAD: "RD", PARKWAY: "PKWY", PY: "PKWY", PKY: "PKWY", TERRACE: "TER", COURT: "CT", DRIVE: "DR",
    LANE: "LN", EXPRESSWAY: "EXPY", SQUARE: "SQ", EAST: "E", WEST: "W", NORTH: "N", SOUTH: "S", SAINT: "ST", CONCOURSE: "CONC", CONCOURS: "CONC", HIGHWAY: "HWY" };
  const street = m[2].replace(ADDR_SUFFIX_RE, "").replace(/[^A-Z0-9 ]/g, " ").replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1").split(/\s+/).filter(Boolean).map((t) => AB[t] || t).join(" ")
    .replace(/\b([A-Z]{3,})S\b(?= (AVE|ST|PL|RD)$)/, "$1");
  return { nums: (m[1].match(/\d+/g) || []).map(Number), street };
}

// ---------- rank: pipeline band first (10-150 lawful units, ZR §23-52; Dec 17: was @795), the scale BOUNTY buys, larger sites after; within a band by
// units, weighted by distance under the $125 ceiling (max)
const BAND = [10, 150];
const inBand = (r) => r.units_lawful >= BAND[0] && r.units_lawful <= BAND[1];
const score = (r) => r.units_lawful * (r.under_line_pct === "" ? 0.6 : Math.max(0.2, 1 + Math.min(60, r.under_line_pct) / 100));
// one row per lot set (Job 14): an assemblage reached from two seed lots, or as both a listing and an off-market set, is one
// candidate; the listing row wins, else the first found
{ const seen = new Map(); for (const r of cand) { const k = r.bbls.split("+").sort().join("+"); const o = seen.get(k); if (!o || (o.kind !== "on-market" && r.kind === "on-market")) seen.set(k, r); }
  const before = cand.length; cand.splice(0, cand.length, ...new Set(seen.values())); if (before !== cand.length) console.log(`finder: ${before - cand.length} duplicate lot-set rows dropped`); }
cand.forEach((r) => (r.band = r.kind === "on-market" ? "listing" : inBand(r) ? "pipeline band" : r.units_lawful > BAND[1] ? "large site" : "small"));
const bandOrder = { "listing": 0, "pipeline band": 1, "large site": 2, "small": 3 };
// Dec 17: within a band, a lot set with an ACRIS deed since 2025-12 ranks after the unsold ones (it just traded: not a target).
// Ranking only: the recorded sale still prints display-only and is never a price input.
const sold = (r) => (String(r.recent_sale).startsWith("deed") ? 1 : 0);
cand.sort((a, b) => (a.band === "listing" || b.band === "listing" ? 0 : bandOrder[a.band] - bandOrder[b.band]) || sold(a) - sold(b) || score(b) - score(a));
const listings = cand.filter((r) => r.band === "listing"); const others = cand.filter((r) => r.band !== "listing");
cand.length = 0; cand.push(...others.filter((r) => r.band === "pipeline band"), ...listings, ...others.filter((r) => r.band !== "pipeline band"));
cand.forEach((r, i) => (r.rank = i + 1));
const cols = ["rank", "band", "kind", "shape", "bbls", "address", "district", "lot_sf", "bsf_std", "bsf_aff", "units_design_795", "units_lawful", "fittable_sf", "fit_verdict",
  "ceiling_125", "ceiling_120", "rung_110", "rung_100", "rung_90", "rung_80", "ceiling_125_vs_ask", "ceiling_120_vs_ask", "rung_110_vs_ask", "rung_100_vs_ask", "rung_90_vs_ask", "rung_80_vs_ask", "opening_low", "opening_high", "price", "price_basis", "price_per_bsf", "under_line_pct", "owner", "owner_check", "letter_ready", "mailing_address", "recent_sale", "flags", "source"];
const enc = (v) => { v = v == null ? "" : String(v); return /[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v; };
writeAtomic(path.join(ROOT, "data", "finder_candidates.csv"), [cols.join(","), ...cand.map((r) => cols.map((c) => enc(r[c])).join(","))].join("\n") + "\n");
const snap = `MapPLUTO ${S.manifest.datasets.pluto?.publisher_release} (extracted ${String(S.manifest.datasets.pluto?.extracted_utc).slice(0, 10)}); ${acrisGood}; DOF ${S.manifest.datasets.dof?.publisher_release}`;
const md = [`# BOUNTY finder — ${new Date().toISOString().slice(0, 10)}`, "", `Snapshot: ${snap}`, "",
  `${stats.lots.toLocaleString()} Bronx lots scanned · ${stats.qualifying.toLocaleString()} in R6+ / C-equivalent / MX districts · excluded ${JSON.stringify(stats.excluded)} · ${stats.underbuilt.toLocaleString()} underbuilt`,
  `${cand.length.toLocaleString()} candidates: ${cand.filter((r) => r.kind === "off-market" && !/assemblage|cluster/.test(r.shape)).length} single lots, ${asmCount} assemblages / clusters, ${soCount} same-owner zoning lots, ${claimedCount} filed zoning lots (DOB NOW, claimed), ${ldRows.length} R4A/R5 screen rows (finder_lowdensity.csv), ${listed} listings` + (listingMiss.length ? ` (${listingMiss.length} listings did not resolve: ${listingMiss.join("; ")})` : ""),
  `Ranking: the pipeline band (${BAND[0]}-${BAND[1]} lawful units, ZR §23-52) first, by units weighted by distance under the $${CEIL_MAX} ceiling (max), a lot set with an ACRIS deed since 2025-12 after the unsold ones; then every listing; then larger and smaller sites.`,
  `Off-market rows carry no price (DOF assessed value is never a price input); ceilings are $125/BSF max with the $120/BSF standard (the most payable, not offers); opening offers $80-$100/BSF. Letter-ready requires an ACRIS owner match; mailing addresses only where a deed states one.`, "",
  "| # | band | kind | address | district | lawful units (§23-52) | BSF std | ask ($/BSF) | ceiling @$125 absolute / @$120 std (vs ask) | rung @$110 | rung @$100 | rung @$90 | rung @$80 (each vs ask) | owner check |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
  ...cand.slice(0, 50).map((r) => `| ${r.rank} | ${r.band} | ${r.kind} · ${r.shape} | ${r.address} | ${r.district} | ${r.units_lawful} | ${r.bsf_std.toLocaleString()} | ${r.price ? "$" + Math.round(r.price).toLocaleString() + " = $" + r.price_per_bsf + "/BSF (" + r.price_basis + ")" : "none (off-market)"} | $${r.ceiling_125.toLocaleString()} (${r.ceiling_125_vs_ask}) / $${r.ceiling_120.toLocaleString()} (${r.ceiling_120_vs_ask}) | $${r.rung_110.toLocaleString()} (${r.rung_110_vs_ask}) | $${r.rung_100.toLocaleString()} (${r.rung_100_vs_ask}) | $${r.rung_90.toLocaleString()} (${r.rung_90_vs_ask}) | $${r.rung_80.toLocaleString()} (${r.rung_80_vs_ask}) | ${r.owner_check.slice(0, 40)} |`)];
writeAtomic(path.join(ROOT, "data", "finder.md"), md.join("\n") + "\n");
console.log(md.slice(0, 7).join("\n"));
