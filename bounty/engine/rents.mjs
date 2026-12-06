// BOUNTY brief rents (Job 8, Nikko 2026-12-06): the ONLY rent source for briefs is bounty/inbox/rent_schedule.csv.
// Each figure at the finest granularity its source publishes, for the property's exact ZIP. Never estimated, interpolated,
// or carried across bands, bedroom counts, administrators or ZIPs: a cell the schedule lacks is MISSING.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parseCSV } from "../../site/envelope/snapshot_nyc.js";
const ROWS = parseCSV(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "inbox", "rent_schedule.csv"), "utf8"));
export const ADMINS = {
  CityFHEPS: { source: "HRA DSS", program: "CityFHEPS payment standard", table: "HRA DSS CityFHEPS payment standards (DSS-8r)", gran: () => "citywide (HRA publishes one schedule)" },
  NYCHA: { source: "NYCHA", program: "Section 8 payment standard (new rentals and transfers)", table: "NYCHA Section 8 voucher payment standards", gran: () => "citywide (NYCHA discontinued its ZIP exception standards 2026-07-01)" },
  HPD: { source: "HPD", table: "HPD Section 8 payment standards (ps-and-eps-values.pdf; HPD's latest published schedule is 2024-01-01, none newer as of 2026-12-06)" },
};
export const AFF_TABLES = { "HPD AMR 2025": "Affordable Monthly Rents (AMI page table headed 2025)", "HOME-LIHTC 2026": "HOME & LIHTC maximum rent" };
const BR = (b) => { b = String(b).toUpperCase().replace(/\s/g, ""); return b === "STUDIO" ? "0BR" : b; };
const pick = (f) => ROWS.filter(f);
/** Voucher payment standard for one bedroom type at a ZIP from a named administrator: { rent, table, granularity, effective, doc } or { missing }. */
export function voucher(admin, bedrooms, zip) {
  const A = ADMINS[admin]; if (!A) return { missing: `administrator "${admin || "not named"}" is not CityFHEPS, NYCHA or HPD ("Section 8" alone is not a source)` };
  const b = BR(bedrooms);
  if (admin === "HPD") {
    const zipRows = pick((r) => r.source === "HPD" && /Exception Payment Standard/.test(r.program) && r.zip === String(zip));
    const inEPS = zipRows.length > 0;
    const r = inEPS ? zipRows.find((x) => x.bedrooms === b) : pick((x) => x.source === "HPD" && /Metro Area base/.test(x.program) && x.bedrooms === b)[0];
    const gran = inEPS ? `ZIP ${zip} (HPD Exception Payment Standard)` : `Metro Area base (ZIP ${zip} is not in HPD's 138-ZIP EPS table)`;
    if (!r) return { missing: `${A.table} publishes no ${b} figure at ${gran}` };
    return { rent: +r.monthly_rent_usd, table: A.table, granularity: gran, effective: r.effective_date, doc: r.source_doc };
  }
  const r = pick((x) => x.source === A.source && x.program === A.program && x.bedrooms === b && !x.zip)[0];
  if (!r) return { missing: `${A.table} publishes no ${b} figure` };
  return { rent: +r.monthly_rent_usd, table: A.table, granularity: A.gran(zip), effective: r.effective_date, doc: r.source_doc };
}
/** AMI-band rent limit for one bedroom type from a named HPD table. */
export function amiRent(tableKey, band, bedrooms) {
  const prog = AFF_TABLES[tableKey]; if (!prog) return { missing: `affordable table "${tableKey || "not named"}" is not one of: ${Object.keys(AFF_TABLES).join(", ")}` };
  const b = BR(bedrooms), bandN = String(band || "").replace(/\s*AMI/i, "").replace("%", "") + "% AMI";
  const r = pick((x) => x.source === "HPD" && x.program === prog && x.ami_band === bandN && x.bedrooms === b)[0];
  if (!r) return { missing: `HPD ${prog} publishes no ${b} figure at ${bandN}` };
  return { rent: +r.monthly_rent_usd, table: `HPD ${prog}`, granularity: "citywide (HPD publishes one NYC table)", effective: r.effective_date, doc: r.source_doc };
}
/** "0BR:2;1BR:5;2BR:4" -> [["0BR",2],["1BR",5],["2BR",4]] */
export const parseMix = (s) => String(s || "").split(/[;|]/).map((t) => t.trim()).filter(Boolean).map((t) => { const [b, n] = t.split(":"); return [BR(b), +n]; });
