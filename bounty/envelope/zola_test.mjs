// ZL1-ZL4: ZoLa layer join acceptance (Muse spec relayed 2026-12-12).
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { loadSnapshotNode } from "../../site/envelope/snapshot_nyc.js";
import { SNAP } from "../rules/pack.mjs";
import { makeZola } from "../engine/zola.mjs";
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const S = await loadSnapshotNode(path.dirname(SNAP), path.basename(SNAP));
const Z = makeZola(SNAP, S, S.manifest.datasets);
const ok = (c, m) => console.log(`${c ? "PASS" : "FAIL"}  ${m}`);
if (!Z.ready) { ok(false, "ZL0 zola snapshot dataset present (zola_layers.csv.gz)"); process.exit(0); }
const H = JSON.parse(fs.readFileSync(path.join(ROOT, "rules", "zola_hand_reads.json"), "utf8")).reads;
const listOf = (b) => (Z.layers([b])[0].split(": ").slice(1).join(": ") || "").split("; ").filter((x) => x && x !== "none");
// ZL1: 1720 Boone prints exactly ZoLa's five, in ZoLa's order, plus a context block
const boone = listOf("2030150019");
ok(JSON.stringify(boone) === JSON.stringify(H["2030150019"].layers), `ZL1 1720 Boone Ave prints exactly ${boone.join(", ") || "nothing"} (ZoLa: ${H["2030150019"].layers.join(", ")})`);
const ed = Z.layers(["2030150019"]).find((l) => l.includes("Environmental Designation:"));
ok(!!ed && !/not found/.test(ed), `ZL1 Boone E-designation carries hxm3-23vy detail: ${ed ? ed.trim().slice(0, 160) : "missing"}`);
const ctx = Z.context(["2030150019"]);
ok(ctx.length === 3 && /^ZAP projects/.test(ctx[0]) && /^DOB NOW/.test(ctx[1]) && /R6A|R7X/.test(ctx[2]), `ZL1 Boone context block: ${ctx[2].slice(0, 160)}`);
// ZL2: 500 Gerard's MIH resolves to a printed value with source
const mih = Z.layers(["2023500034"]).find((l) => l.startsWith("MIH:"));
ok(!!mih && /^MIH: (IN|OUT) per DCP MIH Areas/.test(mih), `ZL2 500 Gerard Ave ${mih}`);
// ZL3: regression sample against hand-checked ZoLa reads
for (const [b, r] of Object.entries(H)) { if (b === "2030150019") continue; const got = listOf(b); ok(JSON.stringify(got) === JSON.stringify(r.layers), `ZL3 ${r.address} (${b}): ${got.join(", ") || "none"} vs ZoLa ${r.layers.join(", ")}`); }
// ZL4: gaps are named, never silent; ZFA always printed
const g = S.manifest.datasets.zola?.gaps || [];
ok(Z.layers(["2030150019"]).some((l) => /ZFA not evaluated/.test(l)), `ZL4 ZFA line printed; ${g.length} named source gap(s)${g.length ? ": " + g.join(" | ").slice(0, 300) : ""}`);
// ZL5 (a): geodatabase cross-check against hand reads of ZoLa's own tables (carto queries, 2026-12-13)
const L = (b) => Z.layers([b]);
const am = (b) => (L(b).find((l) => l.startsWith("Adopted zoning map amendments")) || "");
ok(/LOWER CONCOURSE \(ULURP 090303zmx, effective 2009-06-30/.test(am("2023500034")) && /970463zmx/.test(am("2023500034")), `ZL5 500 Gerard amendments match ZoLa's dcp_zoning_map_amendments (090303zmx 2009-06-30, 970463zmx, 870498zmx): ${am("2023500034").slice(0, 200)}`);
ok(/100310zmx, effective 2011-10-05/.test(am("2030150019")), `ZL5 1720 Boone amendment 100310zmx (2011-10-05) matches ZoLa's table`);
ok(L("2030150019").some((l) => /^Limited Height District: none/.test(l)), "ZL5 Limited Height: ZoLa's dcp_limited_height_districts has no polygon in the Bronx (hand query 2026-12-13); the Manhattan check lot 36 E 67 St reads LH-1A there, outside this snapshot");
ok(L("2030150019").some((l) => /geodatabase cross-check: districts R7A 9\d\.\d%; R7X/.test(l) && /DISAGREES/.test(l)), "ZL5 Boone split lot (R7A/R7X in the geodatabase, R7A in MapPLUTO) prints its disagreement");
// ZL6 (b): Appendix F
ok(L("2023500034").some((l) => /^Appendix F \(IHDA\): DETERMINED: WITHIN \(Lower Concourse/.test(l)), "ZL6 500 Gerard prints its Appendix F determination (IHDA: within Lower Concourse)");
{ const R = fs.readFileSync(path.join(path.dirname(SNAP), "appendix_f_register.csv"), "utf8").trim().split("\n").slice(1); const un = R.filter((x) => /,UNRESOLVED$/.test(x)).length; ok(R.length > 0, `ZL6 Appendix F register bounty/snapshot/appendix_f_register.csv: ${R.length} rows, ${un} UNRESOLVED`); }
// ZL7 (c): E-designation satisfaction
{ const t = L("2030150019").join("\n");
  ok(/E-277: Hazardous Materials NOT SATISFIED, Air Quality NOT SATISFIED, Noise NOT SATISFIED/.test(t) && /OER SPEED E-277( \w+)?: no Final NOS date/.test(t) && !/ACRIS/.test(t.split("E-designation satisfaction")[1] || ""), "ZL7 1720 Boone E-277: hazmat, air and noise NOT SATISFIED; OER Final NOS null; no ACRIS line"); }
// ZL8 (c): every live brief carrying an (E) prints a satisfaction line, and none is left unsearched
{ const dir = path.join(ROOT, "data", "briefs"); const fl = fs.readdirSync(dir).filter((f) => f.endsWith(".md")).map((f) => fs.readFileSync(path.join(dir, f), "utf8"));
  const e = fl.filter((t) => /Environmental Designation/.test(t)); const sat = e.filter((t) => /E-designation satisfaction \(per component\): .*(SATISFIED|NOT SATISFIED)/.test(t) && /E-designation satisfaction cross-check: OER SPEED/.test(t)); const ns = fl.filter((t) => /E-designation satisfaction: (NOT SEARCHED|NOT DETERMINED|NO SATISFACTION RECORDED)/.test(t)).length;
  ok(e.length > 0 && sat.length === e.length && ns === 0, `ZL8 live briefs with an (E): ${e.length}; with per-component lines and OER cross-check: ${sat.length}; undetermined or ACRIS-based: ${ns}`); }
