// BOUNTY Envelope Engine — Level 0-1 computation (pure functions, no network).
// Runs in the browser (site/envelope.html) and in Node (acceptance tests, zoning.csv write-back).
//
// Model: each lot is a rectangle of its frontage x (lot area / frontage). Floor plates are stacked at a
// 10 ft floor-to-floor; plates below the base height are cut by lot coverage and the rear yard; plates
// above the base also set back from every street wall. Lots are judged AS IF VACANT.
import * as R from "./rules_nyc.js";
import { lawfulUnits, designUnits } from "./units.js";

const round = (x, d = 0) => { const k = 10 ** d; return Math.round(x * k) / k; };

/** Normalize a MapPLUTO / ZoningDistricts district label to the residential district whose rules apply. */
export function residentialDistrict(raw) {
  let z = String(raw || "").toUpperCase().replace(/\s+/g, "").trim();
  if (!z) return { district: null, rule: "no district" };
  const mx = z.match(/^M\d-\d[A-Z]?\/(R\d+[A-Z]?(?:-\d)?)/);              // M1-4/R7A (MX pairing)
  if (mx) return { district: mx[1], rule: `MX pairing ${z}`, cite: R.SRC.mx };
  if (/^M|^C7|^C8/.test(z)) return { district: null, rule: `${z}: residential use not permitted`, cite: "ZR §42-00 / §32-00 use groups" };
  if (/^C/.test(z)) {
    const eq = R.EQUIV[z];
    return eq ? { district: eq, rule: `${z} = ${eq} equivalent`, cite: R.SRC.equiv }
              : { district: null, rule: `${z}: residential equivalent not in table, verify`, cite: R.SRC.equiv };
  }
  if (/^PARK|^BPC/.test(z)) return { district: null, rule: `${z}: not a buildable district` };
  return { district: z, rule: z, cite: R.SRC.far };
}

function farRow(d, wide) {
  const f = R.FAR[d];
  if (!f) return null;
  if (Array.isArray(f)) return f;
  return wide ? f.wide : f.narrow;
}

function heightRow(d, wide, tier, inMIH) {
  const h = R.HEIGHT[d];
  if (!h) return null;
  const row = h.std ? h : (wide ? h.wide : h.narrow);
  if (d === "R8" && wide && tier === "uap" && inMIH === false) return { minBase: 60, base: 125, height: 175, note: "§23-432 fn 3 (outside MIH)" };
  return row[tier];
}

/** Special Jerome Corridor District (J), ZR §141-22 / §141-25: R8A (or a C district with an R8A equivalent) within
 *  100 ft of a wide street and OUTSIDE Mandatory Inclusionary Housing areas takes the R8 wide-street floor area and
 *  height-and-setback rules. Everywhere else in J the underlying R8A rules apply. */
export function jeromeR8A(district, lot, inMIH) {
  return (lot?.special || []).includes("J") && district === "R8A" && !!lot?.wide && lot?.streetInfo?.frontWidth != null && inMIH === false;   // verified wide only (Dec 17 ruling)
}

/** Nikko's wide-street ruling (Dec 17, 2026): the ZR §23-22 footnote row governs the part of a lot within 100 ft of a street
 *  VERIFIED at 75 ft or more mapped width (Digital City Map); the remainder takes the base row; an unverified street width is
 *  narrow-assumed. Front street: share of depth within 100 ft. A corner lot's verified-wide side street: share of frontage within
 *  100 ft. Both: the union. Returns 0 when no verified-wide street touches the lot. */
export function frontagesOf(lot) {
  // every frontage the snapshot records: the front street, and the cross street (a corner lot's side street, or a through
  // lot's opposite street). width null = not verified on the DCM snapshot.
  const sw = lot.streetInfo || {}, out = [{ role: "front", street: sw.street || "front street", width: sw.frontWidth ?? null }];
  if (lot.lotType === "corner" && (sw.crossStreet || sw.crossWidth != null)) out.push({ role: "cross (corner)", street: sw.crossStreet || "cross street", width: sw.crossWidth ?? null });
  if (lot.lotType === "through" && (sw.crossStreet || sw.crossWidth != null)) out.push({ role: "rear (through lot)", street: sw.crossStreet || "rear street", width: sw.crossWidth ?? null });
  return out.map((f) => ({ ...f, wide: f.width != null && f.width >= R.WIDE_STREET_FT }));
}
/** Share of the lot inside the union of the 100 ft strips along every VERIFIED-wide frontage (Nikko, Dec 17, 2026: front, corner
 *  cross street and through-lot rear street alike; overlap counted once). Rectangle model: front strip = first 100 ft of depth,
 *  rear strip = last 100 ft of depth, corner strip = first 100 ft of frontage from the cross street. */
