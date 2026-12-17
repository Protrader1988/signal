// Fail-closed engine check for Nikko's wide-street ruling (Dec 17, 2026), called by units_test.py (UV10).
// Seeds: an R7-1 lot on a verified 100 ft street (wide row within 100 ft), the same lot with no verified width (narrow-assumed,
// base row only), the same lot on a verified 60 ft street (base row), and a corner lot whose only wide street is the side street
// (held for a ruling: base row). Prints one JSON line.
import { analyze } from "../../site/envelope/engine.js";
const lot = (front, opts = {}) => ({ bbl: "2000000001", address: "seed", lotArea: 10000, frontage: 100, depth: 100, lotType: opts.corner ? "corner" : "interior",
  zonedist: "R7-1", districts: ["R7-1"], wide: front != null && front >= 75, sideWide: !!opts.side, streetInfo: { street: "Seed St", frontWidth: front, crossStreet: opts.side ? "Side Ave" : "", crossWidth: opts.side ? 100 : null } });
const run = (l) => { const s = analyze([l]); return { zfa: s.result.tiers.std.zfa, row: s.result.tiers.std.farRow, basis: s.result.tiers.std.basis }; };
console.log(JSON.stringify({ wide: run(lot(100)), unverified: run(lot(null)), narrow: run(lot(60)), sideOnly: run(lot(60, { corner: true, side: true })), flaggedUnverified: run({ ...lot(null), wide: true }) }));
