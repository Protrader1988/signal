// Verified lot areas (Dec 17, Part B5): where Muse's verification of a lot differs from MapPLUTO, the verified area lives in
// rules/standing_corrections.json as a "lot" entry ({ bbl, lot_sf, basis }). Every engine that builds lots from the snapshot
// (brief, listing intake, envelope batch, finder) wraps S.lot with this, so the verified figure survives every regeneration
// instead of being overwritten by the next run. The override prints its basis wherever the lot is used.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const SC = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "rules", "standing_corrections.json");
export const LOT_OVERRIDES = (() => {
  try { return new Map((JSON.parse(fs.readFileSync(SC, "utf8")).corrections || []).filter((c) => c.lot && c.lot.bbl && +c.lot.lot_sf > 0).map((c) => [String(c.lot.bbl), { ...c.lot, id: c.id, confirmed_by: c.confirmed_by }])); }
  catch { return new Map(); }
})();
export function applyLotOverrides(S) {
  const base = S.lot.bind(S);
  S.lot = (b) => {
    const l = base(b), o = LOT_OVERRIDES.get(String(b));
    if (!l || !o) return l;
    const pluto = l.lotArea;
    const out = { ...l, lotArea: +o.lot_sf, depth: l.frontage ? +o.lot_sf / l.frontage : l.depth, lot_override: { pluto_sf: pluto, verified_sf: +o.lot_sf, basis: o.basis, id: o.id } };
    // a verified split (district x verified polygon intersection) replaces the snapshot portions; never rescaled by hand
    if (Array.isArray(o.portions) && o.portions.length) { out.portions = o.portions.map((p) => ({ district: p.district, area: +p.area })); out.portionSource = o.portions_source || o.basis; }
    return out;
  };
  return S;
}
