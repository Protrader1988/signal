// ZoLa layer printing for NYC briefs (Muse spec relayed 2026-12-12).
// Reads the snapshot's zola dataset; prints the per-lot INTERSECTING LAYERS list in ZoLa's display names, the standing
// transit fields, and a NEIGHBORHOOD CONTEXT block (ZAP projects, DOB NOW NB/DM filings, surrounding zoning).
// Authority order printed with every list: adopted map sheets > ZR Appendices C/D/F/I/J > DCP GIS depictions > MapPLUTO fields.
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { parseCSV } from "../../site/envelope/snapshot_nyc.js";

export function makeZola(SNAP, S, M) {
  const rd = (f) => { try { return parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, f))).toString("utf8")); } catch { return null; } };
  const ZL = rd("zola_layers.csv.gz"), ZP = rd("zap_projects.csv.gz") || [], ZB = rd("zap_bbls.csv.gz") || [], DN = rd("dobnow_nb_dm.csv.gz") || [];
  const zl = new Map((ZL || []).map((r) => [String(r.bbl), r]));
  const zapBy = new Map(); for (const r of ZB) { const b = String(r.bbl); if (!zapBy.has(b)) zapBy.set(b, new Set()); zapBy.get(b).add(r.project_id); }
  const proj = new Map(ZP.map((p) => [p.project_id, p]));
  const dobBy = new Map(); for (const d of DN) { const b = d.bbl ? String(d.bbl).split(".")[0] : `2${String(d.block).padStart(5, "0")}${String(d.lot).padStart(4, "0")}`; if (!dobBy.has(b)) dobBy.set(b, []); dobBy.get(b).push(d); }
  let cent = null;
  const centroids = () => {
    if (cent) return cent; cent = new Map();
    try {
      const g = JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(SNAP, "lot_geom.json.gz"))).toString("utf8"));
      for (const [b, rings] of Object.entries(g)) { const r = rings?.[0]; if (!r?.length) continue; let x = 0, y = 0; for (const [lon, lat] of r) { x += lon; y += lat; } cent.set(b, [x / r.length * 364000 * 0.7563, y / r.length * 364000]); }
    } catch {}
    return cent;   // feet, equirectangular at 40.85N (approximate; 500 ft context radius only)
  };
  const vint = (k) => M[k] ? `${M[k].publisher_release || ""}, extracted ${String(M[k].extracted_utc || "").slice(0, 10)}` : "not in snapshot";
  const gaps = (M.zola?.gaps || []);

  function layers(bbls) {
    if (!ZL) return [`INTERSECTING LAYERS: NOT EVALUATED: the zola snapshot dataset is not built yet (bounty/snapshot/zola_layers.py)`];
    const out = [];
    for (const b of bbls) {
      const r = zl.get(String(b)) || {};
      out.push(`INTERSECTING LAYERS (BBL ${b}): ${r.layers || "none"}`);
      const det = [["Mandatory Inclusionary Housing Area", r.mih_detail], ["Inclusionary Housing Zone", r.ihda_detail], ["FRESH Zone", r.fresh_detail], ["Coastal Zone", r.coastal], ["Special Coastal Risk District", r.scrd],
        ["Lower Density Growth Management Zone", r.ldgma], ["Waterfront Access Plan", r.wap], ["Appendix J Designated M District", r.appj], ["Environmental Designation", r.edes_detail]].filter(([, v]) => v);
      for (const [k, v] of det) out.push(`  ${k}: ${v === "Y" ? "intersects" : v}`);
      const p = S.pluto.get(String(b)) || {};
      const plutoMIH = ["MIHOption1", "MIHOption2", "MIHOption3", "MIHOption4"].some((k) => !/^(|none|null|0|n|0\.0)$/i.test(String(p[k] ?? "").trim()));
      const dsMIH = !!r.mih_detail;
      out.push(`MIH: ${dsMIH ? "IN" : "OUT"} per DCP MIH Areas (${vint("zola")})${plutoMIH !== dsMIH ? `; DISAGREES with MapPLUTO MIH fields (${plutoMIH ? "in" : "out"}): ZR Appendix F governs, check the Appendix F map for this community district` : "; MapPLUTO agrees"}`);
      out.push(`Transit Zone: ${r.transit_zone ? "inside" : "outside"} · Appendix I: ${r.appendix_i ? "inside" : "outside"} · Greater Transit Zone: ${r.gtz === "Y" ? "inside" : r.gtz === "N" ? "outside" : "unread"} · ${r.zfa || "ZFA not evaluated: no published dataset"}`);
    }
    const sheet = (S.pluto.get(String(bbls[0])) || {}).ZoneMap;
    if (sheet) out.push(`Adopted zoning map sheet ${sheet}: https://zoningmap.nyc3.digitaloceanspaces.com/map${String(sheet).toLowerCase().padStart(3, "0")}.pdf (current sheet; maps${String(sheet).toLowerCase().padStart(3, "0")}.pdf is the historical set, per ZoLa's own links)`);
    out.push(`Authority: adopted zoning map sheets > ZR Appendices C/D/F/I/J > DCP GIS depictions (this list) > MapPLUTO fields; conflicts print.${gaps.length ? " GAPS: " + gaps.join(" | ") : ""}`);
    return out;
  }

  function context(bbls) {
    const C = centroids(); const me = bbls.map((b) => C.get(String(b))).filter(Boolean);
    const near = (b) => { const c = C.get(b); return c && me.some((m) => Math.hypot(c[0] - m[0], c[1] - m[1]) <= 500); };
    const blocks = new Set(bbls.map((b) => String(b).slice(1, 6)));
    const cand = [...C.keys()].filter((b) => blocks.has(b.slice(1, 6)) || near(b));
    const zap = new Map(); for (const b of cand) for (const id of zapBy.get(b) || []) zap.set(id, proj.get(id) || { project_id: id });
    // one row per job (DOB NOW lists each filing sequence separately): latest status by current_status_date
    const byJob = new Map();
    for (const b of cand) for (const d of dobBy.get(b) || []) { const j = String(d.job_filing_number || "").split("-")[0] || `${b}:${d.job_type}`; const o = byJob.get(j); if (!o || String(d.current_status_date || d.filing_date) > String(o.d.current_status_date || o.d.filing_date)) byJob.set(j, { b, d, j }); }
    const dob = [...byJob.values()].sort((x, y) => String(y.d.filing_date).localeCompare(String(x.d.filing_date)));
    const zon = new Map(); for (const b of cand) { if (bbls.includes(b)) continue; const p = S.pluto.get(b); if (!p) continue; const z = [p.ZoneDist1, p.ZoneDist2, p.Overlay1, p.SPDist1].filter(Boolean).join("/"); zon.set(z, (zon.get(z) || 0) + 1); }
    const out = [];
    out.push(`ZAP projects on this block and within ~500 ft (PROPOSED or adopted actions, never read as law unless adopted on the map): ${zap.size ? [...zap.values()].map((p) => `${p.project_name || p.project_id} (${p.project_id}; ${p.public_status || p.project_status || "status not carried"}${p.actions ? "; " + p.actions : ""}${p.proposed_units || p.dcp_units ? "; units " + (p.proposed_units || p.dcp_units) : ""})`).join("; ") : "none"} (ZAP hgx4-8ukb / 2iga-a6mk, ${vint("zola")})`);
    out.push(`DOB NOW NB/DM filings within ~500 ft: ${dob.length ? dob.slice(0, 12).map(({ b, d, j }) => `${d.house_no || ""} ${d.street_name || ""} (${b}, job ${j}) ${d.job_type} ${d.filing_status || ""}${d.proposed_dwelling_units ? `, ${d.proposed_dwelling_units} units proposed` : ""}${d.filing_date ? ` (filed ${String(d.filing_date).slice(0, 10)})` : ""}`).join("; ") + (dob.length > 12 ? ` (+${dob.length - 12} more)` : "") : "none"} (w9ak-ipjd)`);
    out.push(`Surrounding zoning (lots on this block and within ~500 ft): ${[...zon.entries()].sort((a, b) => b[1] - a[1]).slice(0, 6).map(([z, n]) => `${z} ${n} lots`).join(", ") || "none read"}`);
    return out;
  }
  return { layers, context, ready: !!ZL };
}
