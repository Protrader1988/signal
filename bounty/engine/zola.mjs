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
  let REG = []; try { REG = parseCSV(fs.readFileSync(path.join(SNAP, "..", "appendix_f_register.csv"), "utf8")); } catch {}
  const reg = new Map(); for (const x of REG) reg.set(`${x.bbl}|${x.program}`, x);
  const DT = rd("acris_doc_types.csv.gz") || [];
  const eTypes = new Map(DT.filter((d) => /E[- ]?DESIG|ENVIRONMENTAL|REMEDIA|HAZARDOUS/i.test(Object.values(d).join(" "))).map((d) => [d.doc__type || d.doc_type || Object.values(d)[0], Object.values(d).join(" ")]));
  const legals = rd("acris_legals.csv.gz") || [], master = new Map((rd("acris_master.csv.gz") || []).map((m) => [m.document_id, m]));
  const docsBy = new Map(); for (const l of legals) { const b = String(l.bbl || `${l.borough}${String(l.block).padStart(5, "0")}${String(l.lot).padStart(4, "0")}`); if (!docsBy.has(b)) docsBy.set(b, new Set()); docsBy.get(b).add(l.document_id); }
  const acrisAsOf = (M.acris_master?.publisher_release || M.acris_master?.extracted_utc || "").toString().slice(0, 40);
  const eSat = (b) => {
    const ids = [...(docsBy.get(String(b)) || [])].map((i) => master.get(i)).filter(Boolean);
    const hit = ids.filter((m) => eTypes.has(m.doc_type));
    if (!eTypes.size) return `E-designation satisfaction: NO SATISFACTION RECORDED: ACRIS carries no E-designation / environmental satisfaction document type in its control-code table (7isb-wh4c), so no such document can be recorded against BBL ${b}${docsBy.has(String(b)) ? ` (its ${ids.length} recorded documents checked)` : ""}; ACRIS copy ${acrisAsOf}. OER Notices of Satisfaction are issued by the Mayor's Office of Environmental Remediation, not recorded in ACRIS`;
    if (!docsBy.has(String(b))) return `E-designation satisfaction: NOT SEARCHED: BBL ${b} is outside the ACRIS copy (board BBLs only); copy ${acrisAsOf}`;
    return hit.length ? `E-designation satisfaction: SATISFIED: ${hit.map((m) => `${m.doc_type} ${m.document_id} recorded ${String(m.recorded_datetime).slice(0, 10)}`).join("; ")} (ACRIS copy ${acrisAsOf})` : `E-designation satisfaction: NO SATISFACTION RECORDED in ACRIS against BBL ${b} (${ids.length} documents searched for types ${[...eTypes.keys()].join(", ")}; copy ${acrisAsOf})`;
  };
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
      if (r.hist_district) out.push(`  Historic District: ${r.hist_district} (MapPLUTO HistDist)`);
      if (r.layers && /Environmental Designation/.test(r.layers)) out.push(`  ${eSat(b)}`);
      // (a) DCP zoning geodatabase cross-check against MapPLUTO
      const pd = [p.ZoneDist1, p.ZoneDist2, p.ZoneDist3, p.ZoneDist4].filter(Boolean);
      const gd = (r.gdb_districts || "").split("; ").filter(Boolean).map((x) => { const m = x.match(/^(.*) ([\d.]+)%$/); return m ? [m[1], +m[2]] : [x, 100]; });
      const gset = gd.filter(([, v]) => v >= 1).map(([d]) => d);
      const dis = gset.some((d) => !pd.includes(d)) || pd.some((d) => !gset.includes(d));
      out.push(`Zoning geodatabase cross-check: districts ${r.gdb_districts || "none read"}${r.gdb_overlays ? `; overlays ${r.gdb_overlays}` : ""} vs MapPLUTO ${pd.join("/") || "none"}${dis ? " · DISAGREES (adopted map sheet governs; print both until read)" : " · agrees"}${gd.some(([, v]) => v > 0 && v < 1) ? ` · slivers under 1%: ${gd.filter(([, v]) => v < 1).map(([d, v]) => `${d} ${v}%`).join(", ")}` : ""}`);
      out.push(`Limited Height District: ${r.gdb_limited_height || "none (DCP layer; no Limited Height district intersects the Bronx)"}`);
      out.push(`Adopted zoning map amendments on this lot: ${r.gdb_amendments || "none in the DCP layer"}`);
      // (b) Appendix F determination
      for (const [lab, sh] of [["MIH", r.mih_share], ["IHDA", r.ihda_share]]) {
        const x = reg.get(`${b}|${lab}`);
        if (x) out.push(`Appendix F (${lab}): ${x.status}: ${x.determination}. ${x.citation}. DCP layer ${x.dcp_layer}, MapPLUTO ${x.mapluto}, max share ${(+x.max_share * 100).toFixed(2)}% (register: bounty/snapshot/appendix_f_register.csv)`);
        else if (sh) out.push(`Appendix F (${lab}): DETERMINED: WITHIN (${sh}); DCP layer and MapPLUTO agree`);
      }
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
