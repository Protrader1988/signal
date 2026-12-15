// BOUNTY diligence pack (Job 10 Part 4). Fires per deal when it goes live: an owner reply or accepted letter
// (letters_log.csv STATUS replied / accepted / in_negotiation / live) or a row in bounty/inbox/live_deals.csv (Nikko marking a deal live).
// Each item carries its source and a status: PULLED (from the snapshot, with its date), ORDERED, or MISSING.
// Nothing is estimated. Items that need a paid pull or a professional engagement are listed for Nikko's go, cost left to the vendor quote.
//   node bounty/engine/diligence.mjs              packs for every live deal (none live = writes nothing, says so)
//   node bounty/engine/diligence.mjs --demo BBL   the template filled for one BBL, labeled TEMPLATE DEMO (the deal is not live)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { _data } from "./brief.mjs";
import { writeAtomic, stageDir, commitDir } from "../guard/safeio.mjs";   // Dec 15: outputs replaced atomically, folders staged and swapped
const { S, M, parties, docsByBBL, status, EDES, inbox } = _data();
const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "data", "diligence");
const d10 = (x) => String(x || "").slice(0, 10);
const acrisThru = M.acris_master?.publisher_release || "?";
const LIVE_STATES = /^(replied|accepted|in_negotiation|live|under_contract)$/i;

export function liveDeals() {
  const out = new Map();
  for (const r of inbox("live_deals.csv")) if (r.bbl) out.set(r.bbl, { trigger: r.trigger || "marked live by Nikko", since: r.live_since, by: r.marked_by || "Nikko" });
  for (const l of inbox("letters_log.csv")) { const st = ((l.notes || "").match(/STATUS\s+([a-z_]+)/i) || [])[1]; if (l.bbl && st && LIVE_STATES.test(st)) out.set(l.bbl, { trigger: `letter ${st}`, since: l.date, by: "letters_log.csv" }); }
  return out;
}

