// Geography rule pack loader (Job 13, item 6). A geography plugs in as data: bounty/rules/<id>.json.
// Select with BOUNTY_GEO (default "bronx"). Engine code reads paths, filters and screens from here, never hard-coded.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
export const REPO = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
const id = process.env.BOUNTY_GEO || "bronx";
export const PACK = JSON.parse(fs.readFileSync(path.join(REPO, "bounty", "rules", `${id}.json`), "utf8"));
if (PACK.status !== "LIVE" && !process.env.BOUNTY_ALLOW_DRAFT) throw new Error(`rule pack ${id} is ${PACK.status}: not live (see bounty/rules/NEW_GEOGRAPHY_CHECKLIST.md)`);
export const SNAP = path.join(REPO, PACK.parcel_layer.snapshot_dir);
export const ADDR_INDEX = path.join(REPO, PACK.parcel_layer.address_index);
export const TOWN_RE = new RegExp(PACK.parcel_layer.town_regex, "i");
export const ADDR_SUFFIX_RE = new RegExp(PACK.parcel_layer.address_suffix_regex);
export const BBL_PREFIX = PACK.parcel_layer.bbl_prefix;
