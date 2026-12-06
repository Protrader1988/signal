// BOUNTY Envelope Engine — Level 2 test fit (schematic typical floor plates inside the Level 1 envelope).
// Not an architect: a screening plate. Every assumption is stated in the output.
//
// Plate model (per floor of the standard-tier geometry): units in a front strip facing the street and a rear strip
// facing the rear yard, a 5 ft double-loaded corridor between them parallel to the street, one core (stairs +
// elevator) taking part of one strip. Side lot lines on interior lots are party walls (no legal windows).
// Light and air (ZR §23-372): a legally required window must be 20 ft from the rear lot line in R6-R12; on a shallow
// interior lot (< 95 ft deep) that may drop to the shallow-lot rear yard depth, never below 10 ft. A rear strip on a
// floor whose rear yard is short of that distance is flagged non-compliant and its units are not counted.
import { DUF } from "./rules_nyc.js";

export const TF = {
  corridor: 5, wallsShafts: 0.08, maxRoomDepth: 35, minUnitWidth: 12,
  mix: [["studio", 0.2, 450], ["1BR", 0.5, 650], ["2BR", 0.3, 900]],   // share of units, net SF each
  stair: 180, elevator: 80, vestibule: 100, lobby: 450, windowRear: 20, windowShallowMin: 10,
};

function core(floors, W) {
  // two exits as a scissor stair (NYC BC permits a scissor stair to serve as two exits); one stair for small low
  // buildings (single-exit allowance, assumption); elevator above five stories
  const stairs = floors > 4 || W >= 40 ? 2 : 1;
  const elev = floors > 5 ? 1 : 0;
  return { stairs, elev, area: (stairs === 2 ? 260 : TF.stair) + elev * TF.elevator + TF.vestibule, width: stairs === 2 ? 16 : 12 };
}

function fillStrip(length, depth) {
  const usable = Math.min(depth, TF.maxRoomDepth);
  if (length < TF.minUnitWidth || usable < 15) return { units: [], area: 0, lost: length * depth };
  const area = length * usable * (1 - TF.wallsShafts);
  const avg = TF.mix.reduce((s, [, sh, sf]) => s + sh * sf, 0);
  let n = Math.max(0, Math.round(area / avg));
  n = Math.min(n, Math.floor(length / TF.minUnitWidth));
  const units = [];
  let left = n;
  for (const [type, sh] of TF.mix) { const k = Math.round(n * sh); for (let i = 0; i < Math.min(k, left); i++) units.push(type); left -= Math.min(k, left); }
  while (left-- > 0) units.push("1BR");
  // size units to the strip: equal share of strip area by mix weight
  const w = units.map((t) => TF.mix.find((m) => m[0] === t)[2]); const tot = w.reduce((a, b) => a + b, 0) || 1;
  return { units: units.map((t, i) => ({ type: t, sf: Math.round(area * w[i] / tot) })), area, lost: length * Math.max(0, depth - usable) };
}

