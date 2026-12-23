// BOUNTY decision brief engine (Job 8). One brief per site (one BBL or an assemblage), two forms from the same run:
//   bounty/data/briefs/<key>.md      stacked blocks, phone-readable, forwardable (no wide tables)
//   bounty/data/briefs/index.json    one machine-readable row per brief (+ briefs.csv) for ranking and the board check
// Usage:
//   node bounty/engine/brief.mjs 2028640021                 one lot
//   node bounty/engine/brief.mjs 2030960009+2030960008      an assemblage
//   node bounty/engine/brief.mjs --top 20                   the finder's top candidates
// Bronx snapshot + inbox CSVs only; no network. A missing input prints MISSING with its blocker, never a guess or a zero.
// The system never contacts anyone and never sends a letter.
import { SNAP, ADDR_INDEX, TOWN_RE, ADDR_SUFFIX_RE, BBL_PREFIX, PACK } from "../rules/pack.mjs";
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { fileURLToPath } from "node:url";
import { analyze } from "../../site/envelope/engine.js";
import { loadSnapshotNode, parseCSV } from "../../site/envelope/snapshot_nyc.js";
import { churchState } from "../../site/envelope/church.js";
import { makeLiveMap } from "./livemap.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(HERE, "..");
const OUT = process.env.BRIEFS_OUT || path.join(ROOT, "data", "briefs");   // full_run sets BRIEFS_OUT to a staging folder (Dec 15 replace rule)
import { lawfulUnits, designUnits, CITE as UNIT_CITE } from "../../site/envelope/units.js";
import { CFG, proforma, recycleBreakeven, valueBreakeven, priceAtRecycle, route2Max } from "./proforma.mjs";
import { voucher, amiRent, parseMix, ADMINS } from "./rents.mjs";
import { subsidyRoute, subsidyLines, inventoryLines, updateLines, scaleMix, datedSheetLines } from "./subsidy.mjs";
// Dec 18 (Nikko, two lines, as clarified): screen / track at $150/BSF; $120 / $125 are CEILINGS (the most payable), never offers. Every
// brief prints the ceiling (max) at $125 with the standard ceiling at $120 alongside, and the opening offer at $80-$100/BSF; a price's $/BSF prints with its band: OFFERABLE (<= $125), IN-SCREEN ($125-150),
// OVER-SCREEN (> $150). approvals_in_hand.csv no longer sets a price tier: a sourced row prints as a fact only.
const APPROVED = (() => { const f = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "inbox", "approvals_in_hand.csv");
  try { return new Map(parseCSV(fs.readFileSync(f, "utf8")).filter((r) => /bronx/i.test(r.town || "") && (r.source || "").trim()).map((r) => [String(r.printkey).trim(), r])); } catch { return new Map(); } })();
const approvedFor = (bbls) => bbls.length > 0 && bbls.every((b) => APPROVED.has(String(b)));

const COST = JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "cost_params.json"), "utf8"));
export { CFG, proforma, recycleBreakeven, route2Max };
export const _data = () => ({ S, M, parties, docsByBBL, status, EDES, inbox });
const S = await loadSnapshotNode(path.dirname(SNAP), path.basename(SNAP));
applyLotOverrides(S);   // verified lot areas from standing_corrections.json (Dec 17)
const QD = (() => { try { const m = new Map(); for (const r of parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, "hud_qct_dda.csv.gz"))).toString("utf8"))) m.set(r.bbl, r); return m; } catch { return null; } })();
const DECS = (() => { try { const m = new Map(); for (const r of parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, "dec_spills.csv.gz"))).toString("utf8"))) if (r.bbl) { if (!m.has(r.bbl)) m.set(r.bbl, []); m.get(r.bbl).push(r); } return m; } catch { return null; } })();
const DECR = (() => { try { const m = new Map(); for (const r of parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, "dec_remediation.csv.gz"))).toString("utf8"))) if (r.bbl) { if (!m.has(r.bbl)) m.set(r.bbl, []); m.get(r.bbl).push(r); } return m; } catch { return null; } })();
const EDES = (() => { try { return new Map(parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, "e_designations.csv.gz"))).toString("utf8")).map((r) => [String(r.BBL), r.DESCRIPTION])); } catch { return new Map(); } })();
import { makeZola } from "./zola.mjs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
import { applyLotOverrides } from "./lot_overrides.mjs";
const gz = (f) => parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, f))).toString("utf8"));
const inbox = (f) => { try { return parseCSV(fs.readFileSync(path.join(ROOT, "inbox", f), "utf8")); } catch { return []; } };
const num = (x) => { const v = +String(x ?? "").replace(/[^\d.-]/g, ""); return isFinite(v) ? v : 0; };
const $ = (n, d = 0) => n == null || !isFinite(n) ? "MISSING" : (n < 0 ? "-$" : "$") + Math.abs(n).toLocaleString("en-US", { maximumFractionDigits: d, minimumFractionDigits: d });
const sf = (n) => n == null ? "MISSING" : Math.round(n).toLocaleString("en-US") + " SF";
const MISSING = (what, blocker) => `MISSING: ${what} (${blocker})`;

// ---------------------------------------------------------------- reference data (loaded once)
const M = S.manifest.datasets;
const ZOLA = makeZola(SNAP, S, M);
export const DATA_AS_OF = (() => { const ex = Object.values(M).map((d) => String(d.extracted_utc || "").slice(0, 10)).filter(Boolean).sort(); const ac = /good through (\d{4}-\d{2}-\d{2})/.exec(M.acris_master?.publisher_release || "")?.[1];
  return `**Data as of:** city snapshot ${ex[ex.length - 1] || "n/a"} (oldest layer ${ex[0] || "n/a"}) · ACRIS recordings through ${ac || "n/a"} · rents per rent_schedule.csv vintages printed in block 5`; })();
const vint = (k) => `${M[k]?.publisher_release || "?"}${M[k]?.layer_vintage ? ` (layer vintage ${M[k].layer_vintage})` : ""}, extracted ${String(M[k]?.extracted_utc || "?").slice(0, 10)}`;
const SNAP_LINE = [`MapPLUTO ${vint("pluto")}`, `DCP zoning districts ${vint("zoning_districts")}`, `DCM street widths ${vint("dcm_streets")}`,
  `ACRIS ${vint("acris_master")}`, `DOB ${vint("dob")}`, `DOF ${vint("dof")}`, `FEMA NFHL ${vint("fema_zones")}`, `(E) ${vint("e_designations")}`];
const legals = gz("acris_legals.csv.gz"), master = new Map(gz("acris_master.csv.gz").map((m) => [m.document_id, m]));
const parties = new Map(); for (const p of gz("acris_parties.csv.gz")) { if (!parties.has(p.document_id)) parties.set(p.document_id, []); parties.get(p.document_id).push(p); }
const docsByBBL = new Map(); for (const l of legals) { if (!docsByBBL.has(l.bbl)) docsByBBL.set(l.bbl, []); const m = master.get(l.document_id); if (m) docsByBBL.get(l.bbl).push(m); }
const dobByBBL = new Map(); for (const r of gz("dob_filings.csv.gz")) { if (!dobByBBL.has(r.bbl)) dobByBBL.set(r.bbl, []); dobByBBL.get(r.bbl).push(r); }
const ADDR = JSON.parse(fs.readFileSync(ADDR_INDEX, "utf8"));
const status = new Map(inbox("status.csv").map((r) => [r.bbl, r]));
const cleared = new Map(inbox("church_cleared.csv").map((r) => [r.bbl, r]));
const priceUpdates = (() => { try { return inbox("price_updates.csv"); } catch { return []; } })();
const listings = inbox("listings.csv"), offmarket = inbox("offmarket.csv"), zoning = inbox("zoning.csv"), letters = inbox("letters_log.csv");
let watchHist = []; try { watchHist = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "watch_flags.json"), "utf8")); } catch {}

const AB = { AVENUE: "AVE", AV: "AVE", STREET: "ST", BOULEVARD: "BLVD", BLV: "BLVD", PLACE: "PL", ROAD: "RD", PARKWAY: "PKWY", PY: "PKWY", PKY: "PKWY", TERRACE: "TER",
  COURT: "CT", DRIVE: "DR", LANE: "LN", EXPRESSWAY: "EXPY", SQUARE: "SQ", EAST: "E", WEST: "W", NORTH: "N", SOUTH: "S", SAINT: "ST", CONCOURSE: "CONC", CONCOURS: "CONC", HIGHWAY: "HWY" };
function resolveAddr(a) {
  a = String(a || "").replace(/\(.*?\)/g, " ").toUpperCase();
  const m = a.match(/^\s*((?:\d+[A-Z]?\s*(?:-|–|&|,|AND)\s*)*\d+)[A-Z]?\s+([^,]*)/); if (!m) return null;
  const street = m[2].replace(ADDR_SUFFIX_RE, "").replace(/[^A-Z0-9 ]/g, " ").replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1").split(/\s+/).filter(Boolean)
    .map((t) => AB[t] || t).join(" ").replace(/\b([A-Z]{3,})S\b(?= (AVE|ST|PL|RD)$)/, "$1");
  const nums = (m[1].match(/\d+/g) || []).map(Number);
  for (const n of nums) { const b = ADDR.exact[`${n}|${street}`]; if (b) return b; }
  for (const n of nums) for (const [lo, hi, b] of ADDR.ranges[street] || []) if (lo <= n && n <= hi) return b;
  return null;
}
const rowBBLs = (r, cols) => [...new Set(cols.flatMap((c) => String(r[c] || "").match(/(?<!\d)2\d{9}(?!\d)/g) || []))];
function rowsFor(bbl, rows, cols, addrCol = "address", bronxOnly = true) {
  return rows.filter((r) => {
    const b = rowBBLs(r, cols); if (b.length) return b.includes(bbl);
    if (bronxOnly && r.town && !new RegExp(PACK.parcel_layer.town_contains, "i").test(r.town)) return false;
    return String(r[addrCol] || "").split(";").some((a) => resolveAddr(a) === bbl);
  });
}