export function wideShareOf(lot, depth) {
  const D = depth > 0 ? depth : 0, W = lot.frontage > 0 ? lot.frontage : 0, F = frontagesOf(lot), reach = R.WIDE_REACH_FT;
  const front = F.find((f) => f.role === "front")?.wide, cross = F.find((f) => f.role.startsWith("cross"))?.wide, rear = F.find((f) => f.role.startsWith("rear"))?.wide;
  if (!D) return front || cross || rear ? 1 : 0;
  // depth-wise coverage from the front and/or rear strips (union along the depth axis)
  const dCov = front && rear ? Math.min(D, 2 * reach) / D : front || rear ? Math.min(D, reach) / D : 0;
  // Dec 24, 2026 (Nikko-approved corner-strip fix): PLUTO's frontage on a corner lot can be the cross-street side, so it is never
  // read as the extent along the front street. The corner strip is measured on the DOF tax-map polygon (perpendicular from the
  // cross-street lot edge, bounty/tools/corner_strip.py); with no polygon reading, the larger of PLUTO frontage and depth is the
  // extent (conservative: the strip is never overstated). CORNER_STRIP_LEGACY=1 restores the old rule for the impact count only.
  const legacy = typeof process !== "undefined" && process.env && process.env.CORNER_STRIP_LEGACY === "1";
  const ext = Math.max(W, D);
  const held = lot.crossStrip && lot.crossStrip.verify === "HELD";   // failed the Dec 24 full verification: held by name, figures keep the legacy rule
  const wCov = !cross ? 0 : legacy || held ? (W ? Math.min(W, reach) / W : 1)
    : lot.crossStrip && lot.crossStrip.share != null ? lot.crossStrip.share : ext ? Math.min(ext, reach) / ext : 1;
  return 1 - (1 - dCov) * (1 - wCov);   // union of the depth strips and the corner strip: the overlap is counted once
}
/** The FAR-row label every envelope figure prints: each frontage, whether it is verified wide, and the share it governs. */
export function farRowLabel(lots, computed = []) {
  return lots.map((lot, i) => {
    const ws = wideShareOf(lot, lot.depth || 0), F = frontagesOf(lot);
    const fr = F.map((f) => `${f.role} ${f.street} ${f.width == null ? "width not verified (no strip)" : `${f.width} ft mapped, DCM, ${f.wide ? "wide: 100 ft strip" : "narrow"}`}`).join("; ");
    const hasWideRow = (computed[i]?.portions || []).some((p) => p.wideShare);
    if (ws > 0 && !hasWideRow) return `FAR row: single row (district has no ZR §23-22 wide-street row) [${fr}]`;
    if (ws > 0) return `FAR row: wide-street (ZR §23-22 fn 1) on ${Math.round(ws * 100)}% of the lot (union of the 100 ft strips, overlap once), base row on the remainder [${fr}]`;
    if (F.some((f) => f.width != null)) return `FAR row: base (no verified-wide frontage) [${fr}]`;
    return `FAR row: base, narrow-assumed (street width not verified) [${fr}]`;
  }).filter((v, i, a) => a.indexOf(v) === i).join("; ");
}

