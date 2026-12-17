// Fail-closed engine check for Nikko's wide-street rulings (Dec 17, 2026), called by units_test.py (UV10a).
// The ZR §23-22 fn 1 row (R7-1: 4.00 vs base 3.44) applies in the 100 ft strip along EVERY frontage verified at 75 ft or more
// mapped width (front, corner cross street, through-lot rear street); strips that overlap count once; an unverified width adds no
// strip. Each seed carries its expected standard zoning floor area; the check prints one JSON line {name: {zfa, want, row}}.
import { analyze } from "../../site/envelope/engine.js";
const lot = ({ W = 100, D = 100, type = "interior", front = null, cross, flagWide = false }) => ({
  bbl: "2000000001", address: "seed", lotArea: W * D, frontage: W, depth: D, lotType: type, zonedist: "R7-1", districts: ["R7-1"],
  wide: flagWide || (front != null && front >= 75), sideWide: cross != null && cross >= 75,
  streetInfo: { street: "Seed St", frontWidth: front, crossStreet: cross !== undefined ? "Other St" : "", crossWidth: cross ?? null } });
const far = (share) => 3.44 + share * (4.0 - 3.44);
const SEEDS = {
  wideFront:          [lot({ front: 100 }), 10000 * 4.0],
  unverified:         [lot({}), 10000 * 3.44],
  flaggedUnverified:  [lot({ flagWide: true }), 10000 * 3.44],           // a lot flagged wide with no verified width takes the base row
  narrowFront:        [lot({ front: 60 }), 10000 * 3.44],
  cornerSideOnly:     [lot({ type: "corner", front: 60, cross: 100 }), 10000 * 4.0],
  cornerSideHalf:     [lot({ W: 200, D: 200, type: "corner", front: 60, cross: 100 }), 40000 * far(0.5)],
  cornerBothOverlap:  [lot({ W: 200, D: 200, type: "corner", front: 100, cross: 100 }), 40000 * far(0.75)],   // 100x100 overlap once, not 1.0
  cornerSideUnverified: [lot({ W: 200, D: 200, type: "corner", front: 60, cross: null }), 40000 * 3.44],
  throughRearOnly:    [lot({ D: 300, type: "through", front: 60, cross: 100 }), 30000 * far(1 / 3)],
  throughBoth:        [lot({ D: 300, type: "through", front: 100, cross: 100 }), 30000 * far(2 / 3)],
  throughBothShallow: [lot({ D: 150, type: "through", front: 100, cross: 100 }), 15000 * 4.0],              // strips overlap: once
  throughRearUnverified: [lot({ D: 300, type: "through", front: 60, cross: null }), 30000 * 3.44],
};
const out = {};
for (const [k, [l, want]] of Object.entries(SEEDS)) {
  const s = analyze([l]);
  out[k] = { zfa: s.result.tiers.std.zfa, want: Math.round(want), row: s.result.tiers.std.farRow, basis: s.result.tiers.std.basis };
}
console.log(JSON.stringify(out));