// calibration rows carry CD market rents: they never feed a brief
// Job 10 Part 6 market check: Muse's bounty/inbox/market_rents.csv (observed asking-rent medians by ZIP and bedroom count).
// A cell flagged MISSING (flag column or source text) is not usable; INVERTED-FLAGGED is usable but always prints its flag.
const marketCheck = inbox("market_rents.csv").filter((r) => r.zip && r.bedrooms).map((r) => {
  const flagText = `${r.flag || ""} ${r.source || ""}`;
  return { ...r, rent: +r.median_asking_rent_usd || 0, br: r.bedrooms.toUpperCase().replace("STUDIO", "0BR"),
    missing: /\bMISSING\b/i.test(flagText) || !(+r.median_asking_rent_usd), inverted: /INVERTED-FLAGGED/i.test(flagText) }; });
const mcFor = (zip, br) => marketCheck.find((r) => r.zip === String(zip) && r.br === br);
const dealInputs = new Map(inbox("deal_inputs.csv").filter((r) => r.bbl && r.case !== "calibration").map((r) => [r.bbl, r]));

// ---------------------------------------------------------------- one brief
export function brief(bbls) {
  bbls = [...new Set(bbls.map(String))];
  const lots = bbls.map((b) => S.lot(b));
  const missingLot = bbls.filter((b, i) => !lots[i]);
  const key = bbls.join("+");
  if (missingLot.length) return finish({ key, bbls, kind: "error", blocks: [["Site", [MISSING(`lot record for ${missingLot.join(", ")}`, "not in the Bronx MapPLUTO snapshot")]]], row: { key, state: "MISSING LOT" } });

  const site = analyze(lots, { inMIH: lots.some((l) => l.mih.inMIH) });
  const T = site.result.tiers, std = T.std, aff = T.uap;
  const ctxs = bbls.map((b) => S.context.get(b) || {});
  const P = bbls.map((b) => S.pluto.get(b));
  const st = bbls.map((b) => status.get(b)).filter(Boolean);
  const cls = st.map((s) => s.class).filter(Boolean);
  const stateWord = st.length ? [...new Set(st.map((s) => s.status))].join(" / ") : "";
  const blocks = [], row = { key, bbls: key, address: lots.map((l) => l.address).join(" + "), snapshot: `MapPLUTO ${M.pluto?.publisher_release} extracted ${String(M.pluto?.extracted_utc).slice(0, 10)}` };

  // 1. Site -------------------------------------------------------------------
  const siteLines = [
    `${lots.map((l) => l.address).join(" + ")} · BBL ${bbls.join(", ")}`,
    `Lot ${sf(site.summary.lotArea)} · ${site.summary.frontage} x ${site.summary.depth} ft · ${site.summary.lotType}${lots.some((l) => l.irregular) ? " · irregular (survey)" : ""}` + (bbls.length > 1 ? ` · ${bbls.length}-lot assemblage` : ""),
    `District: ${site.lots.map((l) => l.portions.map((p) => `${p.raw}${p.district && p.district !== p.raw ? ` (=${p.district})` : ""} ${sf(p.area)}`).join(" + ")).join("; ")}`,
    `Overlay: ${[...new Set(lots.flatMap((l) => l.overlays))].join(", ") || "none"} · Special district: ${[...new Set(lots.flatMap((l) => l.special))].join(", ") || "none"}`,
    `MIH: ${lots.some((l) => l.mih.inMIH) ? `in an MIH area (${[...new Set(lots.map((l) => l.mih.options).filter(Boolean))].join("; ")})` : "not in an MIH area (UAP applies to the affordable tier)"}`,
    `Street: ${lots.map((l) => l.wideSource).filter((v, i, a) => a.indexOf(v) === i).join("; ")}${std.basis.includes("wide-street") ? " · moves FAR (wide-street row)" : ""}`,
    `Existing: ${P.map((p) => `${p.BldgClass || "?"} ${num(p.BldgArea).toLocaleString()} SF, ${num(p.UnitsRes)} units, built ${p.YearBuilt || "?"}`).join("; ")} (judged as if vacant)`,
  ];
  blocks.push(["1. Site", siteLines]);
  blocks.push(["1a. Intersecting layers (ZoLa)", ZOLA.layers(bbls)]);
  blocks.push(["1b. Neighborhood context", ZOLA.context(bbls)]);

  // church / dead-lot short-circuits ---------------------------------------------
  const church = lots.map((l) => churchState(l.bbl, l.church || cls.some((c) => /CHURCH/i.test(c)), cleared)).find((c) => c.state !== "none");
  const dead = st.find((s) => /^(SOLD|KILLED)$/i.test(s.status));
  if (church && !church.target) {
    const s0 = st[0] || {};
    const c = cleared.get(bbls[0]);
    const avail = c ? /^y/i.test(c.availability_verified) : false, build = c ? /^y/i.test(c.buildability_verified) : false;
    const histLM = P.some((p) => p.HistDist || p.Landmark);
    const limbs = [];
    if (!build) limbs.push(`buildability not verified${histLM ? ` (landmark / historic district: ${[...new Set(P.map((p) => [p.HistDist, p.Landmark].filter(Boolean).join(" ")))].join("; ")})` : /buildability/i.test(s0.evidence || "") ? " (" + (s0.evidence.match(/[^.]*buildability[^.]*/i) || [""])[0].trim() + ")" : ""}`);
    if (!avail) limbs.push(`availability not verified${/UNDER CONTRACT|SOLD/i.test(s0.status || "") ? ` (status ${s0.status}: not available)` : ""}`);
    blocks.push(["Status", [`${stateWord || "no ledger status"} · class CHURCH-HELD`, `Owner of record: ${[...new Set(P.map((p) => p.OwnerName))].join("; ")}`, `Failing limb(s): ${limbs.join("; ")}`,
      "Church rule (2026-12-06): out of targets unless buildability AND availability are both verified in church_cleared.csv.", "No recommendation and no price ladder for a held lot."]]);
    return finish({ key, bbls, kind: "church-held", blocks, row: { ...row, state: "CHURCH-HELD", status: stateWord, failing_limbs: limbs.join("; "), recommendation: "" } });
  }
  if (dead) {
    blocks.push(["Status", [`${dead.status}${dead.status_date ? " " + dead.status_date : ""} (status.csv)`, `Evidence: ${dead.evidence}`, "Dead lot: no recommendation."]]);
    return finish({ key, bbls, kind: "dead", blocks, row: { ...row, state: dead.status, status: stateWord, recommendation: "" } });
  }

  // 2. Envelope ------------------------------------------------------------------
  const u795 = (t) => designUnits(t.governing), u680 = (t) => lawfulUnits(t.governing);   // Dec 17: lawful max per ZR §23-52 (>=0.75 rounds up); 795 is a design scenario only
  const upside = site.result.upside.filter((x) => x.site);
  if (site.summary.lotType === "corner") upside.push({ tier: "corner lot (100% coverage, no rear yard)", delta: null });
  if (site.summary.lotType === "through") upside.push({ tier: "through lot (rear-yard equivalent instead of a rear yard)", delta: null });
  if (site.lots.some((l) => l.portions.some((p) => p.special))) upside.push({ tier: "special-district provision", delta: null });
  // A1. street classification ------------------------------------------------------
  const DCM = M.dcm_streets || {};
  const dcmSrc = `DCP DCM_Street_Center_Line (data last edited ${DCM.layer_vintage || "?"}, snapshot pulled ${String(DCM.extracted_utc || "?").slice(0, 10)})`;
  const streetLines = lots.map((l) => {
    const si = l.streetInfo || {}, out = [];
    const cls = (w) => w == null ? "width not in the snapshot: NARROW ASSUMED (conservative)" : `${w} ft, ${w >= 75 ? "WIDE" : "NARROW"} (wide = 75 ft or more, ZR §12-10)`;
    out.push(`${l.address}: front ${si.street || "street not named in the snapshot"}: ${cls(si.frontWidth)}`);
    if (si.crossStreet) out.push(`  cross ${si.crossStreet}: ${cls(si.crossWidth)}`);
    // Nikko's rulings (Dec 17, 2026): every verified-wide frontage (front, corner cross street, through-lot rear) gives a 100 ft
    // wide-street strip; overlap counts once; the governing rows print per frontage.
    const role = l.lotType === "through" ? "rear street (through lot)" : "cross street (corner)";
    const governs = si.crossStreet ? `governing rows by frontage: front ${si.frontWidth != null && si.frontWidth >= 75 ? "wide-street strip" : "base row"}; ${role} ${si.crossWidth != null && si.crossWidth >= 75 ? "wide-street strip (ZR §23-22 fn 1)" : si.crossWidth == null ? "no strip (width not verified)" : "base row"}${l.lotType === "corner" ? "; the cross street also sets the side setback" : ""}` : "single frontage";
    out.push(`  ${governs} · tier triggered: ${std.basis.includes("wide-street") ? "wide-street row" : "narrow-street row"} (${std.basis}) · source ${dcmSrc}`);
    return out;
  }).flat();
  // A2. parking status -------------------------------------------------------------
  const pz = [...new Set(lots.map((l) => l.parkingZone).filter(Boolean))];
  const tzRaw = [...new Set(P.map((p) => p.TrnstZone).filter(Boolean))].join("; ");
  let parkLines, parkFit = null;
  if (!site.result.parking) parkLines = [`Parking: ${MISSING("parking read", `low-density district (${site.result.governing?.district || lots[0].zonedist}): ZR §25-2x low-density read not done for this lot`)}`];
  else if (pz.length !== 1) parkLines = [`Parking: ${MISSING("parking read", pz.length ? `lots fall in more than one transit zone (${pz.join(", ")})` : /25-241/.test(tzRaw) ? `MapPLUTO TrnstZone reads "${tzRaw}": the lot is under the special parking provisions of ZR §25-241, whose code read has not been done; not assumed waived` : `transit zone not on the lot record (MapPLUTO TrnstZone "${tzRaw || "blank"}"); not assumed waived`)}`];
  else {
    const pk = site.result.parking.find((x) => x.zone === pz[0]);
    const u = std.governing ? lawfulUnits(std.governing) : 0;
    const word = pk.rate === 0 ? "WAIVED / NONE" : pk.spacesStandardTier === 0 ? "WAIVED / NONE" : pk.affordableRate < pk.rate ? "REQUIRED (REDUCED for income-restricted units)" : "REQUIRED";
    const why = pk.rate === 0 ? `no requirement in the ${pk.label} (${pk.cite}, City of Yes)` : pk.spacesStandardTier === 0 ? `${(pk.rate * 100).toFixed(0)}% of units would be required, but the count falls within the waiver (${pk.cite})` : `${(pk.rate * 100).toFixed(0)}% of dwelling units (${pk.cite}); income-restricted units ${(pk.affordableRate * 100).toFixed(0)}%`;
    parkLines = [`Parking: ${word}: ${why} · transit zone ${pk.label} (MapPLUTO TrnstZone "${tzRaw}", DCP City of Yes transit zones)`,
      ...(pk.spacesStandardTier > 0 ? (() => {
        const per = COST.parking_sf_per_space.value, plate = std.geometry?.floors?.[0]?.plate || 0, open = Math.max(0, site.summary.lotArea - plate);
        const fit = Math.min(pk.spacesStandardTier, Math.floor(open / per)), short = pk.spacesStandardTier - fit;
        parkFit = { req: pk.spacesStandardTier, fit, short, cellarSF: short * per };
        return [`  BINDS: ${pk.spacesStandardTier} spaces required on the standard tier (+${pk.spacesOnAffordableUnits} on affordable-tier units at ${(pk.affordableRate * 100).toFixed(0)}%) · ${fit} fit at grade (open lot ${sf(open)} beside the ${sf(plate)} plate, ${per} SF/space planning convention) · shortfall ${short}`,
          ...(short > 0 ? [`  To satisfy it: ${sf(short * per)} of parking area off the open lot: a cellar level of that size, or that much ground-floor area taken from the plate, or an off-site / reduction path where ZR Article II Chapter 5 allows one (not read for this lot). Stated as a physical requirement, not a cost.`] : [])]; })()
        : ["  Does not bind on this lot."]),
  ];
    Object.assign(row, { parking: word, parking_spaces: pk.spacesStandardTier });
  }
  blocks.push(["2. Envelope (verified)", [
    `Standard tier · ${std.basis}: ${sf(std.zfa)} zoning floor area; governing ${sf(std.governing)} → ${u680(std)} units lawful max (${UNIT_CITE}) · ${u795(std)} design scenario @795 SF avg gross (not an as-of-right count)`,
    `Affordable tier · ${aff.basis}: ${sf(aff.governing)} → ${u680(aff)} units lawful max (§23-52) · ${u795(aff)} design @795 (program tier: shown, never counted as upside)`,
    `Fit: ${site.result.verdict} · fit ratio ${std.fitRatio ?? "n/a"} (fittable ${std.fittable == null ? "n/a" : sf(std.fittable)}) · height ${std.heights ? `${std.heights.base}' base / ${std.heights.height}' max` : "n/a"}`,
    `Included in governing: ${(site.result.included || []).length ? site.result.included.map((x) => `${x.tier} +${sf(x.delta)}`).join("; ") : "none"} · ${site.farRow}`,
    `Site-driven upside: ${upside.length ? upside.map((x) => `${x.tier}${x.delta ? " +" + sf(x.delta) : ""}`).join("; ") : "none"}`,
    // Dec 22 ruling: a wide-street row that a zoning review computed but the Digital City Map has not verified prints as a flagged upside, never priced
    ...(/narrow-assumed/.test(std.basis) ? zoning.filter((z) => bbls.some((b) => String(z.parcel_id || "").includes(String(b)))).flatMap((z) => {
      const m = String(z.max_units_estimate || "").match(/Wide-street standard[^:]*:\s*(\d[\d,]*\s*x\s*[\d.]+\s*=\s*[\d,]+\s*BSF);\s*[\d,]+\s*\/\s*680\s*=\s*[\d.]+\s*so\s*(\d+)\s*units/i);
      return m ? [`Flagged upside (zoning review ${z.id}, ${z.date}; not priced until the Digital City Map sheet for the frontage is read): wide-street row ${m[1]}, ${m[2]} units lawful max (ZR §23-52); the brief prices the narrow-assumed row`] : [];
    }) : []),
    "Street classification:", ...streetLines,
    ...parkLines,
  ]]);
  Object.assign(row, { zfa_std: std.zfa, bsf_std: std.governing, bsf_aff: aff.governing, units_design_795: u795(std), units_lawful: u680(std), tier_basis: std.basis, fit_verdict: site.result.verdict });

  // 3. Ownership and status ----------------------------------------------------------
  const deeds = bbls.map((b) => (docsByBBL.get(b) || []).filter((m) => String(m.doc_type).startsWith("DEED")).sort((a, b2) => (a.recorded_datetime || "").localeCompare(b2.recorded_datetime || "")).pop());
  const owners = bbls.map((b, i) => {
    const d = deeds[i];
    if (!docsByBBL.has(b)) return { line: `${b}: deed owner ${MISSING("ACRIS deed", "BBL not in the ACRIS watch yet; MapPLUTO lists " + (P[i].OwnerName || "?"))}`, mail: null };
    if (!d) return { line: `${b}: no deed in the ACRIS extract (MapPLUTO lists ${P[i].OwnerName})`, mail: null };
    const g = (parties.get(d.document_id) || []).filter((p) => p.party_type === "2");
    const mail = g.find((p) => p.address_1) ? [g.find((p) => p.address_1)].map((p) => [p.address_1, p.address_2, p.city, p.state, p.zip].filter(Boolean).join(", "))[0] : null;
    return { line: `${b}: ${g.map((p) => p.name).join("; ") || "?"} · deed ${String(d.document_date || d.recorded_datetime).slice(0, 10)} (recorded ${String(d.recorded_datetime).slice(0, 10)}, doc ${d.document_id}, $${num(d.document_amt).toLocaleString()})`,
      mail: mail ? `${mail} (ACRIS deed ${d.document_id})` : null, name: g.map((p) => p.name).join("; ") };
  });
  const ledgerMail = st.map((s) => (s.evidence || "").match(/Mailing address is ([^.]*)\./i)).filter(Boolean).map((m) => m[1]);
  const lettersHere = bbls.flatMap((b) => rowsFor(b, letters, ["bbl"], "address", false));
  const ltr = lettersHere.map((l) => {
    const n = l.notes || "";
    const stateL = (n.match(/STATUS\s+([a-z_]+)/i) || [, ""])[1];
    const price = (n.match(/\$([\d,]+)\s+(cash|financed)/i) || []);
    return { ref: (n.match(/LETTER\s+([\w-]+)/) || [, ""])[1], date: l.date, state: stateL, price: price[1] ? num(price[1]) : null, terms: price[2] || "",
      diligence: (n.match(/diligence\s+(\d+)\s+days/i) || [, null])[1], owner: l.owner_on_letter, raw: n };
  });
  const watch = watchHist.flatMap((h) => (h.flags || []).filter((f) => bbls.includes(f.bbl)).map((f) => `${f.date} ${f.kind} ${f.type}: ${f.what}`));
  const lstP = bbls.flatMap((b) => rowsFor(b, listings, ["bbl_resolved", "url", "notes"]));
  const offP = bbls.flatMap((b) => rowsFor(b, inbox("offmarket.csv"), ["bbl"], "address", false));
  const voice = (t) => /\b(voice|by phone|phone call|called|spoke (with|to))\b/i.test(t || "");
  const prov = [];
  for (const l of lstP) prov.push(`active listing: ${l.source || "portal ?"}, last seen ${l.date}${voice(l.notes) ? ` · broker/seller voice confirmation on record (${(l.notes.match(/[^.;]*(voice|phone|called|spoke)[^.;]*/i) || [""])[0].trim()})` : " · UNCONFIRMED: portal read only; availability closes only on broker/seller voice confirmation"}`);
  for (const s0 of st) prov.push(`ledger ${s0.status}${s0.status_date ? " " + s0.status_date : ""}: basis ${s0.source || "?"}${s0.acris_verified ? ` · ACRIS-verified ${s0.acris_verified}` : ""}${voice(s0.evidence) ? " · voice confirmation on record" : ""}`);
  for (const o of offP) prov.push(`off-market target: ${o.source || "?"} ${o.date}${o.status ? " · " + o.status : ""} (deed owner per block 3; availability UNCONFIRMED until the owner answers)`);
  const ltrP = bbls.flatMap((b) => rowsFor(b, letters, ["bbl"], "address", false));
  for (const l of ltrP) prov.push(`off-market, owner-letter route: letter ${((l.notes || "").match(/LETTER\s+([\w-]+)/) || [, "?"])[1]} ${l.date} to ${l.owner_on_letter || "?"} (letters_log.csv; owner per the ACRIS deed in this block); availability UNCONFIRMED until the owner answers`);
  const provWord = lstP.some((l) => voice(l.notes)) || st.some((s0) => voice(s0.evidence)) ? "CONFIRMED BY VOICE" : lstP.length ? "ACTIVE LISTING · UNCONFIRMED" : st.length || offP.length || ltrP.length ? "OFF-MARKET (ledger / deed basis) · availability UNCONFIRMED" : "UNCONFIRMED";
  Object.assign(row, { status_provenance: provWord });
  blocks.push(["3. Ownership and status", [
    `Status provenance: ${provWord}${prov.length ? "" : ": no listing, no ledger row, no off-market row; availability unknown"}`, ...prov.map((x) => "  " + x),
    ...owners.map((o) => `Deed owner of record: ${o.line}`),
    `Owner mailing: ${owners.map((o) => o.mail).filter(Boolean).join(" | ") || (ledgerMail.length ? `${ledgerMail.join(" | ")} (status.csv, per DOF tax bill)` : MISSING("mailing address", "no public record in the snapshot states one"))}`,
    `Ledger: ${stateWord ? `${stateWord}${cls.length ? " · " + cls.join(", ") : ""} (status.csv)` : "no status.csv row (not sold, killed or conflicted on record)"}${stateWord === "NOT SOLD" ? " · live candidate" : ""}`,
    `Watcher since baseline: ${watch.length ? watch.join("; ") : "no new recordings or filings flagged"} (ACRIS ${M.acris_master?.publisher_release})`,
    ...(ltr.length ? ltr.map((l) => `Letter ${l.ref || "?"} ${l.date}: ${l.state || "state ?"} · ${l.price ? $(l.price) + " " + l.terms : "price not stated"}${l.diligence ? ` · diligence ${l.diligence} days` : ""} · to ${l.owner}`) : ["Letter: none in letters_log.csv"]),
  ]]);
  Object.assign(row, { status: stateWord, deed_owner: owners.map((o) => o.name || "").join("; "), letter_state: ltr.map((l) => l.state).join("; "), letter_price: ltr.map((l) => l.price || "").join("; ") });

  // 4. Price basis -----------------------------------------------------------------
  const lst = bbls.flatMap((b) => rowsFor(b, listings, ["bbl_resolved", "url", "notes"]));
  const prices = [];
  for (const u of priceUpdates.filter((u) => bbls.includes(String(u.bbl)))) prices.push({ kind: "broker-confirmed", v: num(u.price), src: `price_updates.csv ${u.date} (${u.source}): ${u.note}`, checked: u.date });
  for (const l of lst) if (num(l.price)) prices.push({ kind: "ask", v: num(l.price), src: `listings.csv ${l.date} (${l.source})`, checked: l.date });
  // Nikko's ruling, Dec 13 (LA4): a verdict rests only on a price the market produced (broker-confirmed, ask, recorded sale).
  // An offer letter is Nikko's own offer: a labeled reference line, never a price basis. The $125 ceiling is the most payable, never a price and never an offer.
  const offers = ltr.filter((l) => l.price).map((l) => `Nikko's offer, ${l.date} (letter ${l.ref}, ${l.terms}, ${$(l.price)}): not a price basis`);
  const ceilMax = std.governing * CFG.ceiling_max_psf, ceilStd = std.governing * CFG.ceiling_standard_psf;
  const openLo = std.governing * CFG.opening_offer_low_psf, openHi = std.governing * CFG.opening_offer_high_psf;
  const openingLine = `Opening offer: ${$(openLo)}\u2013${$(openHi)} (lawful BSF \u00d7 $${CFG.opening_offer_low_psf}\u2013$${CFG.opening_offer_high_psf}); offers start here and negotiate up toward the ceiling`;
  const openingShort = `opening offer ${$(openLo)}\u2013${$(openHi)} ($${CFG.opening_offer_low_psf}\u2013$${CFG.opening_offer_high_psf}/BSF)`;
  // THE LADDER (Nikko, Dec 22, 2026): ask and its $/BSF on the lawful BSF; the ceiling at $125 absolute / $120 standard in $/BSF and dollars; the $100 and $80/BSF
  // improvement rungs in dollars with the % below the ask; the units on the same presentation with their basis (ZR §23-52). Same BSF as the ceiling; changes no figure.
  const r100 = std.governing * 100, r80 = std.governing * 80;
  const RUNGS = [110, 100, 90, 80];   // the ladder in $10 steps below the $120 standard ceiling (Nikko, Dec 22, 2026)
  const RUNG_NOTE = { 110: "", 100: ` (top of the $${CFG.opening_offer_low_psf}\u2013$${CFG.opening_offer_high_psf} opening band)`, 90: ` (within the $${CFG.opening_offer_low_psf}\u2013$${CFG.opening_offer_high_psf} opening band)`, 80: ` (bottom of the $${CFG.opening_offer_low_psf}\u2013$${CFG.opening_offer_high_psf} opening band)` };
  const ladderLines = (mk) => {
    // a rung under the ask is a discount (% below ask); a rung at or above the ask is headroom, never a discount; off-market: no discount figure
    const pct = (v) => !mk ? "no ask, no discount figure (off-market)" : v < mk.v ? `${((mk.v - v) / mk.v * 100).toFixed(1)}% below ask` : `${$(v - mk.v)} headroom above ask (the ask is already at or under this rung)`;
    const R = (v) => Math.round(v);
    return [mk ? `Ladder · ask: ${$(mk.v)} = ${$(mk.v / std.governing, 2)}/BSF on ${Math.round(std.governing).toLocaleString("en-US")} lawful BSF` : `Ladder · ask: none (off-market, no price input); every rung prints in dollars, no discount figure`,
      `Ladder · ceiling, our maximum (not an opening offer): ${$(ceilMax)} at $${CFG.ceiling_max_psf}/BSF absolute, ${pct(R(ceilMax))}; ${$(ceilStd)} at $${CFG.ceiling_standard_psf}/BSF standard, ${pct(R(ceilStd))}`,
      ...RUNGS.map((k) => `Ladder · rung $${k}/BSF${RUNG_NOTE[k]}: ${$(std.governing * k)}, ${pct(R(std.governing * k))}`),
      `Ladder · units: ${u680(std)} lawful as-of-right units (standard-tier BSF ${Math.round(std.governing).toLocaleString("en-US")} / 680 per ZR §23-52, a fraction of 0.75 or more rounding up)`];
  };
  const claims = lst.map((l) => (l.notes || "").match(/broker states ([^,;]+)/i)).filter(Boolean).map((m) => m[1]);
  const market = prices.find((p) => p.kind === "broker-confirmed") || prices.find((p) => p.kind === "ask") || null;
  // with no market price the economics are shown AT the $125 ceiling (max): a max-payable test, not a price, not an offer and not a verdict
  const basis = market || { kind: "NO ACTUAL PRICE (economics at the $125/BSF ceiling (max), a max-payable test)", v: ceilMax, src: `governing BSF x $${CFG.ceiling_max_psf}`, cap: true };
  // a broker-confirmed price (price_updates.csv) is the record: it retires the listing ask to a superseded note (Muse Job 12, 2a)
  const confirmed = prices.find((p) => p.kind === "broker-confirmed");
  const superseded = confirmed ? prices.filter((p) => p.kind === "ask" && p.v !== confirmed.v) : [];
  const live = prices.filter((p) => !superseded.includes(p));
  const distinct = [...new Set(live.map((p) => p.v))];
  const psf = (v) => std.governing ? v / std.governing : null;
  const appr = approvedFor(bbls);
  const screen = (v) => { const x = psf(v); return x == null ? "n/a" : x <= CFG.ceiling_max_psf ? "OFFERABLE" : x <= CFG.screen_track_psf ? "IN-SCREEN" : "OVER-SCREEN"; };
  const tierLine = `Two lines: screen / track at $${CFG.screen_track_psf}/BSF; ceilings at $${CFG.ceiling_standard_psf}/BSF standard, never above $${CFG.ceiling_max_psf}/BSF: the most payable, not offers. Ceiling (max): ${Math.round(std.governing).toLocaleString()} lawful BSF x $${CFG.ceiling_max_psf} = ${$(ceilMax)}, with the standard ceiling ${$(ceilStd)} (x $${CFG.ceiling_standard_psf}) alongside. ${openingLine}`
    + (appr ? `. Approvals on record (a fact, not a price tier): ${bbls.map((b) => APPROVED.get(String(b)).source).join("; ")}` : "");
  blocks.push(["4. Price basis", [
    ...live.map((p) => `${p.kind} (${p.kind === "ask" || p.kind === "broker-confirmed" ? "active" : "recorded"}): ${$(p.v)} = ${$(psf(p.v), 2)}/BSF at ask → ${screen(p.v)} (${p.src})`),
    ...superseded.map((p) => `Superseded: ${p.kind} ${$(p.v)} (${p.src}), retired by the broker-confirmed figure; not a live price and not in the economics`),
    ...(market ? [] : [`NO ACTUAL PRICE (off-market): no ask, broker-confirmed figure or recorded sale in hand; no band and no verdict until one exists`]),
    tierLine,
    ...(std.governing ? ladderLines(market) : []),
    ...offers,
    ...(distinct.length > 1 ? [`CONFLICT: the record carries ${distinct.length} prices (${distinct.map((v) => $(v)).join(" vs ")}); no pick made`] : []),
    ...(claims.length ? claims.map((c) => `Broker claim (not an input): ${c}`) : []),
    market ? `Basis used for the economics: ${basis.kind} ${$(basis.v)}` : `Economics below are run at the $${CFG.ceiling_max_psf}/BSF ceiling (max) (${$(ceilMax)}), a max-payable test of what the site can carry; not a price and not an offer (opening offer ${$(openLo)}\u2013${$(openHi)})`,
  ]]);
  Object.assign(row, market ? { price_basis: basis.kind, price: basis.v, price_per_bsf: psf(basis.v) == null ? "" : +psf(basis.v).toFixed(2), screen: screen(basis.v), ceiling_125: Math.round(ceilMax), ceiling_120: Math.round(ceilStd), rung_110: Math.round(std.governing * 110), rung_100: Math.round(r100), rung_90: Math.round(std.governing * 90), rung_80: Math.round(r80), opening_low: Math.round(openLo), opening_high: Math.round(openHi), market: "ACTIVE", price_conflict: distinct.length > 1 ? "Y" : "" }
    : { price_basis: "NO ACTUAL PRICE", price: "", price_per_bsf: "", screen: "NO ACTUAL PRICE (ceiling and opening-offer math only)", ceiling_125: Math.round(ceilMax), ceiling_120: Math.round(ceilStd), rung_110: Math.round(std.governing * 110), rung_100: Math.round(r100), rung_90: Math.round(std.governing * 90), rung_80: Math.round(r80), opening_low: Math.round(openLo), opening_high: Math.round(openHi), market: "OFF-MARKET", offer_reference: offers.join("; "), price_conflict: distinct.length > 1 ? "Y" : "" });

  // 5-6. Economics + ladder (Dec 4 planning-band conventions, per unit, deal-specific) ------------------
  const bsf = std.governing, land = basis.v;
  if (!bsf) {
    blocks.push(["5. Economics", [MISSING("economics", "no residential buildable floor area")]]);
    return finish({ key, bbls, kind: "no-residential", blocks, row: { ...row, state: "NO RESIDENTIAL" } });
  }
  const di = dealInputs.get(key) || dealInputs.get(bbls[0]) || {};
  const zip = di.zip || P[0]?.ZipCode || "";
  const RC = CFG.brief_rent_case;
  const lr = (N, shares) => { const raw = shares.map(([b, f]) => [b, N * f]); const out = raw.map(([b, x]) => [b, Math.floor(x)]);
    let left = N - out.reduce((t, [, n]) => t + n, 0); raw.map(([, x], i) => [x - Math.floor(x), i]).sort((a, b) => b[0] - a[0]).slice(0, left).forEach(([, i]) => out[i][1]++); return out.filter(([, n]) => n > 0); };
  const mixFromDeal = parseMix(di.mix).length > 0;
  const mix = mixFromDeal ? parseMix(di.mix) : u680(std) > 0 ? lr(u680(std), RC.default_mix) : [];
  const units = mix.reduce((t, [, n]) => t + n, 0);
  const fhepsOn = di.cityfheps_bump ? /^y|true/i.test(di.cityfheps_bump) : !!RC.cityfheps_bump;
  const admin = di.administrator || RC.administrator;
  const affTable = di.affordable_table || RC.affordable_table, affBand = di.affordable_ami_band || RC.affordable_ami_band;
  const need = [];
  if (!mix.length) need.push("bedroom mix (required deal_inputs.csv field, e.g. 0BR:2;1BR:5;2BR:4)");
  if (!admin) need.push("voucher administrator (CityFHEPS / NYCHA / HPD) in deal_inputs.csv or brief_config.json brief_rent_case");
  if (!affTable || !affBand) need.push("program table and AMI band for the stacked 25% affordable leg");
  const mktLines = [], affLines = []; let mkt = 0, affRent = 0, marketCapped = false; const marketMissing = []; const mktBR = new Map();
  if (mix.length && admin) for (const [br, n] of mix) { const v = voucher(admin, br, zip);
    if (v.missing) { need.push(v.missing); continue; }
    const m0 = mcFor(zip, br), m = m0 && !m0.missing ? m0 : null;
    const capped = m && m.rent < v.rent, use = capped ? m.rent : v.rent;
    mkt += n * use; mktBR.set(br, use); if (capped) marketCapped = true; if (!m) marketMissing.push(br);
    const src = m ? m.source.replace(/\s*INVERTED-FLAGGED\s*/i, " ").trim() : "";
    mktLines.push(`${n} x ${br} at ${$(use)}/mo${capped ? " MARKET-CAPPED" : ""}: payment standard ${$(v.rent)} (${v.table}, ${v.granularity}, effective ${v.effective}) · market check ${m ? `${$(m.rent)} (median asking, ${m.comp_count} comps, ZIP ${zip}${m.neighborhood ? " " + m.neighborhood : ""}, ${src}, pulled ${m.pull_date})${m.inverted ? " INVERTED-FLAGGED (median above the next-larger bedroom count; a real supply skew per Muse 2026-12-06, not a data error)" : ""} · gap ${$(m.rent - v.rent)}` : MISSING("market check", m0 ? `ZIP ${zip} ${br} cell is flagged MISSING in bounty/inbox/market_rents.csv until a fuller pull supports it; this line rests on the payment standard alone` : `no sourced comp pull for ZIP ${zip} ${br} in bounty/inbox/market_rents.csv; this line rests on the payment standard alone`)}`); }
  if (mix.length && affTable && affBand) for (const [br, n] of mix) { const v = amiRent(affTable, affBand, br);
    if (v.missing) need.push(v.missing); else { affRent += n * v.rent; affLines.push(`${n} x ${br} at ${$(v.rent)}/mo: ${v.table} ${affBand}, ${v.granularity}, effective ${v.effective}`); } }
  const refStd = zip ? ["CityFHEPS", "NYCHA", "HPD"].map((a) => `${a} at ZIP ${zip}: ${["0BR", "1BR", "2BR", "3BR"].map((br) => { const v = voucher(a, br, zip); return `${br} ${v.missing ? "MISSING" : $(v.rent)}`; }).join(" · ")} (${a === "HPD" ? voucher("HPD", "1BR", zip).granularity + "; HPD schedule last published 2024-01-01" : voucher(a, "1BR", zip).granularity}, eff. ${voucher(a, "1BR", zip).effective})`) : [];
  // Job 10 Part 2: environmental flags (E-designation in the snapshot; spills / BCP not yet in the snapshot) ----------
  const eRows = bbls.map((b, i) => ({ b, e: ctxs[i].e_designation || P[i].EDesigNum || "" })).filter((x) => x.e);
  const eDesc = eRows.map((x) => `${x.b}: ${x.e}${EDES.get(x.b) ? " (" + EDES.get(x.b) + ")" : ""}`);
  const envLow = num(di.env_cost_low) || COST.remediation_cost_range.low, envHigh = num(di.env_cost_high) || COST.remediation_cost_range.high;
  const envNikko = !!(num(di.env_cost_high) || COST.remediation_cost_range.high);
  const envLines = eRows.length ? [
    `Environmental flag: (E) designation ${eDesc.join("; ")} (DCP (E) Designations, snapshot ${String(M.e_designations?.extracted_utc || "").slice(0, 10)})`,
    `OER review fees (official, ${COST.oer_e_fees.source.split(",")[0]}): $${COST.oer_e_fees.notice_to_proceed_and_satisfaction_per_phase.toLocaleString()} per phase of review (Notice to Proceed / Notice of Satisfaction); $${COST.oer_e_fees.additional_review_after_ntp} per added review. Review fees, not remediation.`,
    envNikko ? `Remediation range (Nikko's figure): low ${$(envLow)} / high ${$(envHigh)}; the economics below run at the HIGH end.`
             : MISSING("remediation cost range", "no official source publishes one; under Nikko's doctrine it is his figure (deal_inputs.csv env_cost_low / env_cost_high, or cost_params.json). The break-even EXCLUDES remediation"),
  ] : [];
  const decHits = DECR ? bbls.flatMap((b) => DECR.get(b) || []) : null;
  const decTxt = (r) => Object.entries(r).filter(([k, v]) => v && /program|site_?name|class|facility/i.test(k)).map(([k, v]) => `${k} ${v}`).join(", ");
  const spillHits = DECS ? bbls.flatMap((b) => DECS.get(b) || []) : null;
  const spillTxt = DECS == null ? "spill read not done: the NYS DEC Spill Incidents snapshot step is added; the dataset has not landed yet"
    : !spillHits.length ? `no NYS DEC spill incident resolved to this lot (Spill Incidents, snapshot ${String(M.dec_spills?.extracted_utc || "").slice(0, 10)}; addresses that do not resolve exactly are not matched)`
    : `NYS DEC spill incidents on this lot: ${spillHits.length} (${spillHits.filter((r) => !r.close_date).length} with no close date) · ${spillHits.slice().sort((a, b) => String(b.spill_date).localeCompare(String(a.spill_date))).slice(0, 4).map((r) => `#${r.spill_number} ${String(r.spill_date).slice(0, 10)} ${r.material_name || "material n/a"}${r.close_date ? ", closed " + String(r.close_date).slice(0, 10) : ", OPEN"}`).join("; ")} (Spill Incidents, snapshot ${String(M.dec_spills?.extracted_utc || "").slice(0, 10)}) · flag only: no cost attached (Nikko's field or diligence)`;
  const spillNote = DECR == null ? "DEC remediation-site (incl. Brownfield Cleanup Program) flag: read not done (the snapshot step is added; the dataset has not landed yet) · " + spillTxt
    : decHits.length ? `DEC remediation site on this lot: ${decHits.map(decTxt).join(" | ")} (NYS DEC Environmental Remediation Sites, snapshot ${String(M.dec_remediation?.extracted_utc || "").slice(0, 10)}); BCP credit amounts are site-specific and read as MISSING · ${spillTxt}`
    : `No DEC remediation site (Superfund / BCP / ERP / VCP) resolved to this lot (NYS DEC data, snapshot ${String(M.dec_remediation?.extracted_utc || "").slice(0, 10)}) · ${spillTxt}`;
  const nikkoPark = num(di.parking_cost_per_space) || null;
  const parkCost = parkFit && parkFit.short > 0 && nikkoPark ? parkFit.short * nikkoPark : 0;
  const extraUses = parkCost + (eRows.length && envNikko ? envHigh : 0);
  const D = { bsf, units, mkt, aff: affRent, price: land, fheps: fhepsOn, extraUses };
  let rbe = null, headline = "NOT MODELED", r200 = null, modeled = false;
  let stressFragile = false, stressLines = [], subsidyR = null;
  const qual = () => [parkFit && parkFit.short > 0 ? (parkCost ? `includes parking at Nikko's ${$(nikkoPark)}/space (${parkFit.short} spaces)` : `break-even excludes parking: ${parkFit.req} required, ${parkFit.fit} fit at grade`) : "",
    eRows.length ? (envNikko ? `includes (E) remediation at the high end ${$(envHigh)} (Nikko's figure; low ${$(envLow)})` : "break-even excludes (E) remediation: no remediation figure (Nikko's to set)") : "",
    marketCapped ? "market leg MARKET-CAPPED on at least one bedroom type" : marketMissing.length ? "market leg rests on the payment standard alone (no sourced market comp pull for this ZIP)" : ""].filter(Boolean);
  const mixLine = mix.length ? `Bedroom mix used: ${mix.map(([b, n]) => `${n} x ${b}`).join(", ")} = ${units} units (${mixFromDeal ? `deal_inputs.csv${di.source ? ", " + di.source : ""}` : `default: Level 2 test-fit mix 20% studio / 50% 1BR / 30% 2BR on the ${u680(std)}-unit lawful max (ZR §23-52), largest-remainder rounding`}). Two counts (Nikko, Dec 17): lawful max ${u680(std)} units (${UNIT_CITE}); modeled design count ${units} (${mixFromDeal ? "design assumption from deal_inputs.csv" : "no site model on file: the default mix is sized to the lawful max"}); the underwriting runs on the modeled count.` : MISSING("bedroom mix", "no deal_inputs.csv row with a mix for this site");
  if (need.length) {
    blocks.push(["5. Economics at the planning band", [...need.map((n) => MISSING("rent input", n)), ...(mix.length ? [mixLine] : []),
      ...(refStd.length ? ["Sourced voucher payment standards at this ZIP (reference, not yet applied):", ...refStd] : [MISSING("ZIP", "no ZIP on the lot record")]),
      `Program reference: ${u680(std)} units lawful max (§23-52), ${u795(std)} design scenario @795`]]);
    blocks.push(["6. Cost ladder and break-evens", [MISSING("ladder and break-evens", "rent inputs missing (see block 5)")]]);
    blocks.push(["7. Routes", [MISSING("SUBSIDY route", "rent inputs missing"), MISSING("FINANCING route", "rent inputs missing"), MISSING("RECYCLE route", "rent inputs missing")]]);
  } else {
    modeled = true;
    const runs = CFG.hard_cost_run_psf.map((h) => proforma({ ...D, hard: h })); r200 = runs[0]; Object.assign(row, { cash_in_200: Math.round(r200.cashIn), trapped_200: Math.round(r200.trapped), cash_out_200: Math.round(r200.cashOutAtRefi) });
    rbe = recycleBreakeven(D); const vbe = valueBreakeven(D);
    const floor = CFG.build_floor_psf, below = rbe == null || rbe < floor;
    const steps = [...new Set([...CFG.ladder_psf, ...(!below && rbe < CFG.ladder_psf.at(-1) ? [Math.round(rbe * 100) / 100] : [])])].sort((x, y) => x - y);
    const pf = (r) => `cash in ${$(r.cashIn)} · cash out at refi ${$(r.cashOutAtRefi)} · ${r.trapped > 0 ? `traps ${$(r.trapped)}` : `clears by ${$(-r.trapped)}`} · yield on cost ${(r.yieldOnCost * 100).toFixed(2)}% · ${r.verdict}`;
    headline = below ? "BELOW BUILD FLOOR" : rbe >= CFG.strong_recycle_breakeven_psf ? "STRONG" : "WORKING";
    const SB = COST.stress, pr = CFG.refi.perm_rate, xc = CFG.exit_cap;
    const cases = [["base", {}], ["(a) perm +100bps", { perm_rate: pr + SB.perm_rate_bump }], ["(b) exit cap +50bps", { exit_cap: xc + SB.exit_cap_bump }], ["(c) both", { perm_rate: pr + SB.perm_rate_bump, exit_cap: xc + SB.exit_cap_bump }]];
    const st_ = cases.map(([n, x]) => ({ n, conv: recycleBreakeven({ ...D, stress: x }) }));
    const fmt = (v) => v == null ? "none" : $(v, 2);
    const breaks = st_.slice(1).filter((x) => x.conv == null || x.conv < floor).map((x) => x.n);
    stressFragile = !below && (st_[3].conv == null || st_[3].conv < floor);
    stressLines = [`Stress band (governing refi, bank rule): ${st_.map((x) => `${x.n} ${fmt(x.conv)}`).join(" · ")}${breaks.length ? ` · BREAKS the $${floor} floor under ${breaks.join(", ")}` : ` · no stress breaks the $${floor} floor`}.`];
    Object.assign(row, { be_stress_cap: st_[2].conv == null ? "" : +st_[2].conv.toFixed(2), be_stress_both: st_[3].conv == null ? "" : +st_[3].conv.toFixed(2), be_stress_perm: st_[1].conv == null ? "" : +st_[1].conv.toFixed(2), refi_binding: proforma({ ...D, hard: CFG.build_floor_psf }).refiBinding, stress_fragile: stressFragile ? "Y" : "" });
    blocks.push(["5. Economics at the planning band", [mixLine,
      `Market leg (voucher case, administrator ${admin}): ${$(mkt)}/mo across ${units} units`, ...mktLines,
      `Affordable leg (stacked case, ${CFG.stacked.affordable_share * 100}% of units): ${affTable} ${affBand}`, ...affLines,
      `NOI base ${$(runs[0].base)} (every unit at the voucher standard, taxes ${$(CFG.taxes_per_unit_base)}/unit) · stacked ${$(runs[0].stacked)} (25% affordable leg, RUBS ${$(CFG.stacked.rubs_per_unit_year)}/unit/yr, ${fhepsOn ? `CityFHEPS +${$(CFG.stacked.cityfheps_bump_month)}/mo on ${CFG.stacked.cityfheps_share * 100}% of units` : "CityFHEPS +$300 add-on OFF (market leg is already a payment standard)"}, taxes ${$(CFG.taxes_per_unit_stacked)}/unit) · value base ${$(runs[0].valueBase)} / stacked ${$(runs[0].valueStacked)} at ${(CFG.exit_cap * 100).toFixed(2)}%`,
      `Refinance (bank rule): 70% of stacked value ${$(runs[0].ltvRefi)} · 1.20x DSCR perm at ${(CFG.refi.perm_rate * 100).toFixed(2)}% / ${CFG.refi.amort_years} yr ${$(runs[0].dscrLoan)} · governing ${$(runs[0].refi)} (binds: ${runs[0].refiBinding})`,
      ...runs.map((r) => `At ${$(r.hard)}/SF hard: total uses ${$(r.uses)} (hard ${$(r.hardCost)}, soft ${$(r.soft)}, carry ${$(r.carry)}, closing ${$(r.closing)}, financing ${$(r.financing)}) · construction loan ${$(r.loan)} (${r.binding}) · refi ${$(r.refi)} (${r.refiBinding}) · ${pf(r)}`),
    ]]);
    blocks.push(["6. Cost ladder and break-evens", [
      below ? `RECYCLE BREAK-EVEN: ${rbe == null ? "none (traps cash even at $0/SF)" : $(rbe, 2) + "/SF"}, below the $${floor} build floor.`
            : `RECYCLE BREAK-EVEN: this deal works up to ${$(rbe, 2)} per SF hard cost (trapped cash = $0).`,
      `Value break-even: ${vbe == null ? "n/a" : $(vbe, 2) + " per SF"} (yield on cost = ${(CFG.exit_cap * 100).toFixed(2)}% exit cap).`,
      `Verdict: ${headline}${qual().length ? ` (${qual().join("; ")})` : ""}. The two-lines band (${screen(basis.v)}) is separate.`,
      ...stressLines,
      ...steps.map((h) => `${$(h, h % 1 ? 2 : 0)}/SF${!below && Math.abs(h - rbe) < 0.01 ? " (break-even)" : ""}: ${pf(proforma({ ...D, hard: h }))}`),
    ]]);
    const r2 = CFG.hard_cost_run_psf.map((h) => [h, route2Max(D, h)]);
    const r2s = CFG.hard_cost_run_psf.map((h) => [h, route2Max({ ...D, stress: { perm_rate: CFG.refi.perm_rate + COST.stress.perm_rate_bump } }, h)]);
    blocks.push(["7. Routes", [
      ...(() => { const R = subsidyRoute({ bsfStd: std.governing, bsfAff: aff.governing, mixStd: mix, mktBR, price: land,
          inMIH: lots.some((l) => l.mih.inMIH), mihOptions: [...new Set(lots.flatMap((l) => String(l.mih.options || "").split(/,\s*/).filter(Boolean)))] });
        subsidyR = R; Object.assign(row, { subsidy_verdict: R.verdict.split(":")[0], subsidy_best: R.best ? R.best.name : "", subsidy_best_be: R.best?.be == null ? "" : +R.best.be.toFixed(2) });
        const I = inventoryLines({ dec: decHits == null ? null : decHits.map(decTxt), decDate: String(M.dec_remediation?.extracted_utc || "").slice(0, 10), units, unitsAff: lawfulUnits(aff.governing), inMIH: lots.some((l) => l.mih.inMIH), landmark: P.some((p) => p.Landmark || p.HistDist), conversion: false, D });
        Object.assign(row, { fha_beats_bank_trapped_at_rate: I.fha.rate == null ? "" : +(I.fha.rate * 100).toFixed(2), fha_beats_bank_cashin_at_rate: I.fha.cashInRate == null ? "" : +(I.fha.cashInRate * 100).toFixed(2) });
        const qctdda = QD ? (bbls.map((k) => QD.get(k)).find(Boolean) || null) : null;
        const U = updateLines({ qctdda, price: land, mixAff: scaleMix(mix, lawfulUnits(aff.governing)), bsfAff: aff.governing, bsfStd: std.governing, unitsStd: units }, R);
        const DS = datedSheetLines({ qctdda, price: land, mixAff: scaleMix(mix, lawfulUnits(aff.governing)), mixStd: scaleMix(mix, units), bsfAff: aff.governing, bsfStd: std.governing }, R);
        const hafBest = R.stacks.filter((s) => s.haf && s.haf.be != null).sort((a, b) => b.haf.be - a.haf.be)[0];
        Object.assign(row, { haf_best: hafBest ? hafBest.name : "", haf_best_be: hafBest ? +hafBest.haf.be.toFixed(2) : "", nine_be: R.nine?.be == null ? "" : +R.nine.be.toFixed(2), nine_be_ahp: R.nine?.beA == null ? "" : +R.nine.beA.toFixed(2), nine_need_200: R.nine ? Math.round(R.nine.need) : "", nine_capacity_200: R.nine ? Math.round(R.nine.cap) : "", four_be: R.four?.be == null ? "" : +R.four.be.toFixed(2), four_be_5875: R.four?.beLo == null ? "" : +R.four.beLo.toFixed(2), four_beats_best: R.four ? (R.four.small ? "UNDER_50_UNITS" : (R.four.beats ? "Y" : "N") + (R.four.elig === "case-by-case" ? "_CASE_BY_CASE" : "")) : "", four_gap_200: R.four ? Math.round(R.four.gap) : "", ncf_ella_be: R.dated?.ELLA?.be == null ? "" : +R.dated.ELLA.be.toFixed(2), ncf_mixed_be: R.dated?.MIXED?.be == null ? "" : +R.dated.MIXED.be.toFixed(2), ncf_path: R.dated?.ELLA?.path ?? "", ncf_ella_be_pw: R.dated?.ELLA?.beP == null ? "" : +R.dated.ELLA.beP.toFixed(2), four_be_pw: R.four?.bePW == null ? "" : +R.four.bePW.toFixed(2), ncp_ref_cash_in_200: R.dated?.ncp ? Math.round(R.dated.ncp.cashIn) : "" });
        return [...subsidyLines(R), ...I.lines, "JOB 11 UPDATE (Muse sweep 2026-12-06)", ...U, "NCF TABLE 2 ROUTES AND DATED SHEETS (audit 2026-12-07)", ...DS]; })(),
      `FINANCING: max viable price ${r2.map(([h, x]) => `${x.price == null ? "none" : $(x.price)} at ${$(h)}/SF (binds: ${x.binds})`).join("; ")} → ${r2.some(([, x]) => x.price != null && x.price >= land) ? "carries at the current price basis" : "does not carry at the current price basis"}`,
      `FINANCING at perm +100bps: ${r2s.map(([h, x]) => `${x.price == null ? "none" : $(x.price)} at ${$(h)}/SF (binds: ${x.binds})`).join("; ")}`,
      `RECYCLE: ${below ? "recycle does not clear at any buildable cost" : `clears up to ${$(rbe, 2)}/SF (no unit-count floor when the recycle test passes)`}${stressFragile ? " · STRESS-FRAGILE: the combined stress breaks the $" + CFG.build_floor_psf + " floor" : ""}${qual().length ? ` · ${qual().join("; ")}` : ""}`,
    ]]);
    Object.assign(row, { zip, administrator: admin, mix: mix.map(([b, n]) => `${b}:${n}`).join(";"), units_econ: units, rent_mkt_month: mkt, rent_aff_month: affRent,
      recycle_breakeven_psf: rbe == null ? "" : +rbe.toFixed(2), value_breakeven_psf: vbe == null ? "" : +vbe.toFixed(2), ladder_verdict: headline,
      route2_200: r2[0][1].price ?? "", route2_225: r2[1][1].price ?? "" });
  }
  const rent = modeled ? mkt : null;

  // 8. Lane (route and geography first, then size; signed off by Nikko 2026-12-06) ------------------------------
  const u = u795(std);
  const oversized = r200 && r200.loan > CFG.lanes.oversized_loan_flag;
  const lane = u >= 100 ? ["JOHN", `${u} planning units (100+)`]
    : ["SOLO", `${u} planning units, market-rate / light-affordable bank or private loan` + (u >= 40 ? "; MICHAEL instead if Nikko takes a deep-subsidy (B2) route in the Bronx: priced in section 7 as the NCF / 4% / 9% scenarios, outside this verdict" : "")];
  blocks.push(["8. Lane", [`${lane[0]}: ${lane[1]}`, ...(oversized ? [`Flag: construction loan ${$(r200.loan)} is over the $${(CFG.lanes.oversized_loan_flag / 1e6).toFixed(0)}M oversized proxy (JOHN may take it)`] : []), "Lane rule: route and geography first, then size (signed off by Nikko 2026-12-06)."]]);
  Object.assign(row, { lane: lane[0] });

  // 9. Blockers and unknowns ----------------------------------------------------------------
  const dil = ltr.find((l) => l.diligence)?.diligence;
  const bl = [];
  for (let i = 0; i < lots.length; i++) {
    const l = lots[i], c = ctxs[i], p = P[i];
    bl.push(`Flood ${l.bbl}: zone ${c.flood_zone || "outside mapped zones"}${c.flood_sfha_on_lot === "Y" ? " (SFHA touches the lot)" : ""} · FIRM panel ${c.firm_panel || MISSING("panel", "no panel polygon")} eff. ${c.firm_panel_effective || "?"}${c.pfirm15 === "Y" ? " · inside the 2015 preliminary FIRM floodplain" : ""}`);
    if (l.edesig) bl.push(`(E) designation ${l.edesig}: hazmat / noise / air testing before permits${dil ? ` (covered by the ${dil}-day diligence period in the letter terms)` : ""}`);
    if (p.Landmark || p.HistDist) bl.push(`Landmark / historic: ${[p.Landmark, p.HistDist].filter(Boolean).join(" · ")} (LPC review)`);
    if (num(p.UnitsRes) > 0) bl.push(`Tenancy ${l.bbl}: ${num(p.UnitsRes)} existing residential unit(s); occupancy, rent regulation and buyout cost ${MISSING("tenancy facts", "not in public data; confirm in diligence")}`);
    const devDob = (dobByBBL.get(l.bbl) || []).filter((r) => /NB|New Building|Foundation|Full Demolition|DM/.test(r.job_type || r.work_type || "") && (r.filing_date || r.pre__filing_date || "") >= "2024");
    if (devDob.length) bl.push(`Seller self-developing? ${devDob.length} recent DOB development filing(s): ${devDob.slice(0, 2).map((r) => `${(r.filing_date || r.pre__filing_date || "").slice(0, 10)} ${r.job_type || r.work_type}`).join("; ")}`);
    if (l.special.length) bl.push(`Special district ${l.special.join(", ")}: read the chapter; the engine models §141-22 / §141-25 (J) only`);
  }
  if (/do_not_send/i.test(ltr.map((l) => l.state).join(" "))) bl.push(`Letter marked DO NOT SEND: ${ltr.find((l) => /do_not_send/i.test(l.state)).raw.split(";").slice(-1)[0].trim()}`);
  if (church) bl.push(`Church class ${church.state}: ${church.note}`);
  if (st.some((s) => s.status === "CONFLICTED")) bl.push(`STATUS CONFLICTED: ${st.find((s) => s.status === "CONFLICTED").evidence}`);
  const availability = lst.length ? `Availability: listed (${lst.map((l) => `${l.source} ${l.date}`).join("; ")}); availability unconfirmed — broker confirmation queued for Nikko's approval`
    : `Availability: not listed; off-market (owner-letter route); availability unconfirmed`;
  bl.push(availability);
  if (row.units_econ >= 100) bl.unshift(`485-x at ${row.units_econ} units (100+): the construction wage requirement applies and is NOT priced in the hard cost; the stacked case's $500/unit tax assumes the exemption is taken (subsidy model, Job 9).`);
  if (parkFit && parkFit.short > 0) bl.unshift(parkCost ? `Parking: ${parkFit.short} spaces priced at Nikko's ${$(nikkoPark)}/space = ${$(parkCost)} in uses.` : `Parking binds: ${parkFit.req} required, ${parkFit.fit} fit at grade, shortfall ${parkFit.short} (${sf(parkFit.cellarSF)} of parking area, block 2). Not priced: the cost is Nikko's figure (deal_inputs.csv parking_cost_per_space).`);
  bl.push(...envLines, spillNote);
  blocks.push(["9. Blockers and unknowns", bl]);

  // Unit-count basis on every subsidy line (Muse Job 12, 2b): each "N units" a line multiplies is tagged with the tier and divisor that produced it
  { const R7 = blocks.find(([h]) => h === "7. Routes");
    if (R7) { const uS = u680(std), uA = u680(aff), lab = new Map();
      lab.set(uA, `qualifying affordable tier, ${aff.governing.toLocaleString()} SF / 680 per ZR §23-52, a fraction of 0.75 or more rounding up`);
      lab.set(uS, `standard tier, ${std.governing.toLocaleString()} SF / 680 per ZR §23-52, a fraction of 0.75 or more rounding up${typeof units === "number" && units === uS ? " (also the bedroom mix in block 5)" : ""}`);
      if (typeof units === "number" && !lab.has(units)) lab.set(units, `bedroom mix used for the economics (block 5)`);
      { const p = Math.max(25, Math.floor(0.25 * uA)); if (!lab.has(p)) lab.set(p, `PBV cap: greater of 25 units or 25% of the ${uA}-unit affordable tier`); }
      if (!lab.has(99)) lab.set(99, `built-to-99 variant: floor area scaled down at the same unit size`);
      const RULE = /((?<!built )to|under|over|of|minimum|min\.?|greater of|first|than|and|or|-)\s*$/i;
      R7[1] = R7[1].map((l) => { if (/\[unit basis:/.test(l)) return l;
        const hits = [...l.matchAll(/(\d[\d,]*)\s+units?\b/g)].filter((m) => !RULE.test(l.slice(Math.max(0, m.index - 14), m.index)) && !/\d+\+|-unit|units? or \d+%/.test(l.slice(m.index, m.index + m[0].length + 8))).map((m) => +m[1].replace(/,/g, "")).filter((n) => lab.has(n));
        const uniq = [...new Set(hits)];
        return uniq.length ? `${l} [unit basis: ${uniq.map((n) => `${n} = ${lab.get(n)}`).join("; ")}]` : l; }); } }

  // 10. Recommendation -----------------------------------------------------------------------
  const conflicted = st.some((s) => s.status === "CONFLICTED") || distinct.length > 1;
  const sold = st.some((s) => /UNDER CONTRACT/i.test(s.status));
  const walk = rent == null ? null : Math.min(ceilMax, priceAtRecycle(D, CFG.working_recycle_breakeven_psf));
  const settle = rent == null ? null : Math.min(walk, priceAtRecycle(D, CFG.strong_recycle_breakeven_psf));
  const open = settle == null ? null : 0.85 * settle;
  const terms = (v) => v <= CFG.cash_terms_max_price ? "cash" : "financed";
  let rec, recWord;
  if (sold) { recWord = "CLOSED-OR-STALE"; rec = `Under contract per the ledger: not available.`; }
  else if (!market) { recWord = "NO ACTUAL PRICE"; rec = `Off-market: no ask, broker-confirmed figure or recorded sale is in hand, so there is no verdict (Nikko, Dec 13). Ceiling (max) ${$(ceilMax)} at $${CFG.ceiling_max_psf}/BSF, standard ceiling ${$(ceilStd)}; ${openingShort}.${offers.length ? ` Reference only: ${offers.join("; ")}.` : ""}`; }
  else if (conflicted) { recWord = "UNVERIFIABLE"; rec = `The record conflicts (${st.some((s) => s.status === "CONFLICTED") ? "status" : "price"}); settle it at deed / broker level before deciding.${qual && rent != null && qual().length ? ` Qualifiers: ${qual().join("; ")}.` : ""}`; }
  else if (rent == null) { recWord = "NO RECOMMENDATION"; rec = `The economics need this site's sourced rent inputs (block 5). Screen alone: ${screen(basis.v)} at ${$(psf(basis.v), 2)}/BSF.`; }
  else if (screen(basis.v) !== "OFFERABLE") { recWord = screen(basis.v); rec = `${basis.kind} ${$(basis.v)} (active) is ${$(psf(basis.v), 2)}/BSF at ask: ${recWord === "IN-SCREEN" ? `above the $${CFG.ceiling_max_psf} ceiling (max), inside the $${CFG.screen_track_psf} screen` : `above the $${CFG.screen_track_psf} screen`}; tracked, not dropped. Ceiling (max) ${$(ceilMax)} at $${CFG.ceiling_max_psf}/BSF, standard ceiling ${$(ceilStd)}; ${openingShort}; an ask is a starting point, not a sale price.${headline === "BELOW BUILD FLOOR" ? " Below the build floor at any price." : ""} It recycles up to ${rbe == null ? "no" : $(rbe, 2) + "/SF"} hard cost.${qual().length ? ` Qualifiers: ${qual().join("; ")}.` : ""}`; }
  else if (headline === "BELOW BUILD FLOOR") { recWord = "PASS"; rec = `Passes the screen but is below the build floor. Screens ${screen(basis.v)} at ${$(psf(basis.v), 2)}/BSF but recycle does not clear at any buildable cost (break-even ${rbe == null ? "none" : $(rbe, 2) + "/SF"}, below the $${CFG.build_floor_psf} floor). Pursue only at or under the walk price.${qual().length ? ` Qualifiers: ${qual().join("; ")}.` : ""}`; }
  else { recWord = "PURSUE"; rec = `Screens ${screen(basis.v)} at ${$(psf(basis.v), 2)}/BSF and recycles up to ${$(rbe, 2)}/SF hard (${headline}). Confirm availability before any offer.${row.units_econ >= 100 ? ` 100+ units: the 485-x wage requirement is unpriced.` : ""}${qual().length ? ` Qualifiers: ${qual().join("; ")}.` : ""}${stressFragile ? " STRESS-FRAGILE." : ""}`; }
  const ladderLine = walk == null ? `Offer ladder: ${MISSING("open / settle / walk", "rent inputs missing")}` : walk > 0
    ? `Offer ladder (never above the $${CFG.ceiling_max_psf}/BSF ceiling (max) ${$(ceilMax)}; standard ceiling ${$(ceilStd)}; ${openingShort}; cash terms at or under ${$(CFG.cash_terms_max_price)}, financed above): open ${$(open)} · settle ${$(settle)} (break-even $${CFG.strong_recycle_breakeven_psf}) · walk ${$(walk)} (break-even $${CFG.working_recycle_breakeven_psf})`
    : `Offer ladder: no price recycles at $${CFG.working_recycle_breakeven_psf}/SF hard; walk is $0.`;
  blocks.push(["10. Recommendation", [`${recWord}: ${rec}`, ladderLine, "Nothing here feeds a letter until Muse verifies it against its test."]]);
  Object.assign(row, { state: stateWord || "candidate", recommendation: recWord, open: open == null ? "" : Math.round(open), settle: settle == null ? "" : Math.round(settle), walk: walk == null ? "" : Math.round(walk) });
  return finish({ key, bbls, kind: "full", blocks, row });
}

function acceptanceBanner() {
  try {
    const a = JSON.parse(fs.readFileSync(path.join(OUT, "acceptance.json"), "utf8"));
    return a.pass ? "" : `> NOT DECISION-GRADE: Job 8 acceptance failing (${a.failed.join("; ")}). Read the numbers, do not decide on them.\n\n`;
  } catch { return "> NOT DECISION-GRADE: Job 8 acceptance has not run.\n\n"; }
}

let LIVE = null;
export const DECISION = ["PURSUE", "IN-SCREEN", "OVER-SCREEN", "PASS", "UNVERIFIABLE"];   // decision-stage verdicts (Dec 18: the two-lines bands replace OVER-ASK)
function liveGate(b) {
  if (!DECISION.includes(b.row.recommendation)) return null;
  if (!LIVE) LIVE = makeLiveMap((x) => { try { const l = ZOLA.layers([x])[0] || ""; return l.split(": ").slice(1).join(": ").split("; ").filter((y) => y && y !== "none"); } catch { return null; } });
  const zd = {}, ow = {};
  const owners = String(b.row.deed_owner || "").split(/;\s*/);
  b.bbls.forEach((x, i) => { const r = S.pluto?.get ? S.pluto.get(String(x)) : null; if (r && (r.ZoneDist1 || r.zonedist1)) zd[x] = r.ZoneDist1 || r.zonedist1; if (owners[i]) ow[x] = owners[i]; });
  return LIVE.gate(b.bbls, { zonedist: zd, owner: ow });
}
function finish(b) {
  const g = liveGate(b);
  if (g) { b.blocks.unshift(["0. Live map read (decision gate)", g.lines]); b.row.live_map_read = g.passed ? (g.disagree.length ? `READ; ${g.disagree.length} disagreement(s)` : "READ") : "NOT READ"; }
  else b.row.live_map_read = "";
  const unmodeled = b.kind === "full" && !b.row.ladder_verdict;
  const gateBanner = g && !g.passed ? `> DECISION GATE: live map read required before deciding (${g.missing.join(", ")} not read on ZoLa). The ${b.row.recommendation} verdict is computed from data only.` : "";
  const banner = [acceptanceBanner().trim(), gateBanner].filter(Boolean).join("\n\n") || (unmodeled ? "> NOT DECISION-GRADE: the economics are not modeled for this site (rent inputs MISSING, block 5). Read the numbers, do not decide on them." : "");
  const head = [`# BOUNTY decision brief — ${b.row.address || b.key}`, "", banner, "",
    `Generated ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC · data snapshot: ${SNAP_LINE.join(" · ")}`, "", DATA_AS_OF, "", ""];
  b.md = head.join("\n") + b.blocks.map(([h, lines]) => `## ${h}\n\n` + lines.map((l) => `- ${l}`).join("\n")).join("\n\n") +
    `\n\n## Assumptions (Muse Job 8 completion package, 2026-12-06)\n\n- Rents only from bounty/inbox/rent_schedule.csv at the property's ZIP and finest published granularity; bedroom mix, administrator and affordable band from bounty/inbox/deal_inputs.csv; no estimated or interpolated cell\n- Base case: every unit at the voucher standard; vacancy ${CFG.vacancy * 100}% on all income; opex $${CFG.opex_per_unit}/unit; taxes $${CFG.taxes_per_unit_base}/unit\n- Stacked case: ${CFG.stacked.affordable_share * 100}% of units at the AMI-band limit, the rest at the voucher standard; RUBS $${CFG.stacked.rubs_per_unit_year}/unit/yr; CityFHEPS +$${CFG.stacked.cityfheps_bump_month}/mo add-on OFF in briefs (calibration only); taxes $${CFG.taxes_per_unit_stacked}/unit (485-x)\n- Rent case (Nikko 2026-12-06): HPD Section 8 at the lot's ZIP for the market leg; HPD HOME/LIHTC 60% AMI for the affordable leg; default mix 20% studio / 50% 1BR / 30% 2BR on the legal-max units; HPD's payment-standard schedule was last published 2024-01-01\n- Value = NOI / ${(CFG.exit_cap * 100).toFixed(2)}%; refinance = lesser of ${Math.round(CFG.refi.ltv_of_stacked_value * 100)}% of stacked value and the DSCR-sized perm (bank rule, Muse/Nikko 2026-12-06); perm ${CFG.refi.perm_rate * 100}% / ${CFG.refi.amort_years} yr, ${CFG.refi.dscr.toFixed(2)}x DSCR\n- Construction loan: lesser of ${Math.round(CFG.construction_loan.max_ltv_of_base_value * 100)}% of base value and ${Math.round(CFG.construction_loan.max_ltc_of_total_uses * 100)}% of total uses; ${CFG.construction_loan.rate * 100}% + ${CFG.construction_loan.origination * 100}% origination; interest reserve inside the loan (${Math.round(CFG.construction_loan.avg_drawn * 100)}% average drawn, ${CFG.construction_loan.build_months}-month build)\n- Soft ${Math.round(CFG.soft_pct_of_hard * 100)}% of hard; closing ${Math.round(CFG.closing_pct_of_price * 100)}% of price; carry ${CFG.carry_pct_of_hard * 100}% of hard; ${CFG.gsf_basis}\n- Hard cost floor $${CFG.build_floor_psf}/SF; recycle: trapped cash = total uses - governing refi, clears at <= $0\n- ${CFG.offer_ladder}\n`;
  b.row.generated_utc = new Date().toISOString();
  return b;
}

export function writeBriefs(list) {
  fs.mkdirSync(OUT, { recursive: true });
  const idxP = path.join(OUT, "index.json");
  let idx = {}; try { idx = JSON.parse(fs.readFileSync(idxP, "utf8")); } catch {}
  for (const b of list) { writeAtomic(path.join(OUT, `${b.key.replace(/\+/g, "_")}.md`), b.md); idx[b.key] = b.row; }
  writeAtomic(idxP, JSON.stringify(idx, null, 1));
  const cols = [...new Set(Object.values(idx).flatMap((r) => Object.keys(r)))];
  const enc = (v) => { v = v == null ? "" : String(v); return /[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v; };
  writeAtomic(path.join(OUT, "briefs.csv"), [cols.join(","), ...Object.values(idx).map((r) => cols.map((c) => enc(r[c])).join(","))].join("\n") + "\n");
}

// ---------------------------------------------------------------- CLI
if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const a = process.argv.slice(2);
  let sites = [];
  if (a[0] === "--top") {
    const n = +a[1] || 20;
    const cand = parseCSV(fs.readFileSync(path.join(ROOT, "data", "finder_candidates.csv"), "utf8"));
    sites = cand.slice(0, n).map((c) => c.bbls.split("+"));
  } else sites = a.map((x) => x.split("+"));
  const out = sites.map((s) => brief(s));
  writeBriefs(out);
  for (const b of out) console.log(`${b.key}: ${b.row.state || ""} ${b.row.recommendation || ""} ${b.row.recycle_breakeven_psf ?? ""}`);
}