/** FAR for one district portion of a lot, blending the wide-street row over the first 100 ft of depth. */
export function portionFAR(district, opts) {
  const { wide, depth, tier, inMIH } = opts;
  const narrowRow = farRow(district, false);
  if (!narrowRow) return null;
  const idx = tier === "uap" ? 1 : 0;
  const wideRow = farRow(district, true);
  let wideVal = wideRow[idx];
  // §23-22 fn 2: R8 wide-street UAP 8.64 applies only outside MIH areas.
  if (district === "R8" && tier === "uap" && inMIH !== false) wideVal = narrowRow[idx];
  const blended = wide && wideRow !== narrowRow;
  if (!blended) return { far: narrowRow[idx], wideShare: 0, cite: district === "R6" && !wide ? R.SRC.r6 : R.SRC.far };
  const share = opts.share != null ? opts.share : depth > 0 ? Math.min(R.WIDE_REACH_FT, depth) / depth : 1;
  return { far: share * wideVal + (1 - share) * narrowRow[idx], wideShare: share, wideFar: wideVal, narrowFar: narrowRow[idx],
           cite: `${R.SRC.far} (wide-street row within ${R.WIDE_REACH_FT} ft)` };
}

/** Floor plates of the geometric envelope for one rectangle. Returns floors[] and the totals. */
export function envelopeGeometry(g) {
  const { width: W, depth: D, lotArea: A, lotType, frontWide, sideWide, heights, coverageOverride } = g;
  const ftf = g.floorToFloor || R.FLOOR_TO_FLOOR;
  const cov = coverageOverride ?? R.COVERAGE[lotType] ?? R.COVERAGE.interior;
  const covCap = cov * A;
  const sFront = frontWide ? R.SETBACK.wide : R.SETBACK.narrow;
  const sSide = sideWide ? R.SETBACK.wide : R.SETBACK.narrow;
  const nFloors = Math.floor(heights.height / ftf);
  const nBase = Math.floor(heights.base / ftf);
  const flags = [];

  const rearAt = (top) => {
    if (lotType === "corner") return 0;                                          // §23-344
    if (lotType === "through") {
      if (D < R.REAR.throughMinDepth) return 0;                                  // §23-343 exception
      const short = Math.max(0, R.REAR.throughFull - D);
      const base = top <= R.REAR.split ? R.REAR.throughLow : R.REAR.throughHigh;
      return Math.max(R.REAR.throughMin, base - short);
    }
    let ry = W < R.REAR.narrowLotWidth ? R.REAR.high : (top <= R.REAR.split ? R.REAR.low : R.REAR.high);
    if (D < R.REAR.shallowDepth) ry = Math.max(R.REAR.shallowMin, ry - R.REAR.shallowRate * (R.REAR.shallowDepth - D));
    return ry;
  };
  if (lotType === "interior" && D < R.REAR.shallowDepth)
    flags.push({ code: "shallow", text: `lot ${round(D)} ft deep: shallow-lot rear yard reduction applied (assumes the lot existed on 12/15/1961, ${R.SRC.rearShallow})` });

  const floors = [];
  for (let i = 1; i <= nFloors; i++) {
    const top = i * ftf;
    const above = i > nBase;
    const ry = rearAt(top);
    let w = W, d = D - ry;
    if (above) {
      d -= sFront;
      if (lotType === "through" && D >= R.REAR.throughMinDepth) d -= sFront;   // second street wall
      if (lotType === "corner") w -= sSide;
    }
    const plate = Math.max(0, Math.min(w * Math.max(0, d), covCap));
    floors.push({ floor: i, bottom: top - ftf, top, rearYard: round(ry, 1), setback: above, plateW: round(w, 1), plateD: round(Math.max(0, d), 1),
                  plate: round(plate), coverageCapped: w * d > covCap + 0.5 });
  }
  const fittable = floors.reduce((s, f) => s + f.plate, 0);
  return { floors, fittable, nFloors, nBase, coverage: cov, coverageSF: covCap, setbackFront: sFront, setbackSide: sSide, flags,
           cites: [R.SRC.coverage, lotType === "corner" ? R.SRC.corner : lotType === "through" ? R.SRC.rearEquiv : R.SRC.rear, R.SRC.height, R.SRC.setback] };
}

/**
 * Analyze one development site (a single lot, or an assemblage of adjacent lots).
 * lots: [{ bbl, address, lotArea, frontage, depth, lotType: interior|corner|through, irregular,
 *          portions: [{ district, area }] | null, zonedist: "R7-1", wide: bool, sideWide: bool }]
 * opts: { inMIH: bool|undefined, price: number|undefined, parkingZone: "ITZ"|"OTZ"|"BGTZ"|undefined }
 */