/** site = analyze() output; opts.rearYardOverride (ft) models an existing condition or a proposed rear yard. */
export function testFit(site, opts = {}) {
  const t = site.result.tiers.std, g = t.geometry;
  if (!g) return { error: t.note || "no Level 1 geometry for this district" };
  const L = site.summary, lot0 = site.lots[0];
  const interior = L.lotType === "interior", shallow = interior && L.depth < 95;
  const commercialGround = site.lots.some((l) => l.portions.some((p) => /^C/.test(String(p.raw || "")))) || !!opts.commercialGround;
  const floors = [], flags = [];
  const c = core(g.nFloors, L.frontage);
  let budget = t.governing;                                          // build only to the governing floor area (FAR or envelope)
  for (const f of g.floors) {
    if (f.plate <= 0 || budget <= 0) continue;
    const W = f.plateW, D0 = f.plate / Math.max(1, W);           // coverage-capped plates shrink in depth
    // bar-and-court packing: double-loaded bars no deeper than 2 x 35 ft rooms + corridor, separated by 30 ft courts
    // (ZR §23-35 court minimum dimension where legally required windows face it), so every unit has a legal window
    const barMax = 2 * TF.maxRoomDepth + TF.corridor, court = 30;
    const pack = (k) => {
      const D = D0 - court * (k - 1), b = D / k, stripD = Math.max(0, (b - TF.corridor) / 2);
      const fu = [], ru = [];
      if (D <= 0) return { k, D: 0, fu, ru };
      for (let i = 0; i < k; i++) {
        fu.push(...fillStrip(W, stripD).units);                                         // street (bar 1) or court-facing
        const r = fillStrip(i === k - 1 ? Math.max(0, W - c.width) : W, stripD).units;   // rear-yard (last bar) or court-facing
        (i === k - 1 ? ru : fu).push(...r);
      }
      return { k, D, fu, ru };
    };
    let best = pack(1);
    for (let k = 2; k <= Math.max(1, Math.ceil((D0 + court) / (barMax + court))) + 1; k++) { const p2 = pack(k); if (p2.fu.length + p2.ru.length > best.fu.length + best.ru.length) best = p2; }
    const k = best.k, D = best.D;
    let frontUnits = best.fu, rearUnits = best.ru;
    const front = { units: frontUnits }, rear = { units: rearUnits };
    const ry = opts.rearYardOverride != null ? opts.rearYardOverride : f.rearYard;
    const need = L.lotType === "corner" ? 0 : L.lotType === "through" ? 0 : shallow ? Math.max(TF.windowShallowMin, f.rearYard) : TF.windowRear;
    let light = k > 1 ? `${k} bars with ${k - 1} court${k > 2 ? "s" : ""} of ${court} ft` : "ok";
    if (interior && ry < need) {
      light = `rear windows ${ry} ft from the rear lot line; ZR §23-372 needs ${need} ft`;
      flags.push({ floor: f.floor, code: "light-and-air", text: `floor ${f.floor}: ${light}; ${rearUnits.length} rear units not counted` });
      rearUnits = [];
    }
    let units = [...front.units, ...rearUnits];
    const builtPlate = W * D;                                        // courts are open: they come off the plate
    const ground = f.floor === 1;
    if (ground && commercialGround) units = [];
    else if (ground && units.length) units = units.slice(0, Math.max(0, units.length - 1));   // lobby takes one unit
    const share = Math.min(1, budget / builtPlate); budget -= builtPlate * share;
    if (share < 1) units = units.slice(0, Math.floor(units.length * share));   // partial top floor: what the remaining floor area holds
    const corridorArea = W * TF.corridor;
    const rentable = units.reduce((s, u) => s + u.sf, 0);
    floors.push({ floor: f.floor, gross: Math.round(builtPlate * share), partial: share < 1, bars: k, plateW: W, plateD: Math.round(D * 10) / 10, units: units.length,
                  mix: units.reduce((m, u) => ((m[u.type] = (m[u.type] || 0) + 1), m), {}), rentable,
                  core: c.area, corridor: Math.round(corridorArea), efficiency: builtPlate ? +(rentable / (builtPlate * share)).toFixed(3) : 0,
                  rearYard: ry, light, use: ground ? (commercialGround ? "commercial / lobby" : "lobby + units") : "residential" });
  }
  let total = floors.reduce((s, f) => s + f.units, 0);
  const dufMax = Math.floor(t.governing / DUF);
  if (total > dufMax) { flags.push({ code: "duf", text: `plate count ${total} exceeds the ZR §23-52 maximum ${dufMax}; capped` }); total = dufMax; }
  const built = floors.reduce((s2, f) => s2 + f.gross, 0);
  if (built < t.governing - 1) flags.push({ code: "courts", text: `the court plan holds ${Math.round(built).toLocaleString()} SF of the ${t.governing.toLocaleString()} SF governing floor area (courts come off each plate and the height limit caps the floors)` });
  const typical = floors.filter((f) => f.floor > 1 && !f.partial).sort((a, b) => b.units - a.units || b.gross - a.gross)[0] || floors[0];
  const gross = floors.reduce((s, f) => s + f.gross, 0), rent = floors.reduce((s, f) => s + f.rentable, 0);
  const mix = {}; for (const f of floors) for (const [k, v] of Object.entries(f.mix)) mix[k] = (mix[k] || 0) + v;
  return {
    totalUnits: total, typical, floors, grossSF: gross, rentableSF: rent, efficiency: gross ? +(rent / gross).toFixed(3) : 0, mix,
    unitSizes: Object.fromEntries(TF.mix.map(([k, , sf]) => [k, sf])), flags, clean: flags.filter((f) => f.code === "light-and-air").length === 0,
    assumptions: [`core: ${c.stairs > 1 ? "scissor stair (two exits)" : "one stair"}${c.elev ? " + elevator" : ""} (${c.area} SF, ${c.width} ft wide) in the rear strip`, `${TF.corridor} ft double-loaded corridor parallel to the street`,
      `room depth counted to ${TF.maxRoomDepth} ft from the window wall`, `${Math.round(TF.wallsShafts * 100)}% walls and shafts inside unit areas`,
      `mix ${TF.mix.map(([k, s, sf]) => `${Math.round(s * 100)}% ${k} (${sf} SF net)`).join(", ")}`,
      commercialGround ? "ground floor commercial / lobby (commercial district or overlay)" : "ground floor: lobby takes one unit",
      `light and air per ZR §23-372 (20 ft to the rear lot line; shallow interior lots down to the shallow rear yard, min 10 ft)`],
    cites: ["ZR §23-372", "ZR §23-342", "ZR §23-52"],
  };
}
