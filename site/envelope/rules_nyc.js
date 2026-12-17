// BOUNTY Envelope Engine — NYC rule tables (Zoning Resolution as amended by City of Yes, 12/5/2024).
// Data only. Every value carries the ZR section it comes from; the engine copies that citation onto
// each figure it reports. Source checked against zr.planning.nyc.gov, Dec 2026.

export const SRC = {
  far: "ZR §23-22",
  height: "ZR §23-432",
  setback: "ZR §23-433",
  coverage: "ZR §23-362",
  rear: "ZR §23-342",
  rearShallow: "ZR §23-342 (shallow lot)",
  rearEquiv: "ZR §23-343",
  corner: "ZR §23-344",
  duf: "ZR §23-52",
  wide: "ZR §12-10 (wide street: 75 ft or more)",
  equiv: "ZR §35-23 / §34-112 (residential district equivalent)",
  mx: "ZR §123-60 (MX: residential per paired R district)",
  parkITZ: "ZR §25-211",
  parkOTZ: "ZR §25-222",
  parkBGTZ: "ZR §25-232",
  r6: "ZR §23-22 (R6 2.20 / 3.90; MapPLUTO residfar 2.43 is pre-reform and not used)",
};

// ZR §23-22. [standard FAR, qualifying affordable / UAP FAR]. `wide` = row for portions within 100 ft of a wide street.
export const FAR = {
  R6:   { narrow: [2.20, 3.90], wide: [3.00, 3.90] },
  R6A:  [3.00, 3.90], "R6-1": [3.00, 3.90], R7B: [3.00, 3.90],
  R6B:  [2.00, 2.40],
  R6D:  [2.50, 3.00], "R6-2": [2.50, 3.00],
  R7A:  [4.00, 5.01],
  "R7-1": { narrow: [3.44, 5.01], wide: [4.00, 5.01] },
  "R7-2": { narrow: [3.44, 5.01], wide: [4.00, 5.01] },
  R7D:  [4.66, 5.60],
  R7X:  [5.00, 6.00], "R7-3": [5.00, 6.00],
  R8A:  [6.02, 7.20], R8X: [6.02, 7.20],
  R8:   { narrow: [6.02, 7.20], wide: [7.20, 8.64] },
  R8B:  [4.00, 4.80],
  R9A:  [7.52, 9.02], R9: [7.52, 9.02],
  R9D:  [9.00, 10.80], R9X: [9.00, 10.80], "R9-1": [9.00, 10.80],
  R10A: [10.00, 12.00], R10X: [10.00, 12.00], R10: [10.00, 12.00],
  R11:  [12.00, 15.00], R12: [15.00, 18.00],
  // R1-R5 (ZR §23-21): FAR only; envelope geometry for R1-R5 (§23-42) is not modelled in Phase 1.
  R5:   [1.50, 2.00], R5A: [1.50, 2.00], R5B: [1.50, 2.00], R5D: [2.00, 2.00],
  R4:   [1.00, 1.50], R4A: [1.00, 1.50], R4B: [1.00, 1.50], "R4-1": [1.00, 1.50],
};
export const LOW_DENSITY = /^R[1-5]/;

// ZR §23-432: [min base, max base, max height] for standard and qualifying affordable (UAP) buildings, feet.
// `wide` row applies within 100 ft of a wide street, `narrow` beyond (table footnotes 1 and 2).
const H = (minB, b, h, qb, qh) => ({ std: { minBase: minB, base: b, height: h }, uap: { minBase: minB, base: qb, height: qh } });
export const HEIGHT = {
  R6:   { wide: H(40, 65, 75, 65, 95), narrow: H(30, 45, 55, 65, 85) },
  R6A:  H(40, 65, 75, 65, 95), "R6-1": H(40, 65, 75, 65, 95),
  R6B:  H(30, 45, 55, 45, 65),
  R6D:  H(30, 45, 65, 55, 75), "R6-2": H(30, 45, 65, 55, 75),
  R7A:  H(40, 75, 85, 85, 115),
  "R7-1": { wide: H(40, 75, 85, 85, 115), narrow: H(40, 65, 75, 85, 105) },
  "R7-2": { wide: H(40, 75, 85, 85, 115), narrow: H(40, 65, 75, 85, 105) },
  R7B:  H(40, 65, 75, 65, 95),
  R7D:  H(60, 85, 105, 95, 125),
  R7X:  H(60, 95, 125, 105, 145), "R7-3": H(60, 95, 125, 105, 145),
  R8A:  H(60, 95, 125, 105, 145),
  R8B:  H(55, 65, 75, 85, 95),
  R8X:  H(60, 95, 155, 105, 175),
  R8:   { wide: H(60, 95, 135, 105, 145), narrow: H(60, 85, 115, 105, 145) },
  R9A:  { wide: H(60, 105, 145, 135, 185), narrow: H(60, 95, 135, 135, 185) },
  R9:   { wide: H(60, 105, 145, 135, 185), narrow: H(60, 95, 135, 135, 185) },
  R9D:  H(60, 125, 175, 155, 215), "R9-1": H(60, 125, 175, 155, 215),
  R9X:  { wide: H(105, 125, 175, 155, 215), narrow: H(60, 125, 165, 155, 215) },
  R10:  { wide: H(60, 155, 215, 155, 235), narrow: H(60, 125, 185, 155, 235) },
  R10X: { wide: H(60, 155, 215, 155, 235), narrow: H(60, 125, 185, 155, 235) },
  R10A: { wide: H(125, 155, 215, 155, 235), narrow: H(60, 125, 185, 155, 235) },
  R11:  H(60, 155, 255, 155, 325),
  R12:  H(60, 155, 325, 155, 395),
};

