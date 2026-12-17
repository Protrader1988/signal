// Dwelling-unit count, the platform rule (Nikko, Dec 17, 2026), from ZR §23-52 as amended by City of Yes (adopted Dec 5, 2024):
// LAWFUL MAX = maximum residential floor area on the zoning lot (per the applicable §23-22 FAR tier) / 680, a fraction of
// 0.75 or more rounding UP. 680 is the only dwelling unit factor in the ZR (the pre-CoY 680/740/790 table is superseded).
// §23-52 does not apply in the §12-10 special density areas (Manhattan Core, Manhattan Community Districts 1-8, the Special
// Downtown Brooklyn District), to qualifying senior housing or to specified conversions: those print "no §23-52 cap" and are
// never forced through a divisor. Rooming units and one- and two-family residences are outside §§23-50 ff. (§23-51).
// A DESIGN count (a modeled mix, plate or average gross unit size such as 795 SF) is a design assumption, never the
// as-of-right count; it uses the same 0.75 round-up so no unit figure on the platform truncates.
export const DUF = 680;
export const DESIGN_SF_PER_UNIT = 795;   // a design-scenario average gross unit size, never an as-of-right divisor
export const CITE = "ZR §23-52 (BSF / 680, a fraction of 0.75 or more rounds up)";
export function roundUnits(x) { if (!(x > 0)) return 0; const f = Math.floor(x); return x - f >= 0.75 - 1e-9 ? f + 1 : f; }
export function lawfulUnits(bsf) { return roundUnits(bsf / DUF); }
export function designUnits(bsf, sf = DESIGN_SF_PER_UNIT) { return roundUnits(bsf / sf); }
// §12-10 special density areas: Manhattan (borough 1) Community Districts 101-108, or the Special Downtown Brooklyn District
export function specialDensity({ bbl, cd, spdist } = {}) {
  const b = String(bbl || ""), c = +cd || 0, s = String(spdist || "").toUpperCase();
  if (b[0] === "1" && c >= 101 && c <= 108) return "§12-10 special density area (Manhattan Community District " + (c - 100) + "): no §23-52 cap";
  if (/^DB\b|DOWNTOWN BROOKLYN/.test(s)) return "§12-10 special density area (Special Downtown Brooklyn District): no §23-52 cap";
  return null;
}
