// Job 9 Part B acceptance: subsidy route on 1720 Boone Ave (B2), 860-870 E 147th St (B2), 1074 University Ave (B1 485-x case).
// Every program parameter sourced; unsourced = MISSING and the stack does not price.
import { brief } from "../engine/brief.mjs";
import { SP } from "../engine/subsidy.mjs";
let fails = 0; const check = (n, name, ok, detail = "") => { console.log(`${ok ? "PASS" : "FAIL"}  ${n}. ${name}${detail ? "  — " + detail : ""}`); if (!ok) fails++; };
// 0. parameters: every program block names a source; every null is a documented MISSING
for (const [k, v] of Object.entries(SP)) if (typeof v === "object" && !Array.isArray(v) && !["bcp", "pilot"].includes(k)) check(0, `params ${k} carries a source`, !!v.source, (v.source || "").slice(0, 70));
check(0, "485-x wage floor rate escalated to 2026-12-07: $40 x 1.025^2 = $42.025", Math.abs(SP["485x"].wage.rate_on_2026_12_07 - 40 * 1.025 * 1.025) < 1e-9);
const sec = (md) => { const i = md.indexOf("## 7"); return md.slice(i, md.indexOf("\n## 8", i)); };
{ const md = sec(brief(["2030150019"]).md);
  check(1, "1720 Boone: 485-x-only and UAP+485-x stacks price; UAP applies the 20%-at-40% deep band (AFA 10,000 SF+)", /485-x only \(standard tier\): 77 units.*recycle break-even \$/.test(md) && /UAP \+ 485-x.*20% of AFA at 40%.*recycle break-even \$/.test(md));
  check(1, "1720 Boone: LIHTC stacks list blockers and do not price (no 4% HPD line under 120 units; equity price MISSING)", /4% LIHTC.*does not price \(HPD NCF sizes 4% subsidy for 120\+ units only/.test(md) && /9% LIHTC.*does not price/.test(md));
  check(1, "1720 Boone: route verdict names the best stack in one line", /SUBSIDY ROUTE \(Job 9\): BEST: UAP \+ 485-x/.test(md), (md.match(/SUBSIDY ROUTE[^\n]*/) || [""])[0].slice(0, 140)); }
{ const md = sec(brief(["2026000096", "2026000099", "2026000100"]).md);
  check(2, "860-870 E 147th: MIH mandatory (Options 1 and 3), no standard-tier-only stack", /MIH Option 1 \+ 485-x/.test(md) && /MIH Option 3 \+ 485-x/.test(md) && !/485-x only \(standard tier\)/.test(md));
  check(2, "860-870 E 147th: 108 units trips the 485-x wage floor (cost MISSING, does not price); the 99-unit variant prices and names the trade-off", /at 108 units, §485-x 3\(a\)/.test(md) && /built to 99 units: 99 units.*recycle break-even/.test(md) && /fewer units/.test(md));
  check(2, "860-870 E 147th: verdict names the best stack and says whether it clears", /SUBSIDY ROUTE \(Job 9\): (BEST|NO STACK CLEARS)/.test(md), (md.match(/SUBSIDY ROUTE[^\n]*/) || [""])[0].slice(0, 160)); }
{ const md = sec(brief(["2025260048"]).md);
  check(3, "1074 University (B1 485-x case): 485-x Option B prices at 20% / avg 80% AMI from the HPD AMR table (verified lot 2,361 SF, Dec 17: 12 standard-tier units: 8,122 / 680 = 11.94, rounds up per ZR §23-52)", /485-x only \(standard tier\): 12 units on 8,122 SF.*20\.0% affordable at 485-x \(avg 80%\).*Option B/.test(md));
  check(3, "1074 University: the verdict names the best priced stack (verified lot: UAP + 485-x on the affordable tier; none clears the $200 floor at 17 units)", /NO STACK CLEARS: best is UAP \+ 485-x \(affordable tier\)/.test(md)); }
console.log(fails ? `JOB 9: ${fails} FAILED` : "JOB 9 PART B ACCEPTANCE PASS");
process.exit(fails ? 1 : 0);
