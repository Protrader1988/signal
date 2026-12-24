// BOUNTY Envelope Engine — snapshot adapter: builds engine lot records from the Bronx snapshot
// (bounty/snapshot/bx: MapPLUTO + per-lot context) with no network calls.
// Pure functions here; file loading lives in loadSnapshotNode() (Node) and the map front end (browser).
import { WIDE_STREET_FT } from "./rules_nyc.js";

const num = (x) => (x == null || x === "" ? 0 : +x);
const LOTTYPE = { "1": "corner", "3": "corner", "4": "through" };

export function parsePortions(s) {
  return String(s || "").split(";").filter(Boolean).map((p) => { const i = p.lastIndexOf(":"); return { district: p.slice(0, i), area: +p.slice(i + 1) }; });
}

export function transitZone(s) {
  const t = String(s || "").toLowerCase();
  return /inner/.test(t) || /manhattan core/.test(t) ? "ITZ" : /outer/.test(t) ? "OTZ" : /beyond|outside/.test(t) ? "BGTZ" : undefined;
}

/** Engine lot from a snapshot PLUTO row (MapPLUTO service field names) and its lot_context row. */
export function lotFromSnapshot(p, c = {}) {
  const districts = [p.ZoneDist1, p.ZoneDist2, p.ZoneDist3, p.ZoneDist4].filter(Boolean);
  const split = districts.length > 1 || /^(y|true|1)$/i.test(String(p.SplitZone || ""));
  // GIS portions are used only for the districts MapPLUTO lists (the DCP polygons can be older than PLUTO / ZTLD);
  // slivers of other districts are dropped, and a PLUTO district with no GIS area makes the split unverified.
  let portions = split ? parsePortions(c.portions).filter((x) => districts.includes(x.district)) : null;
  if (portions && !districts.every((d) => portions.some((x) => x.district === d))) portions = null;
  const fw = c.front_width_ft === "" || c.front_width_ft == null ? null : +c.front_width_ft;
  const cw = c.cross_width_ft === "" || c.cross_width_ft == null ? null : +c.cross_width_ft;
  const lot = {
    bbl: String(p.BBL), address: p.Address, borough: p.Borough,
    lotArea: num(p.LotArea), frontage: num(p.LotFront),
    depth: num(p.LotDepth) || (num(p.LotFront) ? num(p.LotArea) / num(p.LotFront) : 0),
    lotType: LOTTYPE[String(p.LotType ?? "").replace(/\.0+$/, "")] || "interior",
    irregular: /^(y|true|1)$/i.test(String(p.IrrLotCode || "")),
    zonedist: districts[0] || "", districts, split,
    portions: portions && portions.length ? portions : (split ? districts.map((d) => ({ district: d, area: num(p.LotArea) / districts.length })) : null),
    portionSource: split ? (portions && portions.length ? "DCP zoning districts x lot polygon (snapshot)" : "SPLIT LOT, GIS portions unavailable: equal-split placeholder, VERIFY") : null,
    wide: fw != null && fw >= WIDE_STREET_FT, sideWide: cw != null && cw >= WIDE_STREET_FT,
    streetInfo: { street: c.front_street || "", frontWidth: fw, crossStreet: c.cross_street || "", crossWidth: cw },
    crossStrip: c.strip_share !== undefined && c.strip_share !== "" ? { share: +c.strip_share, extent: +c.strip_extent_ft, method: c.strip_method, verify: c.strip_verify || "" } : null,   // Dec 24 corner-strip fix
    wideSource: fw != null ? `${c.front_street}: ${fw} ft mapped (DCM snapshot)` : "street width not in snapshot: narrow assumed (conservative)",
    overlays: [p.Overlay1, p.Overlay2].filter(Boolean), special: [p.SPDist1, p.SPDist2, p.SPDist3].filter(Boolean),
    landmark: p.Landmark || "", histdist: p.HistDist || "", edesig: c.e_designation || p.EDesigNum || "",
    lat: num(p.Latitude), lng: num(p.Longitude), residfarPLUTO: num(p.ResidFAR),
    mih: { inMIH: !!c.mih, options: c.mih || "" }, parkingZone: transitZone(c.transit_zone || p.TrnstZone),
    flood: { zone: c.flood_zone || "", sfhaOnLot: c.flood_sfha_on_lot === "Y", panel: c.firm_panel || "", panelEffective: c.firm_panel_effective || "", pfirm2015: c.pfirm15 === "Y" },
    church: c.church === "Y", owner: p.OwnerName || "",
    existing: { bldgclass: p.BldgClass, bldgarea: num(p.BldgArea), unitsres: num(p.UnitsRes), yearbuilt: num(p.YearBuilt), numfloors: num(p.NumFloors) },
  };
  return lot;
}

/** Node only: load the Bronx snapshot into memory. Returns { pluto: Map, context: Map, manifest, byAddress(q) }. */
export async function loadSnapshotNode(dir, sub = "bx") {   // sub: the geography pack's snapshot folder (bounty/rules/<id>.json)
  const fs = await import("node:fs"), zlib = await import("node:zlib"), path = await import("node:path");
  const csv = (name) => parseCSV(zlib.gunzipSync(fs.readFileSync(path.join(dir, sub, name))).toString("utf8"));
  const pluto = new Map(csv("pluto.csv.gz").map((r) => [String(r.BBL), r]));
  const context = new Map(csv("lot_context.csv.gz").map((r) => [String(r.bbl), r]));
  try {   // Dec 24: polygon-measured corner strips (bounty/tools/corner_strip.py); absent file = conservative fallback everywhere
    const cs = parseCSV(fs.readFileSync(path.join(dir, sub, "corner_strip.csv"), "utf8"));
    for (const r of cs) { const c = context.get(String(r.bbl)); if (c && r.strip_share !== "") Object.assign(c, { strip_share: r.strip_share, strip_extent_ft: r.extent_ft, strip_method: r.method, strip_verify: r.verify }); }
  } catch { /* no corner_strip.csv */ }
  const manifest = JSON.parse(fs.readFileSync(path.join(dir, "manifest.json"), "utf8"));
  return { pluto, context, manifest, lot: (bbl) => { const p = pluto.get(String(bbl)); return p ? lotFromSnapshot(p, context.get(String(bbl))) : null; } };
}

export function parseCSV(text) {
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) { if (ch === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += ch; }
    else if (ch === '"') q = true;
    else if (ch === ",") { row.push(cell); cell = ""; }
    else if (ch === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; }
    else if (ch !== "\r") cell += ch;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const head = rows.shift() || [];
  return rows.filter((r) => r.length > 1).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""])));
}
