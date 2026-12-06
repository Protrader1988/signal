// BOUNTY Envelope Engine — NYC public data adapters (official sources only, no keys, no fees).
//   MapPLUTO attributes ......... NYC Open Data, Socrata 64uk-42ks
//   Lot polygon (split lots) .... DCP MapPLUTO feature service
//   Zoning district polygons .... DCP ZoningDistricts feature service
//   Mapped street width ......... DCP Digital City Map street centerline (Streetwidth, feet)
//   MIH areas ................... DCP nycmih feature service
// Works in the browser and in Node 18+ (global fetch). A polygon clipper is passed in for split lots.

export const SOURCES = {
  pluto: "https://data.cityofnewyork.us/resource/64uk-42ks.json",
  plutoGeom: "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/MAPPLUTO/FeatureServer/0/query",
  zoning: "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/ZoningDistricts/FeatureServer/0/query",
  dcm: "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/DCM_Street_Center_Line/FeatureServer/0/query",
  mih: "https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/nycmih/FeatureServer/0/query",
};
const BORO = { MN: 1, BX: 2, BK: 3, QN: 4, SI: 5 };
const PLUTO_FIELDS = "bbl,borough,block,lot,address,zonedist1,zonedist2,zonedist3,zonedist4,overlay1,overlay2,spdist1,spdist2," +
  "splitzone,lotarea,lotfront,lotdepth,irrlotcode,lottype,bldgclass,landuse,bldgarea,unitsres,yearbuilt,numfloors,residfar," +
  "landmark,histdist,edesignum,latitude,longitude";

async function getJSON(url, tries = 2) {
  let last;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await fetch(url);
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      const j = await r.json();
      if (j && j.error) throw new Error(j.error.message || "service error");
      return j;
    } catch (e) { last = e; await new Promise((res) => setTimeout(res, 600 * (i + 1))); }
  }
  throw last;
}
const qs = (o) => Object.entries(o).map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`).join("&");

export function parseBBL(s) {
  const d = String(s || "").replace(/\.0+$/, "").replace(/[^0-9]/g, "");
  return /^[1-5]\d{9}$/.test(d) ? d : null;
}
export const splitBBL = (b) => ({ boro: +b[0], block: +b.slice(1, 6), lot: +b.slice(6) });

/** One MapPLUTO row by BBL (tries the bbl field, then borough/block/lot). */
export async function plutoByBBL(bbl) {
  let rows = await getJSON(`${SOURCES.pluto}?${qs({ $select: PLUTO_FIELDS, $where: `bbl='${bbl}' OR bbl='${bbl}.00000000'` })}`).catch(() => []);
  if (!rows.length) {
    const { boro, block, lot } = splitBBL(bbl);
    const b = Object.keys(BORO).find((k) => BORO[k] === boro);
    rows = await getJSON(`${SOURCES.pluto}?${qs({ $select: PLUTO_FIELDS, $where: `borough='${b}' AND block=${block} AND lot=${lot}` })}`);
  }
  if (!rows.length) throw new Error(`BBL ${bbl} not found in MapPLUTO`);
  return rows[0];
}

/** Address search: returns candidate rows (borough code MN/BX/BK/QN/SI). */
export async function plutoByAddress(address, borough) {
  const a = String(address).toUpperCase().replace(/[^A-Z0-9 \-]/g, " ").replace(/\s+/g, " ").trim()
    .replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1")
    .replace(/\bAVE?\b/g, "AVENUE").replace(/\bST\b/g, "STREET").replace(/\bBLVD\b/g, "BOULEVARD").replace(/\bPL\b/g, "PLACE").replace(/\bRD\b/g, "ROAD")
    .replace(/\bE\b/g, "EAST").replace(/\bW\b/g, "WEST");
  const where = `upper(address) like '${a.replace(/'/g, "''")}%'` + (borough ? ` AND borough='${borough}'` : "");
  return getJSON(`${SOURCES.pluto}?${qs({ $select: PLUTO_FIELDS, $where: where, $limit: 10 })}`);
}

/** Lots on the same block (for assemblage candidates). */
export async function blockLots(bbl) {
  const { boro, block } = splitBBL(bbl);
  const b = Object.keys(BORO).find((k) => BORO[k] === boro);
  return getJSON(`${SOURCES.pluto}?${qs({ $select: "bbl,address,lot,lotarea,lotfront,lotdepth,zonedist1,bldgclass,landuse,lottype", $where: `borough='${b}' AND block=${block}`, $order: "lot", $limit: 200 })}`);
}

const num = (x) => (x == null || x === "" ? 0 : +x);
const LOTTYPE = { "1": "corner", "3": "corner", "4": "through" };   // 1 block assemblage, 3 corner, 4 through; else interior

/** Engine lot record from a PLUTO row. Network-free. */
export function lotFromPluto(p) {
  const districts = [p.zonedist1, p.zonedist2, p.zonedist3, p.zonedist4].filter(Boolean);
  return {
    bbl: parseBBL(p.bbl), address: p.address, borough: p.borough,
    lotArea: num(p.lotarea), frontage: num(p.lotfront), depth: num(p.lotdepth) || (num(p.lotfront) ? num(p.lotarea) / num(p.lotfront) : 0),
    lotType: LOTTYPE[String(p.lottype || "").replace(/\.0+$/, "")] || "interior",
    irregular: /^(y|true|1)$/i.test(String(p.irrlotcode || "")),
    zonedist: districts[0] || "", districts, split: districts.length > 1 || /^(y|true|1)$/i.test(String(p.splitzone || "")),
    overlays: [p.overlay1, p.overlay2].filter(Boolean), special: [p.spdist1, p.spdist2].filter(Boolean),
    landmark: p.landmark || "", histdist: p.histdist || "", edesig: p.edesignum || "",
    lat: num(p.latitude), lng: num(p.longitude), residfarPLUTO: num(p.residfar),
    existing: { bldgclass: p.bldgclass, bldgarea: num(p.bldgarea), unitsres: num(p.unitsres), yearbuilt: num(p.yearbuilt), numfloors: num(p.numfloors) },
  };
}

