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
// Dec 22 (Nikko's standing rules applied to the engines): the Dec 12 three-source rule makes DOF Digital Tax Map polygon geometry the governing
// lot source, PLUTO read against it. Where a filing in listings.csv or offmarket.csv states the DTM geometry of a Bronx lot, that figure governs every
// engine that builds lots from the snapshot (brief, listing intake, envelope batch, finder); a Muse-verified standing correction still wins over it.
// PLUTO prints beside it as the disagreement figure, never as the basis. Multi-lot filings are split per BBL only where the filing states each lot's
// DTM figure in BBL order; otherwise the lots keep their snapshot area and the filing is named in DTM_UNSPLIT (never rescaled by hand).
function csvRows(t) {
  const rows = []; let row = [], f = "", q = false;
  for (let i = 0; i < t.length; i++) {
    const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true; else if (c === ",") { row.push(f); f = ""; } else if (c === "\n") { row.push(f.replace(/\r$/, "")); rows.push(row); row = []; f = ""; } else f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  const h = rows.shift() || [];
  return rows.filter((r) => r.length > 1).map((r) => Object.fromEntries(h.map((k, i) => [k, r[i] ?? ""])));
}
export const DTM_UNSPLIT = [];
export const DTM_FILED = (() => {
  const out = new Map(), INBOX = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "inbox");
  const RX = /DTM (?:polygon )?geometry|Digital Tax Map polygon geometry|DOF (?:Digital )?Tax Map (?:polygon )?geometry/i;
  for (const [file, col] of [["listings.csv", "notes"], ["offmarket.csv", "notes"]]) {
    let rows; try { rows = csvRows(fs.readFileSync(path.join(INBOX, file), "utf8")); } catch { continue; }
    for (const r of rows) {
      const txt = r[col] || "", lot = +String(r.lot_sf || "").replace(/,/g, "");
      if ((r.town || "").trim().toLowerCase() !== "bronx" || !RX.test(txt) || !(lot > 0)) continue;
      const pick = (t) => [...new Set(String(t).match(/(?<!\d)2\d{9}(?!\d)/g) || [])];
      const bbls = pick(r.bbl_resolved || "").length ? pick(r.bbl_resolved) : pick(r.url || "").length ? pick(r.url) : pick(txt);   // the row's own resolved/URL BBL first: a neighbouring lot named in the notes is not this row's lot
      const basis = (n) => `DOF Digital Tax Map polygon geometry ${n.toLocaleString("en-US")} SF, as filed in ${file} ${r.date} (${r.address}); Dec 12 three-source rule: geometry governs, PLUTO printed beside it`;
      const put = (b, n) => { const prev = out.get(b); if (!prev || prev.date <= r.date) out.set(b, { bbl: b, lot_sf: n, basis: basis(n), date: r.date, id: `DTM-FILED ${file} ${r.date}`, confirmed_by: "filed DTM geometry (Dec 12 rule)" }); };
      if (bbls.length === 1) { put(bbls[0], lot); continue; }
      const parts = (txt.match(/DTM (?:polygon )?geometry[^;]*?((?:\d[\d,]*\s*\+\s*)+\d[\d,]*)\s*(?:=|SF|;|\))/i) || [])[1];
      const nums = parts ? parts.split("+").map((x) => +x.replace(/[^\d]/g, "")) : [];
      if (bbls.length > 1 && nums.length === bbls.length && Math.abs(nums.reduce((a, b) => a + b, 0) - lot) <= 2) bbls.forEach((b, i) => put(b, nums[i]));
      else if (bbls.length > 1) DTM_UNSPLIT.push(`${file} ${r.date} ${r.address} (${bbls.join("+")})`);
    }
  }
  return out;
})();
export function applyLotOverrides(S) {
  const base = S.lot.bind(S);
  S.lot = (b) => {
    const l = base(b), o = LOT_OVERRIDES.get(String(b)) || DTM_FILED.get(String(b));   // a verified standing correction first, then the filed DTM geometry
    if (!l || !o) return l;
    const pluto = l.lotArea;
    const out = { ...l, lotArea: +o.lot_sf, depth: l.frontage ? +o.lot_sf / l.frontage : l.depth, lot_override: { pluto_sf: pluto, verified_sf: +o.lot_sf, basis: o.basis, id: o.id } };
    // a verified split (district x verified polygon intersection) replaces the snapshot portions; never rescaled by hand
    if (Array.isArray(o.portions) && o.portions.length) { out.portions = o.portions.map((p) => ({ district: p.district, area: +p.area })); out.portionSource = o.portions_source || o.basis; }
    return out;
  };
  return S;
}
