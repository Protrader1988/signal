# 265 E 181st St (BBL 2031490153): input reconciliation, Dec 24, 2026

Two inputs the underwriting lane needs for this lot: (A) which tax-map lot area governs, 6,763 SF as filed or 6,803.7 SF as measured; (B) whether the R7-1 qualifying affordable housing FAR splits wide/narrow the way the standard tier does. Both are answered from source below. All reads Dec 24, 2026, online routes only.

## Part A: DTM lot-area reconciliation

### What the tax map supports today

The i38t-6if2 record for BBL 2031490153 was pulled fresh for this memo (one record, one ring, four vertices, the same polygon the Dec 24 strip measurement used). Its area:

- EPSG:2263 (NY Long Island State Plane, US survey feet): **6,803.70 SF**
- Geodesic area on the WGS84 ellipsoid: 6,803.8 SF
- EPSG:6539 (NAD83(2011) NY Long Island, feet): 6,803.7 SF

Three computations now agree on the same figure: the Dec 24 zoning review's independent recomputation (about 6,804 SF), the Dec 24 strip measurement (6,803.7 SF), and this fresh pull (6,803.70 SF). Socrata's dataset metadata for i38t-6if2 shows rows last updated Dec 1, 2026, so the polygon has not changed between any of the Dec 24 reads.

### Where 6,763 came from, and why it does not reproduce

The filed 6,763 SF is the Dec 24 daily listing search's own geometry output (hidden_files/run-2026-12-24/geom_areas.json records "2031490153": 6763), carried from there into the staged rows and everything filed from them. That run's log does not record the method its geometry step used.

Every standard route from the current polygon was tested against 6,763, and none lands on it:

- Projections: EPSG:2263 and EPSG:6539 give 6,803.7; UTM Zone 18N gives 631.72 sq m (about 6,800 SF); geodesic gives 6,803.8; an equirectangular approximation gives 6,803.9.
- Coordinate rounding before projecting: 7 decimal places 6,802.4; 6 places 6,799.7; 5 places 6,627.0; 4 places 6,551.4.
- The Socrata GeoJSON export of the same record carries identical full-precision coordinates and the same 6,803.7 SF.

Conclusion: 6,763 is not a projection effect, not a rounding effect at any tested precision, and not a dataset vintage effect (the dataset has been static since Dec 1, 2026 and three computations from it agree). It is an unreproducible figure produced inside that one run, most consistent with an undocumented computation or an intermediate generalized copy whose source the run did not log. The cause is named as undetermined on the record rather than guessed further; what is determined is that the source the figure cites, i38t-6if2, does not support it.

### Verdict and effect of the correction

The tax map supports **6,803.7 SF**. The filed governing figure of 6,763 SF should be corrected to **6,804 SF** (whole-SF rounding of the measured figure). PLUTO's 6,280 SF remains background only and does not govern.

Effect on the filed strip basis (wide strip measured by direct intersection in the Dec 24 strip measurement: 6,371.71 SF inside the strip at FAR 4.00, 431.98 SF beyond it at FAR 3.44; the proportional method at the 0.936 strip share gives 26,971 BSF, within 2 SF of the intersection method):

| Figure | As filed (6,763 SF) | Corrected (6,803.7 SF) | Change |
|---|---|---|---|
| Lawful BSF (strip basis) | 26,811 | 26,973 | +162 |
| Lawful units (BSF / 680, ZR §23-52) | 39 | 39 (39.67, rounds down) | none |
| Ask $/BSF at $1,950,000 | $72.73 | $72.29 | lower |
| works_at_120 | $3,217,320 | $3,236,760 | +$19,440 |
| works_at_125 | $3,351,375 | $3,371,625 | +$20,250 |
| works_at_100 | $2,681,100 | $2,697,300 | +$16,200 |
| works_at_80 | $2,144,880 | $2,157,840 | +$12,960 |

The verdict is unchanged (PASS, OFFERABLE band) and the unit count is unchanged. For completeness, the superseded narrow-only basis on the corrected area would be 6,803.7 x 3.44 = 23,405 BSF, against 23,265 as originally filed.

## Part B: R7-1 qualifying affordable housing FAR, narrow vs wide

Source: ZR §23-22, "Maximum Floor Area Ratio for R6-R12 Districts," zr.planning.nyc.gov, last amended 12/5/2024, read Dec 24, 2026. The two R7-1 rows, with the table's footnotes:

- Row: "R7A, R7-1 (footnote 1), R7-2 (footnote 1): Standard residences 4.00; Qualifying affordable housing or qualifying senior housing 5.01."
- Row: "R7-1, R7-2: Standard residences 3.44; Qualifying affordable housing or qualifying senior housing 5.01."
- Footnote 1: "For zoning lots, or portions thereof, located within 100 feet of a wide street."
- Footnote 2 (attached to R8's affordable figure only, not to any R7-1 figure): "Outside of Mandatory Inclusionary Housing areas, for zoning lots, or portions thereof, located within 100 feet of a wide street, containing UAP developments or qualifying senior housing."

### Reading

The wide/narrow split in R7-1 lives in the standard column only. The footnote-1 row raises the standard FAR to 4.00 for the portion of the lot within 100 ft of a wide street; the general row's 3.44 governs the portion beyond it. That is the split the filed rows already use.

The affordable column prints **5.01 in both rows**, and no footnote attaches to the affordable figure in either row. Stated plainly, as the task asked: **the table gives a single qualifying affordable housing figure for R7-1, 5.01, with no wide/narrow split.** It applies to the whole zoning lot, inside and outside the 100 ft strip alike.

### What that means for the strip split

The UAP tier does not strip-split. The Dec 24 zoning review's application of 5.01 to the whole lot was the correct treatment under the table, not an approximation waiting on a narrow figure; there is no narrow affordable figure to apply to the 431.98 SF beyond the strip.

UAP figures on both lot bases:

| Basis | UAP BSF (lot x 5.01) | UAP units (BSF / 680, ZR §23-52) |
|---|---|---|
| Filed lot 6,763 SF | 33,883 | 50 (49.83, rounds up) |
| Corrected lot 6,803.7 SF | 34,087 | 50 (50.13, rounds down) |

The affordable unit count is 50 on either basis.

## Net effect for the underwriting lane

Two of the named open items on 265 E 181st St close with this memo: the lot-area conflict resolves to the measured tax-map figure (correct the governing area to 6,804 SF; BSF 26,973; units unchanged at 39), and the UAP tier is priced on a verified basis (FAR 5.01 on the whole lot by the table's own terms; 34,087 BSF and 50 units on the corrected area). The remaining gates on the site are unchanged and are not addressed here: the deed check and broker voice confirmation.