function ringArea(r) { let a = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) a += (r[j][0] + r[i][0]) * (r[j][1] - r[i][1]); return Math.abs(a) / 2; }
const mpArea = (mp) => mp.reduce((s, poly) => s + poly.reduce((t, ring, k) => t + (k ? -1 : 1) * ringArea(ring), 0), 0);

/** Split-lot portions by intersecting the lot polygon with DCP zoning district polygons (State Plane ft, EPSG 2263). */
export async function splitPortions(bbl, clipper) {
  if (!clipper) throw new Error("no polygon clipper loaded");
  const lot = await getJSON(`${SOURCES.plutoGeom}?${qs({ where: `BBL=${bbl}`, outFields: "BBL", returnGeometry: true, outSR: 2263, f: "json" })}`);
  const g = lot.features?.[0]?.geometry;
  if (!g) throw new Error("lot polygon not found");
  const xs = g.rings.flat().map((p) => p[0]), ys = g.rings.flat().map((p) => p[1]);
  const env = { xmin: Math.min(...xs), ymin: Math.min(...ys), xmax: Math.max(...xs), ymax: Math.max(...ys), spatialReference: { wkid: 2263 } };
  const zs = await getJSON(`${SOURCES.zoning}?${qs({ geometry: JSON.stringify(env), geometryType: "esriGeometryEnvelope", inSR: 2263, spatialRel: "esriSpatialRelIntersects", outFields: "*", returnGeometry: true, outSR: 2263, f: "json" })}`);
  const lotPoly = [g.rings];
  const acc = {};
  for (const f of zs.features || []) {
    const key = Object.keys(f.attributes).find((k) => k.toUpperCase() === "ZONEDIST");
    const d = String(f.attributes[key] || "").toUpperCase();
    const inter = clipper.intersection(lotPoly, [f.geometry.rings]);
    const a = mpArea(inter);
    if (a > 1) acc[d] = (acc[d] || 0) + a;
  }
  const portions = Object.entries(acc).map(([district, area]) => ({ district, area: Math.round(area) })).sort((a, b) => b.area - a.area);
  if (!portions.length) throw new Error("no zoning polygons intersect the lot");
  return { portions, source: "DCP ZoningDistricts x MapPLUTO lot polygon (EPSG 2263)" };
}

const ABBR = { AVENUE: "AVE", STREET: "ST", BOULEVARD: "BLVD", PLACE: "PL", ROAD: "RD", PARKWAY: "PKWY", TERRACE: "TER", COURT: "CT", DRIVE: "DR",
  LANE: "LN", EXPRESSWAY: "EXPY", SQUARE: "SQ", EAST: "E", WEST: "W", NORTH: "N", SOUTH: "S", SAINT: "ST", AV: "AVE" };
export function normStreet(s) {
  return String(s || "").toUpperCase().replace(/[^A-Z0-9 ]/g, " ").replace(/\b(\d+)(ST|ND|RD|TH)\b/g, "$1")
    .split(/\s+/).filter(Boolean).map((t) => ABBR[t] || t).join(" ");
}
const streetOf = (address) => { const m = String(address || "").toUpperCase().match(/^[\d\-]+[A-Z]?\s+(.*)$/); return normStreet(m ? m[1] : address); };
const widthFt = (w) => { const n = String(w || "").match(/\d+(\.\d+)?/g); return n ? Math.max(...n.map(Number)) : null; };

/** Mapped street width of the frontage street (and any cross street, for corner lots), from the DCM. */
export async function streetWidths(lot) {
  if (!lot.lat || !lot.lng) throw new Error("no lot coordinates");
  const j = await getJSON(`${SOURCES.dcm}?${qs({ geometry: `${lot.lng},${lot.lat}`, geometryType: "esriGeometryPoint", inSR: 4326, distance: 260,
    units: "esriSRUnit_Foot", spatialRel: "esriSpatialRelIntersects", outFields: "Street_NM,Streetwidth,Feat_Type", returnGeometry: false, f: "json" })}`);
  const want = streetOf(lot.address);
  const segs = (j.features || []).map((f) => ({ name: f.attributes.Street_NM, norm: normStreet(f.attributes.Street_NM), width: widthFt(f.attributes.Streetwidth) }))
    .filter((s) => s.width);
  const front = segs.filter((s) => s.norm === want);
  const cross = segs.filter((s) => s.norm !== want);
  const fw = front.length ? Math.max(...front.map((s) => s.width)) : null;
  const cw = cross.length ? Math.max(...cross.map((s) => s.width)) : null;
  return { street: front[0]?.name || want, frontWidth: fw, crossStreet: cross.sort((a, b) => b.width - a.width)[0]?.name || null, crossWidth: cw,
           matched: !!front.length, source: "DCP Digital City Map (mapped width)" };
}

/** Is the lot point inside a Mandatory Inclusionary Housing area? */
export async function inMIH(lot) {
  if (!lot.lat || !lot.lng) return undefined;
  const j = await getJSON(`${SOURCES.mih}?${qs({ geometry: `${lot.lng},${lot.lat}`, geometryType: "esriGeometryPoint", inSR: 4326,
    spatialRel: "esriSpatialRelIntersects", outFields: "*", returnGeometry: false, f: "json" })}`);
  const f = (j.features || [])[0];
  return f ? { inMIH: true, attrs: f.attributes } : { inMIH: false };
}
