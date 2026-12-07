// Job 10 acceptance (Muse 2026-12-06, parking amendment applied): base numbers unchanged; only added lines, ranges and bands are new.
import { brief } from "../engine/brief.mjs";
let fails = 0; const check = (n, name, ok, detail = "") => { console.log(`${ok ? "PASS" : "FAIL"}  ${n}. ${name}${detail ? "  — " + detail : ""}`); if (!ok) fails++; };
{ const b = brief(["2031120018"]), r = b.row, md = b.md;
  check(1, "771 E 182 base break-even $284.45 unchanged", r.recycle_breakeven_psf === 284.45, `$${r.recycle_breakeven_psf}`);
  check(1, "771 E 182 requirement block: 44 required, fit at grade and shortfall stated", /BINDS: 44 spaces required.*fit at grade.*shortfall \d+/.test(md), (md.match(/BINDS:[^\n]*/) || [""])[0].slice(0, 120));
  check(1, "771 E 182 verdict line carries the parking qualifier in-line", /Verdict: STRONG \(break-even excludes parking: 44 required/.test(md));
  check(1, "771 E 182 no parking cost in uses (no Nikko figure)", !/parking at Nikko/.test(md)); }
{ const b = brief(["2028640021"]), r = b.row, md = b.md;
  check(2, "1337 Inwood base break-even $277.16 unchanged", r.recycle_breakeven_psf === 277.16, `$${r.recycle_breakeven_psf}`);
  check(2, "1337 Inwood E-442 flagged with its requirements and OER fees", /\(E\) designation 2028640021: E-442/.test(md) && /\$1,325 per phase/.test(md));
  check(2, "1337 Inwood remediation range: high-end math or MISSING (no figure invented)", /MISSING: remediation cost range/.test(md) || /runs at the HIGH end/.test(md)); }
{ const b = brief(["2040620023"]), r = b.row, md = b.md;
  check(3, "Poplar base break-even $286.75 unchanged", r.recycle_breakeven_psf === 286.75, `$${r.recycle_breakeven_psf}`);
  check(3, "Poplar stress band printed (a / b / c) with the floor test", /Stress band .*\(a\) perm \+100bps .*\(b\) exit cap \+50bps .*\(c\) both/.test(md), `cap $${r.be_stress_cap}, both $${r.be_stress_both}, DSCR-sized $${r.be_dscr_base} / perm-stress $${r.be_dscr_perm_stress}`);
  check(3, "Poplar stress-fragile flag set only if (c) breaks $200", (r.stress_fragile === "Y") === (r.be_stress_both !== "" && r.be_stress_both < 200)); }
{ const md = brief(["2028390081"]).md;
  check(4, "terms template reads 'cash terms at or under $2,000,000, financed above'", /cash terms at or under \$2,000,000, financed above/.test(md) && !/financed terms at or under/.test(md)); }
console.log(fails ? `JOB 10: ${fails} FAILED` : "JOB 10 ACCEPTANCE PASS (parts 1-3 and the template fix; part 4 pack template, part 6 market check MISSING until a comp pull is sourced)");
process.exit(fails ? 1 : 0);