const ITEM = (name, st, source, detail, go) => ({ name, st, source, detail, go });
export function pack(bbl, live, demo = false) {
  const p = S.pluto.get(String(bbl)); if (!p) return null;
  const ctx = S.context.get(String(bbl)) || {};
  const docs = (docsByBBL.get(String(bbl)) || []).slice().sort((a, b) => (a.recorded_datetime || "").localeCompare(b.recorded_datetime || ""));
  const deed = docs.filter((d) => String(d.doc_type).startsWith("DEED")).pop();
  const grantee = deed ? (parties.get(deed.document_id) || []).filter((x) => x.party_type === "2").map((x) => x.name).join("; ") : "";
  const after = (d) => !deed || (d.recorded_datetime || "") >= (deed.recorded_datetime || "");
  const encumb = docs.filter((d) => after(d) && /^(MTGE|AGMT|ASPM|SAT|UCC|LIS|LP|JUDG|FTL|ESMT|DECL|PREL|M&CON|CORRM|SPRD)/.test(String(d.doc_type)));
  const st = status.get(String(bbl));
  const entityish = /\b(LLC|INC|CORP|L\.?P\.?|COMPANY|CO\b|ASSOC|TRUST)\b/i.test(grantee), estateish = /\b(ESTATE|EXEC|EXECUTOR|ADMIN|DECEASED|HEIRS|TRUSTEE)\b/i.test(grantee);
  const yb = +p.YearBuilt || 0, bc = p.BldgClass || "";
  const triggers = [
    ctx.e_designation ? `(E) designation ${ctx.e_designation}${EDES.get(String(bbl)) ? " (" + EDES.get(String(bbl)) + ")" : ""}` : "",
    /^(G|F|E)/.test(bc) ? `building class ${bc} (garage / factory / warehouse use)` : "",
    yb && yb < 1978 ? `built ${yb}: pre-1978 lead paint and asbestos survey before demolition` : "",
    ctx.flood_zone && ctx.flood_zone !== "X" ? `FEMA flood zone ${ctx.flood_zone}` : "",
    /^V/.test(bc) ? `vacant land (class ${bc}): fill and prior-use history unknown` : "",
  ].filter(Boolean);
  const items = [
    ITEM("Title and liens (recorded)", "PULLED", `ACRIS Open Data (${acrisThru})`,
      `last deed ${deed ? `${d10(deed.document_date || deed.recorded_datetime)} doc ${deed.document_id} to ${grantee}` : "none in the extract"}; ${encumb.length} instruments recorded since it: ${encumb.map((d) => `${d.doc_type} ${d10(d.recorded_datetime)}${+d.document_amt ? " $" + (+d.document_amt).toLocaleString() : ""}`).join("; ") || "none"}`, ""),
    ITEM("Full title and lien search (title report)", "MISSING", "title company", "Recordings after the ACRIS good-through date, unrecorded liens, municipal searches", "PAID PULL: awaiting Nikko's go; cost per the title company's quote (not estimated)"),
    ITEM("Tax arrears and tax lien status", "MISSING", "NYC DOF property tax bill / account balance; DOF tax lien sale lists (NYC Open Data)", "not pulled into the snapshot", "free public lookup: pull when the deal goes live"),
    ITEM("DOB permits (filed / approved)", "PULLED", `DOB BIS + DOB NOW approved permits (snapshot ${d10(M.dob?.extracted_utc)})`, "see the brief's watcher line; open permits read from the snapshot", ""),
    ITEM("DOB, ECB / OATH and HPD violations", "MISSING", "NYC Open Data: DOB Violations, ECB Violations, HPD Housing Maintenance Code Violations", "not in the snapshot", "free public data: pull when the deal goes live"),
    ITEM("Certificate of occupancy status", "MISSING", "DOB BIS / DOB NOW certificate of occupancy records", `existing ${bc || "?"} ${(+p.BldgArea || 0).toLocaleString()} SF, ${+p.UnitsRes || 0} residential units, built ${yb || "?"} (MapPLUTO)`, "free public record: pull when the deal goes live"),
    ITEM("Utility capacity: sewer and water", "MISSING", "NYC DEP (site connection proposal / sewer availability)", "", "PROFESSIONAL: engineer's DEP inquiry; awaiting Nikko's go; cost per the engineer's quote"),
    ITEM("Utility capacity: electric and gas", "MISSING", "Con Edison (service and load letters)", "", "PROFESSIONAL: Con Ed new-business request; awaiting Nikko's go"),
    ITEM("Geotech desktop read (soil, rock, groundwater)", "MISSING", "published data: USDA NRCS Web Soil Survey; USGS bedrock geology; NYS DEC / USGS groundwater", "not pulled", "free published data: pull when the deal goes live; borings are a professional engagement for Nikko's go"),
    ITEM("Phase I ESA trigger list", "PULLED", `snapshot (MapPLUTO, DCP (E) designations, FEMA NFHL; ${d10(M.pluto?.extracted_utc)})`, triggers.length ? triggers.join("; ") : "no trigger in the snapshot records (spill and BCP data not in the snapshot yet)", "Phase I ESA itself: PROFESSIONAL, awaiting Nikko's go"),
    ITEM("Seller entity and authority", entityish || estateish ? "MISSING" : "PULLED", entityish ? "NYS Department of State corporation and business entity database" : "ACRIS deed grantee", `owner of record: ${grantee || p.OwnerName || "?"}${estateish ? " · estate / trust language: probate or trustee authority check needed (Surrogate's Court)" : ""}${entityish ? " · entity status and signatory authority not pulled" : ""}`, entityish || estateish ? "free public lookup: pull when the deal goes live" : ""),
  ];
  const head = [`# BOUNTY diligence pack: ${p.Address} · BBL ${bbl}`, "",
    demo ? "> TEMPLATE DEMO: this deal is NOT live. The pack fires on an owner reply, an accepted letter, or Nikko marking the deal live." : `> LIVE since ${live.since || "?"} (${live.trigger}, ${live.by})`, "",
    `Generated ${new Date().toISOString().slice(0, 16).replace("T", " ")} UTC · ledger: ${st ? st.status + " " + (st.status_date || "") : "no status.csv row"} · nothing in this pack is estimated`, ""];
  const body = items.map((it, i) => `## ${i + 1}. ${it.name}\n\n- Status: ${it.st}\n- Source: ${it.source}${it.detail ? `\n- Record: ${it.detail}` : ""}${it.go ? `\n- Next: ${it.go}` : ""}`).join("\n\n");
  const goList = items.filter((x) => /PAID|PROFESSIONAL/.test(x.go)).map((x) => `- ${x.name}: ${x.go}`);
  return head.join("\n") + body + `\n\n## For Nikko's go\n\n${goList.join("\n")}\n`;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const a = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
  if (a[0] === "--demo") { const md = pack(a[1], null, true); writeAtomic(path.join(OUT, `_template_demo_${a[1]}.md`), md); console.log(`template demo written for ${a[1]}`); }
  else { const L = liveDeals(); if (!L.size) console.log("no live deal (no owner reply, accepted letter or live_deals.csv row): no pack written");
    for (const [b, live] of L) { const md = pack(b, live); if (md) { writeAtomic(path.join(OUT, `${b}.md`), md); console.log(`pack written: ${b} (${live.trigger})`); } } }
}
