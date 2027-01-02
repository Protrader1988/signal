// Job 10 acceptance (Muse 2026-12-06, parking amendment applied): base numbers unchanged; only added lines, ranges and bands are new.
import { brief } from "../engine/brief.mjs";
let fails = 0; const check = (n, name, ok, detail = "") => { console.log(`${ok ? "PASS" : "FAIL"}  ${n}. ${name}${detail ? "  — " + detail : ""}`); if (!ok) fails++; };
{ const b = brief(["2031120018"]), r = b.row, md = b.md;
  check(1, `771 E 182: offer-letter basis retired (Nikko LA4, Dec 13); economics run at the $120/BSF top of the offer range as a max-payable test (offer ladder, Jan 2, 2027): recycle break-even ${r.recycle_breakeven_psf}/SF (was $255.69 on the letter price); no verdict`, r.price_basis === "NO ACTUAL PRICE" && r.recommendation === "NO ACTUAL PRICE" && typeof r.recycle_breakeven_psf === "number" && /Economics below are run at the \$120\/BSF top of the offer range/.test(md), `$${r.recycle_breakeven_psf}`);
  check(1, "771 E 182 requirement block: 46 required on the verified tax-map lot (31,158 SF, Muse Dec 17; was 44 on the MapPLUTO lot), fit at grade and shortfall stated", /BINDS: 46 spaces required.*fit at grade.*shortfall \d+/.test(md), (md.match(/BINDS:[^\n]*/) || [""])[0].slice(0, 120));
  check(1, "771 E 182 verdict line carries the parking qualifier in-line (46 required on the verified lot)", /Verdict: \w[\w ]* \(break-even excludes parking: 46 required/.test(md));
  check(1, "771 E 182 no parking cost in uses (no Nikko figure)", !/parking at Nikko/.test(md)); }
{ const b = brief(["2028640021"]), r = b.row, md = b.md;
  check(2, `1337 Inwood: offer-letter basis retired (Nikko LA4, Dec 13); economics at the $120/BSF top of the offer range: recycle break-even ${r.recycle_breakeven_psf}/SF (was $216.04 on the letter price); no verdict`, r.price_basis === "NO ACTUAL PRICE" && r.recommendation === "NO ACTUAL PRICE" && typeof r.recycle_breakeven_psf === "number" && /Economics below are run at the \$120\/BSF top of the offer range/.test(md), `$${r.recycle_breakeven_psf}`);
  check(2, "1337 Inwood E-442 flagged with its requirements and OER fees", /\(E\) designation 2028640021: E-442/.test(md) && /\$1,325 per phase/.test(md));
  check(2, "1337 Inwood remediation range: high-end math or MISSING (no figure invented)", /MISSING: remediation cost range/.test(md) || /runs at the HIGH end/.test(md)); }
{ const b = brief(["2040620023"]), r = b.row, md = b.md;
  check(3, `Poplar: offer-letter basis retired (Nikko LA4, Dec 13); economics at the $120/BSF top of the offer range: recycle break-even ${r.recycle_breakeven_psf}/SF (was $192.58 on the letter price); no verdict`, r.price_basis === "NO ACTUAL PRICE" && r.recommendation === "NO ACTUAL PRICE" && typeof r.recycle_breakeven_psf === "number" && /Economics below are run at the \$120\/BSF top of the offer range/.test(md), `$${r.recycle_breakeven_psf}`);
  check(3, "Poplar stress band printed (a / b / c) with the floor test", /Stress band .*\(a\) perm \+100bps .*\(b\) exit cap \+50bps .*\(c\) both/.test(md), `perm $${r.be_stress_perm}, cap $${r.be_stress_cap}, both $${r.be_stress_both}`);
  check(3, "Poplar STRESS-FRAGILE only when the base clears $200 and (c) breaks it (base now below the floor: not fragile, BELOW BUILD FLOOR)", (r.stress_fragile === "Y") === (r.recycle_breakeven_psf >= 200 && r.be_stress_both !== "" && r.be_stress_both < 200)); }
{ const md = brief(["2028390081"]).md;
  check(4, "terms template reads 'cash terms at or under $2,000,000, financed above'", /cash terms at or under \$2,000,000, financed above/.test(md) && !/financed terms at or under/.test(md)); }
{ const b = brief(["2031120018"]), md = b.md;
  check(6, "10460 1BR cell flagged MISSING: 771 E 182 1BR rests on the payment standard", /x 1BR at \$2,696\/mo: payment standard \$2,696.*market check MISSING: market check \(ZIP 10460 1BR cell is flagged MISSING/.test(md));
  check(6, "10460 studio market-capped at $2,525", /x 0BR at \$2,525\/mo MARKET-CAPPED/.test(md)); }
{   const md = brief("2029080031_2029080033_2029080034_2029080035_2029080037".split("_")).md;
  check(6, "10457 corrected medians used (studio $2,497 INVERTED-FLAGGED, 1BR $2,175, 2BR $2,808)", /0BR at \$2,497\/mo MARKET-CAPPED.*INVERTED-FLAGGED/.test(md) && /1BR at \$2,175\/mo MARKET-CAPPED/.test(md) && /2BR at \$2,808\/mo MARKET-CAPPED/.test(md)); }
console.log(fails ? `JOB 10: ${fails} FAILED` : "JOB 10 ACCEPTANCE PASS (parts 1-3 and the template fix; part 4 pack template, part 6 market check live on market_rents.csv)");
process.exit(fails ? 1 : 0);
