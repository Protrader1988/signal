// Job 1 acceptance: the engine reproduces the Phase 1 values from the Bronx SNAPSHOT with every network source off.
//   node bounty/envelope/snapshot.test.mjs
import path from "node:path";
import { fileURLToPath } from "node:url";
import { analyze, wideShareOf } from "../../site/envelope/engine.js";
import { loadSnapshotNode } from "../../site/envelope/snapshot_nyc.js";

// network off: any fetch is a test failure
globalThis.fetch = async (u) => { throw new Error(`NETWORK CALL ATTEMPTED: ${u}`); };

const HERE = path.dirname(fileURLToPath(import.meta.url));
const S = await loadSnapshotNode(path.join(HERE, "..", "snapshot"));
let fail = 0;
const check = (name, ok, detail) => { console.log(`${ok ? "PASS" : "FAIL"}  ${name}${detail ? "  — " + detail : ""}`); if (!ok) fail++; };
const run = (lots) => analyze(lots, { inMIH: lots.some((l) => l.mih?.inMIH) });
const byAddress = (re) => [...S.pluto.values()].filter((p) => re.test(String(p.Address || "").toUpperCase())).map((p) => String(p.BBL));

// 0. manifest complete: every Job 1 dataset present, OK, non-empty, dated
const need = ["pluto", "lot_geom", "ztld", "dob", "acris_legals", "acris_master", "acris_parties", "fema_zones", "fema_panels", "dof",
              "zoning_districts", "dcm_streets", "e_designations", "context"];
for (const k of need) {
  const e = S.manifest.datasets[k] || {};
  check(`0. manifest: ${k}`, e.status === "OK" && e.rows > 0 && e.extracted_utc && e.publisher && e.publisher_release && e.sha256,
        `${e.status || "MISSING"} · ${e.rows ?? 0} rows · release ${e.publisher_release || "?"} · extracted ${e.extracted_utc || "?"}`);
}

// 1. 1337 Inwood Ave — 76,430 SF / 96 units
{
  const l = S.lot("2028640021"); const t = run([l]).result.tiers.std;
  check("1. 1337 Inwood Ave 76,430 SF std", t.zfa === 76430, `${t.zfa} (${l.zonedist}, ${l.lotArea} SF, ${l.wideSource})`);
  check("1. 1337 Inwood Ave 96 units @795", t.unitsDesign795 === 96, `${t.unitsDesign795}`);
}
// 2. 121 E 169th St — CONFLICT NAMED (Dec 6, 2026): the pipeline's 25,284 SF / 31 units assumed a narrow street.
//    The official City Map (DCP Digital City Map) maps East 169th Street at 80 ft, a WIDE street (ZR §12-10: 75 ft or more),
//    and the whole 84-ft-deep lot is within 100 ft of it, so §23-22 footnote 1 gives R8 7.20 standard
//    (8.64 qualifying affordable: the lot is outside MIH areas, fn 2). 4,200 x 7.20 = 30,240 SF / 38 units @795.
//    The narrow-street arithmetic (4,200 x 6.02 = 25,284) is still asserted, as a fixture, in acceptance.test.mjs.
{
  const l = S.lot("2028390081"); const s = run([l]); const t = s.result.tiers.std;
  check("2. 121 E 169th St read as a wide street from the City Map snapshot", l.wide === true, l.wideSource);
  check("2. 121 E 169th St 30,240 SF std (R8 wide-street row)", t.zfa === 30240, `${t.zfa} · pipeline 25,284 was narrow-street`);
  check("2. 121 E 169th St 38 units @795 (pipeline said 31)", t.unitsDesign795 === 38, `${t.unitsDesign795}`);
  check("2. 121 E 169th St affordable tier 36,288 (8.64, outside MIH)", s.result.tiers.uap.zfa === 36288, `${s.result.tiers.uap.zfa}`);
  check("2. 121 E 169th St: 7.20 labeled as the STANDARD tier's wide-street row (site attribute), affordable tier labeled UAP / not MIH",
        /^standard · wide-street row/.test(t.basis) && /UAP \(lot not in an MIH area\)/.test(s.result.tiers.uap.basis), `${t.basis} | ${s.result.tiers.uap.basis}`);
  check("2. 121 E 169th St narrow-street arithmetic still 25,284", analyze([{ ...l, wide: false, streetInfo: { ...(l.streetInfo || {}), frontWidth: 60 } }]).result.tiers.std.zfa === 25284, "fixture (front street set to a verified 60 ft)");
}
// 3. R6 reads 2.20 / 3.90 — every narrow-street R6 lot in the snapshot, never 2.43
{
  let n = 0, bad = [];
  for (const p of S.pluto.values()) {
    if (p.ZoneDist1 !== "R6" || p.ZoneDist2) continue;
    const l = S.lot(p.BBL); if (!l.lotArea || wideShareOf(l, l.depth || 0) > 0) continue;   // Dec 17 rulings: no verified-wide frontage of any kind
    const f = analyze([l]).lots[0].portions[0].far; n++;
    if (f.std !== 2.2 || f.uap !== 3.9) bad.push(`${p.BBL} ${f.std}/${f.uap}`);
  }
  check(`3. R6 2.20 / 3.90 on all ${n} single-district R6 lots with no verified-wide frontage (front, corner cross or through rear)`, n > 0 && !bad.length, bad.slice(0, 5).join(", "));
}
// 4. 458 Southern Blvd — 42,120 SF, M half zero
{
  const l = S.lot("2026000030"); const s = run([l]);
  const m = s.lots[0].portions.find((p) => /^M/.test(p.raw));
  check("4. 458 Southern split from GIS", !!l.portions && l.portions.length === 2, (l.portions || []).map((p) => `${p.district} ${Math.round(p.area)}`).join(" / ") + ` · ${l.portionSource}`);
  check("4. 458 Southern M portion contributes zero", m && m.zfa.std === 0, m ? m.rule : "no M portion");
  check("4. 458 Southern 42,120 SF std (±0.5%)", Math.abs(s.result.tiers.std.zfa - 42120) <= 0.005 * 42120, `${s.result.tiers.std.zfa}`);
}
// 6. E 180th St assemblage (745 / 747 / 749) — 31,358 SF
{
  const bbls = ["745", "747", "749"].map((n) => byAddress(new RegExp(`^${n} E(AST)? 180(TH)? ST`))[0]);
  const lots = bbls.map((b) => b && S.lot(b));
  check("6. E 180th lots found in snapshot", lots.every(Boolean), bbls.join(", "));
  if (lots.every(Boolean)) {
    const s = run(lots);
    check("6. E 180th assemblage 31,358 SF std", s.result.tiers.std.zfa === 31358,
          `${s.result.tiers.std.zfa} · ${s.lots.map((x) => `${x.bbl} ${x.zfa.std}`).join(", ")} · ${lots[0].wideSource}`);
  }
}
console.log(fail ? `\n${fail} FAILED` : "\nJOB 1 ACCEPTANCE PASS: manifest complete; Phase 1 values reproduced from the snapshot with the network off");
process.exit(fail ? 1 : 0);