export function analyze(lots, opts = {}) {
  const site = { lots: [], flags: [], cites: new Set() };
  const tiers = ["std", "uap"];
  const zfa = { std: 0, uap: 0 }, zfaNarrowOnly = { std: 0 };
  const districtsSeen = new Set();

  for (const lot of lots) {
    const portions = (lot.portions && lot.portions.length) ? lot.portions : [{ district: lot.zonedist, area: lot.lotArea }];
    const pTotal = portions.reduce((s, p) => s + p.area, 0);
    const scale = pTotal > 0 ? lot.lotArea / pTotal : 1;      // reconcile GIS portion areas to the lot record
    const depth = lot.depth || (lot.frontage ? lot.lotArea / lot.frontage : 0);
    const out = { bbl: lot.bbl, address: lot.address, lotArea: lot.lotArea, frontage: lot.frontage, depth, lotType: lot.lotType || "interior",
                  wide: !!lot.wide, portions: [], zfa: { std: 0, uap: 0 } };
    for (const p of portions) {
      const area = p.area * scale;
      const rd = residentialDistrict(p.district);
      const row = { raw: p.district, district: rd.district, rule: rd.rule, area: round(area), cite: rd.cite, far: {}, zfa: {} };
      if (rd.cite) site.cites.add(rd.cite);
      if (!rd.district || !R.FAR[rd.district]) {
        row.far = { std: 0, uap: 0 }; row.zfa = { std: 0, uap: 0 };
        row.note = rd.district ? `${rd.district}: no FAR row in table, verify` : "contributes zero residential floor area";
      } else {
        districtsSeen.add(rd.district);
        const jx = jeromeR8A(rd.district, lot, opts.inMIH);
        if (jx) { row.special = "ZR §141-22: R8 wide-street floor area (Special Jerome Corridor, outside MIH)"; site.cites.add("ZR §141-22"); }
        const ws = wideShareOf(lot, depth);
        for (const t of tiers) {
          const f = jx ? portionFAR("R8", { wide: true, depth, tier: t, inMIH: false }) : portionFAR(rd.district, { wide: ws > 0, share: ws, depth, tier: t, inMIH: opts.inMIH });
          row.far[t] = round(f.far, 4); row.zfa[t] = area * f.far; row.farCite = f.cite;
          if (f.wideShare) row.wideShare = round(f.wideShare, 4);
          site.cites.add(f.cite);
        }
        const nf = portionFAR(rd.district, { wide: false, depth, tier: "std" });
        zfaNarrowOnly.std += area * nf.far;
      }
      for (const t of tiers) { out.zfa[t] += row.zfa[t]; zfa[t] += row.zfa[t]; }
      out.portions.push(row);
    }
    out.zfa.std = round(out.zfa.std); out.zfa.uap = round(out.zfa.uap);
    site.lots.push(out);
  }

  // --- merged geometry: adjacent lots along one street, frontages summed ---
  const lotArea = lots.reduce((s, l) => s + l.lotArea, 0);
  const frontage = lots.reduce((s, l) => s + (l.frontage || 0), 0);
  const depth = frontage > 0 ? lotArea / frontage : 0;
  const lotType = lots.some((l) => l.lotType === "corner") ? "corner" : lots.every((l) => l.lotType === "through") ? "through" : "interior";
  const wide = lots.some((l) => l.wide);
  const sideWide = lots.some((l) => l.sideWide);
  if (lots.length > 1) site.flags.push({ code: "assemblage", text: `${lots.length} lots merged: ${round(frontage, 1)} ft combined frontage x ${round(depth, 1)} ft average depth` });
  if (lots.some((l) => l.irregular)) site.flags.push({ code: "irregular", text: "irregular lot: modelled as frontage x (area / frontage); survey before pricing the plate" });

  // governing district for geometry = the residential district with the largest share of lot area
  const resPortions = site.lots.flatMap((l) => l.portions).filter((p) => p.district && R.FAR[p.district]);
  const gov = resPortions.sort((a, b) => b.area - a.area)[0];
  const resArea = resPortions.reduce((s, p) => s + p.area, 0);
  site.summary = { lotArea: round(lotArea), frontage: round(frontage, 2), depth: round(depth, 2), lotType, wide, residentialArea: round(resArea) };

  const result = { tiers: {}, verdict: null };
  site.farRow = farRowLabel(lots, site.lots);
  // basis labels: wide-street FAR is a SITE attribute of the standard tier (like corner / through), never an affordable tier
  const wideLots = site.lots.filter((l) => l.portions.some((p) => p.wideShare));
  const anyMIH = opts.inMIH === true;
  for (const t of tiers) {
    const z = round(zfa[t]);
    const basis = t === "std"
      ? (wideLots.length ? `standard · wide-street row (ZR §23-22 fn 1, site attribute: ${wideLots.length === site.lots.length ? "whole site" : wideLots.length + " of " + site.lots.length + " lots"} within 100 ft of a wide street)` : "standard")
      : (anyMIH ? "affordable · MIH / UAP (lot in an MIH area)" : "affordable · UAP (lot not in an MIH area)");
    const tier = { basis: `${basis} · ${site.farRow}`, farRow: site.farRow, zfa: z, unitsLawful: lawfulUnits(z), unitsDesign795: designUnits(z), cite: R.SRC.far };
    if (gov && !R.LOW_DENSITY.test(gov.district) && R.HEIGHT[gov.district]) {
      const jxH = lots.some((l) => jeromeR8A(gov.district, l, opts.inMIH));
      const h = jxH ? { ...heightRow("R8", true, t, false), note: "ZR §141-25: R8 wide-street height and setback" } : heightRow(gov.district, wide, t, opts.inMIH);
      if (jxH) site.cites.add("ZR §141-25");
      // geometry only over the residential part of a split lot (an M portion holds no residential floor area)
      const geoArea = resArea;
      const geoFront = lotArea > 0 ? frontage * (geoArea / lotArea) : frontage;
      const g = envelopeGeometry({ width: geoFront, depth, lotArea: geoArea, lotType, frontWide: wide, sideWide, heights: h });
      tier.heights = { ...h, district: jxH ? "R8 (via §141-25)" : gov.district, row: jxH ? "wide (§141-25)" : R.HEIGHT[gov.district].std ? "single" : (wide ? "wide" : "narrow") };
      tier.geometry = g;
      tier.fittable = round(g.fittable);
      tier.fitRatio = z > 0 ? round(g.fittable / z, 3) : null;
      tier.governing = z > 0 ? Math.min(z, tier.fittable) : 0;
      g.cites.forEach((c) => site.cites.add(c));
      g.flags.forEach((f) => site.flags.push(f));
    } else {
      tier.fittable = null; tier.fitRatio = null; tier.governing = z;
      tier.note = gov ? `${gov.district}: envelope geometry for R1-R5 (ZR §23-42) not modelled in Phase 1` : "no residential portion";
    }
    tier.governingUnitsLawful = lawfulUnits(tier.governing);   // ZR §23-52: BSF / 680, fraction >= 0.75 rounds up (Dec 17)
    tier.governingUnitsDesign795 = designUnits(tier.governing);   // design scenario at 795 SF average gross: never the as-of-right count
    result.tiers[t] = tier;
  }
  site.cites.add(R.SRC.duf);

  // --- verdict (standard tier governs) ---
  const s = result.tiers.std;
  if (lots.some((l) => (l.special || []).length)) site.flags.push({ code: "special", text: `special purpose district ${[...new Set(lots.flatMap((l) => l.special || []))].join(", ")}: modelled where the engine has the rule (J: §141-22 / §141-25); read the chapter for the rest` });
  const unknownRes = site.lots.some((l) => l.portions.some((p) => p.district && !R.FAR[p.district]));
  if (s.fitRatio == null) result.verdict = s.zfa > 0 ? "FITS" : unknownRes ? "VERIFY" : "NO RESIDENTIAL";
  else result.verdict = s.fitRatio >= 1 ? "FITS" : "ENVELOPE-LIMITED";
  if (s.fitRatio == null && s.zfa > 0) result.verdictNote = "FAR only; envelope not modelled for this district";

  // --- understatement check: every bonus the lot qualifies for vs the Level 0 standard read ---
  const level0 = round(zfaNarrowOnly.std);
  const upside = [], included = [];
  const material = Math.max(0.10 * level0, 1000);
  const gStd = s.governing, gUap = result.tiers.uap.governing;
  if (wide && gStd - Math.min(level0, s.fittable ?? Infinity) > material)
    included.push({ tier: "wide-street FAR", delta: round(gStd - Math.min(level0, s.fittable ?? Infinity)), cite: R.SRC.far, site: true });   // Dec 17 ruling: counted in governing, so "included", never "upside"
  if (gUap - gStd > material) upside.push({ tier: opts.inMIH ? "MIH / UAP affordable tier" : "UAP affordable tier", delta: round(gUap - gStd), cite: R.SRC.far, site: false });
  if (lots.length > 1) {
    const solo = lots.map((l) => analyze([l], { ...opts, _inner: true }).result.tiers.std.governing).reduce((a, b) => a + b, 0);
    if (gStd - solo > material) upside.push({ tier: "assemblage (merged envelope)", delta: round(gStd - solo), cite: R.SRC.coverage, site: true });
  }
  result.level0 = level0;
  result.upside = upside; result.included = included;
  // verdict: site-driven upside only (wide street, assemblage); the affordable tier is shown, never a verdict trigger
  if (upside.some((u) => u.site) && result.verdict === "FITS") result.verdict = "UPSIDE FOUND";

  // --- price ---
  if (opts.price > 0) {
    result.price = { ask: opts.price, perBSF: round(opts.price / Math.max(1, s.zfa), 2),
                     perFittable: round(opts.price / Math.max(1, s.governing), 2), ceilingStandard: 120, ceilingMax: 125, openingLow: 80, openingHigh: 100, screenTrack: 150 };   // two lines (Nikko, Dec 18): ceilings are the most payable, not offers
    result.price.pass = result.price.perFittable <= 125 ? "OFFERABLE" : result.price.perFittable <= 150 ? "IN-SCREEN" : "OVER-SCREEN";
    result.price.ceiling125 = Math.round(125 * s.governing); result.price.ceiling120 = Math.round(120 * s.governing);
    result.price.openingLow = Math.round(80 * s.governing); result.price.openingHigh = Math.round(100 * s.governing);
    // THE LADDER (Nikko, Dec 22): rungs in $10 steps at $110, $100, $90 and $80/BSF, each with the % below the ask (headroom where the ask is already under it)
    const vs = (v) => v < opts.price ? `${((opts.price - v) / opts.price * 100).toFixed(1)}% below ask` : `$${Math.round(v - opts.price).toLocaleString("en-US")} headroom above ask`;
    for (const k of [110, 100, 90, 80]) { result.price[`rung${k}`] = Math.round(k * s.governing); result.price[`rung${k}VsAsk`] = vs(result.price[`rung${k}`]); }
    result.price.ceiling125VsAsk = vs(result.price.ceiling125); result.price.ceiling120VsAsk = vs(result.price.ceiling120);
  }

  // --- parking (constraint line) ---
  if (gov && !R.LOW_DENSITY.test(gov.district)) {
    result.parking = Object.entries(R.PARKING).map(([k, p]) => {
      const u = s.governingUnitsLawful;
      const rate = p.std(gov.district, lotArea);
      let spaces = Math.ceil(u * rate);
      const waiver = p.waiver(gov.district, lotArea);
      if (spaces <= waiver) spaces = 0;
      const uapAff = Math.max(0, result.tiers.uap.governingUnitsLawful - u);
      return { zone: k, label: p.label, cite: p.cite, rate, spacesStandardTier: spaces,
               affordableRate: p.aff(gov.district), spacesOnAffordableUnits: Math.ceil(uapAff * p.aff(gov.district)),
               fitsAtGrade: spaces * 300 <= Math.max(0, lotArea - (s.geometry ? s.geometry.floors[0]?.plate || 0 : 0)) };
    });
    if (opts.parkingZone) result.parking = result.parking.filter((p) => p.zone === opts.parkingZone);
  }

  site.result = result;
  site.cites = [...site.cites];
  return site;
}

/** Compact fields for the zoning.csv write-back. */
export function csvFields(site) {
  const s = site.result.tiers.std;
  return {
    fittable_sf: s.fittable == null ? "" : String(s.fittable),
    fit_ratio: s.fitRatio == null ? "" : s.fitRatio.toFixed(3),
    fit_verdict: site.result.verdict,
    plate_units: "",
  };
}
