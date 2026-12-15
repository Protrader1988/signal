// Dec 15 replace rule, JavaScript side: an output is written to a temp file beside it and renamed over it only when the
// write completes (rename is atomic on one filesystem). A crash mid-write leaves the prior file byte-identical.
import fs from "node:fs";
import path from "node:path";

export function writeAtomic(p, data, opts) {
  const dir = path.dirname(path.resolve(p));
  fs.mkdirSync(dir, { recursive: true });
  const tmp = path.join(dir, `.tmp-${path.basename(p)}.${process.pid}.${Date.now()}`);
  try { fs.writeFileSync(tmp, data, opts); fs.renameSync(tmp, p); }
  catch (e) { try { fs.rmSync(tmp, { force: true }); } catch {} throw e; }
}

// A clean staging folder beside `final`; `final` is not touched until commitDir.
export function stageDir(final) {
  const stg = final.replace(/\/$/, "") + ".staging";
  fs.rmSync(stg, { recursive: true, force: true });   // a staging folder left by a crashed run, never the live folder
  fs.mkdirSync(stg, { recursive: true });
  return stg;
}

// Swap `final`.staging in after checks: not empty, and not more than 25% (and at least 20 files) smaller than the folder
// it replaces. On a failed check the staging folder is dropped, `final` stays byte-identical, and the call throws.
export function commitDir(final, what = "files", allowShrink = false) {
  const stg = final.replace(/\/$/, "") + ".staging";
  const n = fs.readdirSync(stg).length, o = fs.existsSync(final) ? fs.readdirSync(final).length : 0;
  let err = null;
  if (n === 0 && o > 0) err = `the rebuild produced no ${what} (the folder held ${o})`;
  else if (!allowShrink && n < o && o - n >= 20 && (o - n) / o > 0.25) err = `the rebuild holds ${n} ${what} against ${o} with no named reason`;
  if (err) { fs.rmSync(stg, { recursive: true, force: true }); throw new Error(`REPLACE GUARD: ${final} kept unchanged; ${err}`); }
  const prev = final.replace(/\/$/, "") + ".prev";
  fs.rmSync(prev, { recursive: true, force: true });
  if (fs.existsSync(final)) fs.renameSync(final, prev);
  fs.renameSync(stg, final);
  fs.rmSync(prev, { recursive: true, force: true });
  return n;
}
