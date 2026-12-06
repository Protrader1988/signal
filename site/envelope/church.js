// BOUNTY church rule (Nikko, Dec 6 2026; supersedes the flat ban). Church-owned or church-use parcels are HELD:
// visible on the map's church layer, excluded from targets, the finder and letters, UNLESS both limbs are verified and
// flagged in bounty/inbox/church_cleared.csv:
//   (a) buildability definite: verified at the 90%+ standard, no landmark, variance or special-permit blocker
//   (b) availability: listed for sale or demonstrably on the market (an operating congregation's active site never is)
// A cleared lot carries the flag CHURCH-CLEARED wherever it appears.
export function churchState(bbl, isChurch, cleared) {
  if (!isChurch) return { state: "none", target: true };
  const c = cleared?.get?.(String(bbl));
  const ok = c && /^y/i.test(c.buildability_verified || "") && /^y/i.test(c.availability_verified || "");
  return ok ? { state: "CHURCH-CLEARED", target: true, note: `cleared ${c.verified_date || ""}: ${c.evidence || ""}`.trim() }
            : { state: "CHURCH-HELD", target: false, note: c ? `held: ${!/^y/i.test(c.buildability_verified || "") ? "buildability not verified" : ""}${!/^y/i.test(c.buildability_verified || "") && !/^y/i.test(c.availability_verified || "") ? "; " : ""}${!/^y/i.test(c.availability_verified || "") ? "availability not verified" : ""}` : "held: church-owned / church-use; needs verified buildability AND availability (church_cleared.csv)" };
}