// ZR §23-433: setback above the base, measured from the street wall.
export const SETBACK = { wide: 10, narrow: 15 };

// ZR §23-362 (R6-R12): maximum lot coverage.
export const COVERAGE = { interior: 0.80, through: 0.80, corner: 1.00 };

// ZR §23-342 / §23-343 / §23-344.
export const REAR = {
  narrowLotWidth: 40,          // lots under 40 ft wide (attached/semi-detached): 30 ft at every height
  low: 20, high: 30, split: 75, // otherwise 20 ft at or below 75 ft, 30 ft above
  shallowDepth: 95, shallowRate: 0.5, shallowMin: 10,   // pre-12/15/1961 shallow interior lots
  throughMinDepth: 110,        // through lots under 110 ft deep: no rear yard equivalent
  throughLow: 40, throughHigh: 60, throughFull: 190, throughMin: 20,
};

// ZR §23-52 (City of Yes): dwelling unit factor 680 in every district; units = BSF / 680, a fraction >= 0.75 rounds up (units.js).
// 795 SF is a design-scenario average gross unit size only, never an as-of-right divisor (Nikko, Dec 17).
export const DUF = 680;
export const PLANNING_SF_PER_UNIT = 795;
export const FLOOR_TO_FLOOR = 10;   // stated assumption (spec §3.2)
export const WIDE_STREET_FT = 75;   // ZR §12-10
export const WIDE_REACH_FT = 100;   // §23-22 / §23-432 footnote 1

// Residential district equivalents for commercial districts (ZR §35-23 / §34-112).
export const EQUIV = {
  "C1-6": "R7-2", "C2-6": "R7-2", "C1-6A": "R7A", "C2-6A": "R7A", "C1-7": "R8", "C2-7": "R9", "C1-7A": "R8A",
  "C2-7A": "R9A", "C2-7X": "R9X", "C1-8": "R9", "C2-8": "R10", "C1-8A": "R9A", "C1-8X": "R9X", "C1-9": "R10",
  "C1-9A": "R10A", "C2-8A": "R10A", "C3": "R3-2", "C3A": "R3A", "C4-1": "R5", "C4-2": "R6", "C4-3": "R6",
  "C4-2A": "R6A", "C4-3A": "R6A", "C4-4": "R7-1", "C4-4A": "R7A", "C4-4D": "R8A", "C4-4L": "R7A", "C4-5": "R7-2",
  "C4-5A": "R7A", "C4-5D": "R7D", "C4-5X": "R7X", "C4-6": "R10", "C4-6A": "R10A", "C4-7": "R10", "C4-7A": "R10A",
  "C5-1": "R10", "C5-1A": "R10A", "C5-2": "R10", "C5-2A": "R10A", "C5-3": "R10", "C5-5": "R10",
  "C6-1": "R7-2", "C6-1A": "R6", "C6-2": "R8", "C6-2A": "R8A", "C6-3": "R9", "C6-3A": "R9A", "C6-3D": "R9D",
  "C6-3X": "R9X", "C6-4": "R10", "C6-4A": "R10A", "C6-4X": "R10X", "C6-5": "R10", "C6-6": "R10", "C6-7": "R10",
};

// Parking (ZR §25-2x): share of dwelling units, and the waiver (spaces) below which none are required.
// Qualifying affordable units: 0 in the Inner and Outer Transit Zones.
export const PARKING = {
  ITZ: { label: "Inner Transit Zone", cite: "ZR §25-211", std: () => 0, aff: () => 0, waiver: () => 0 },
  OTZ: { label: "Outer Transit Zone", cite: "ZR §25-222",
    std: (d) => /^R6|^R7-[12]$/.test(d) ? 0.25 : /^R7/.test(d) ? 0.15 : 0.12,
    aff: () => 0,
    waiver: (d, lot) => (/^R7-[23]$|^R(8|9|10|11|12)/.test(d) && lot <= 10000) ? Infinity
      : /^R6|^R7-1$|^R7-2$|^R7A$|^R7B$/.test(d) ? 15 : /^R7/.test(d) ? 25 : /^R8/.test(d) ? 30 : /^R9/.test(d) ? 40 : 50 },
  BGTZ: { label: "Beyond Greater Transit Zone", cite: "ZR §25-232",
    std: (d, lot) => /^R6/.test(d) ? 0.5
      : /^R7-[23]$|^R(8|9|10|11|12)/.test(d) ? (lot <= 10000 ? 0 : lot <= 15000 ? (/^R7/.test(d) ? 0.30 : 0.20) : (/^R7/.test(d) ? 0.5 : 0.4))
      : (lot <= 10000 ? 0.30 : 0.5),
    aff: (d) => /^R6/.test(d) ? 0.25 : 0.12,
    waiver: (d) => /^R6|^R7-1$|^R7B$/.test(d) ? 10 : 15 },
};
