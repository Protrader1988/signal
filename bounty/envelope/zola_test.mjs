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
