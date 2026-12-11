# Person-check resolution, wave 2 — Peekskill & New Rochelle (2026-12-10)

Applies the wave-1 findings (person-check-exhaustion-wave1-2026-12-10.md) to
the full queues in Claude's derived layers (repo Protrader1988/signal,
snapshot parcels_derived.csv for each town). Every queued parcel was run
through the routes below, in the order stated, on 2026-12-10 from the shell
against the live county service snapshots captured in wave 1. No basis label
is upgraded: a parcel resolved by one depiction says so, and inference says
inference with its measured accuracy.

Deliverables in this folder:
- peekskill-resolution.csv — all 1,107 queued parcels
- new-rochelle-resolution.csv — all 1,767 queued parcels
Resolved rows carry district + basis; remainder rows carry district blank,
basis REMAINDER, and a named reason. These CSVs are the delivery for Claude;
the derived layers themselves are unchanged until he applies them.

=====================================================================
METHOD
=====================================================================
County depiction: Westchester County GIS "Zoning_ecode" AGOL feature
service (org wcgis), point-in-polygon at each parcel's centroid (county
parcel-layer lon/lat). District spellings were compared in canonical form
(spacing/hyphenation stripped) so the known variants (county "W - F1" =
sheet WF-1, "R1 - 7.5" = R1-7.5, etc.) count as the agreements they are;
output spellings are the town layers' own.

Contiguity inference: adjacency approximated by centroid Delaunay
triangulation over the county parcel centroids (the wave-1 proxy method).
A queued parcel is inferred only when ALL its adjacent parcels that carry a
DERIVED assignment in Claude's layer share one district, AND the county
depiction does not contradict the inferred value (county silent or in
agreement). Where county and inference conflict, the parcel stays in the
remainder. Measured leave-one-out accuracy of this test (wave 1):
Peekskill 98.29% (3,109 of 3,163 inferred), New Rochelle 99.74%
(9,736 of 9,761 inferred). Inference is labeled INFERENCE wherever used and
is never merged into the evidence counts.

=====================================================================
PEEKSKILL — queue 1,107 (795 ambiguous sheet colors + 312 no sheet fill;
the split lot 32.8-5-12 rides inside the 1,107 and resolved EVIDENCE:
county agrees with the sheet plurality read WF-1 over WF-2)
=====================================================================
RECONCILIATION: 1,107 = 692 EVIDENCE + 312 COUNTY DEPICTION + 19 INFERENCE
+ 84 REMAINDER.

EVIDENCE — 692. Ambiguous-color parcels where the county Zoning_ecode value
matches one of the sheet's two candidate reads: 369 match the plurality
read, 323 match the second read (the weaker half of the set, per wave 1).
Basis note that rides with every one of these rows: for Peekskill the
county layer and the city layer share lineage (the City's "Peekskill Zoning
Map" service is the county Generalized Zoning schema, all YEARUPDATED
2023), so this is agreement of two depictions from one lineage, NOT two
independent sources. It is labeled EVIDENCE on the strength of the two
depictions agreeing, with that lineage caveat stated, and it is the best
resolution the digital record offers for these parcels.
(Wave 1 counted 693 candidate matches; the per-parcel run here lands on
692 — one parcel's county value reaches a candidate only through a
spelling the canonical comparison does not equate. The CSV is the
parcel-level record and governs.)

COUNTY DEPICTION — 312. The no-fill parcels: the county layer assigns all
312, and that single depiction is the whole basis — labeled COUNTY
DEPICTION, never evidence. Districts: WF-PRD 167, PRD 92, R-4 48, R-1C 2,
R-1A 1, C-1 1, C-3 1. Property classes (county parcel layer, printed in the
CSV): 237 class 210 (one-family homes), 72 class 411 (apartment buildings),
1 class 311, 1 class 461, 1 class 330 — real, mostly improved residential
tax lots sitting inside the PRD / WF-PRD / R-4 tint areas the sheet fills
as one wash, which is why the color sampler read no fill. PRD and WF-PRD
are discretionary districts, so these assignments close the parcels for
queue purposes without touching any as-of-right envelope; the 48 R-4
parcels are the only subset whose district feeds an envelope, and R-4
there rests on this single depiction until a second one agrees.

INFERENCE — 19 net-new. Unanimous DERIVED neighbors, county not
contradicting (Peekskill contiguity accuracy 98.29%, labeled). The gross
unanimous-neighbor count in wave 1 was 555; nearly all of those parcels
were already resolved by the evidence and county-depiction routes above,
leaving 19 that only inference reaches.

REMAINDER — 84 (the surviving Peekskill fetch queue, every parcel listed
in the CSV with its reason):
- conflict: 83 — the county value matches neither sheet candidate (a third
  value; genuine three-way disagreement between the depictions), with no
  unanimous-neighbor tiebreak the county does not contradict.
- margin: 1 — sheet color below the acceptance line, no county coverage at
  the centroid, no unanimous neighbors.
This is above wave 1's 0-60 estimate because that estimate credited the
high-DPI rescan lever (up to ~105 parcels at margin >= 5) as if run; the
rescan is an unexecuted pipeline estimate, not a result, and no parcel here
was resolved on it. The rescan, run through Claude's own derive pipeline,
remains the named next route for the 83 conflict parcels' color margins —
but note wave 1's finding that the ambiguity is in the legend ink itself
(R-1A/R-3 swatches 24.2 RGB units apart, R-1B/R-1C 14.9), so the rescan is
a small lever, not a referee. These 84 are named fetch items with this
exhaustion log attached, not a person-check class.

=====================================================================
NEW ROCHELLE — queue 1,767 (1,766 PERSON CHECK + the 1 CR-1 special case)
=====================================================================
RECONCILIATION: 1,767 = 1,266 EVIDENCE + 139 COUNTY DEPICTION + 72
INFERENCE + 290 REMAINDER.

EVIDENCE — 1,266, in three parts:
- County depiction agrees with the derived candidate: 1,170 (including the
  CONFLICT-pair parcels where the county matches one side of the pair).
  Unlike Peekskill, the county compilation is a genuinely separate
  depiction from the City's 2020 map, and wave 1 measured it agreeing with
  97.2% of covered DERIVED parcels — a strong corroborator here.
- The 94-parcel "Ord. 2024-193 area" hold, re-based on codified sources:
  92 parcels. The hold existed only because the ordinance exhibit was not
  in hand. The Dec 10 leftovers hunt put both sources in hand: Ord.
  2024-193's exhibit (Dec 3, 2024 Council packet, Attachment 2) rezones
  exactly three parcels, and the DO-8 boundary is codified at
  §331-175.08G (Ord. 2024-191) with its district map extracted. Parcels the
  ordinance did not touch keep their 2020-map candidate as their base
  district — that is the codified record, basis EVIDENCE. (DO-8 is an
  overlay; membership reads off the §331-175.08G map in Claude's re-base.
  This resolution settles the base district the queue was holding.)
- Ord. 2024-193's three parcels themselves — Block 1401, Lots 23, 24, 25
  (printkeys 5-1401-0023/-0024/-0025) — resolved to NB, basis EVIDENCE
  (codified). Lot 25 sat inside the 94-parcel hold; Lots 23-24 sat in the
  purity queue. All three carried R2-7.0 candidates, which the ordinance
  supersedes.
- CR-1 special case: 1 parcel (5-1556-0158, 25 Mayflower Ave) resolved to
  CR-1, basis EVIDENCE — CR-1 is a live codified district at §331-69
  (college-related uses; the mapped parcel is Iona's, Ord. #81 of 2002)
  even though it is absent from the §331-5 list.
One further parcel in the 94-hold, 5-1401-0008 (19 Lincoln Ave), reads NA
on both the 2020 map and the county depiction; it is resolved NA (no
district) inside the county-agreement count above.

COUNTY DEPICTION — 139. Parcels with no derived candidate (the "no labeled
face" set) that the county layer covers: the county value is the only
depiction, labeled as such, single source.

INFERENCE — 72 net-new. Unanimous DERIVED neighbors, county not
contradicting (New Rochelle contiguity accuracy 99.74%, labeled). Wave 1's
gross unanimous count was 398; the evidence and county routes absorbed
most of them before inference was reached.

REMAINDER — 290 (the surviving New Rochelle fetch queue, every parcel
listed in the CSV with its reason):
- county-vs-candidate conflict: 169 — the county depiction and the derived
  candidate disagree, with no tiebreak available that the county does not
  contradict. Includes the purity >=95% near-clean map reads whose county
  value conflicts: those reads are the SAME source as the derivation, so
  they are not counted as a resolution here — accepting them is a
  standards decision for Claude's pack, not new evidence.
- shoreline no-coverage: 118 — no county polygon covers the parcel
  centroid (shoreline/edge parcels) and no unanimous-neighbor tiebreak.
- no labeled face: 3 — the last of the 147-parcel unlabeled-face set not
  reached by the county or inference routes.
Named next routes for this remainder (already standing, not person
checks): (1) the live-browser enumeration of the City's GIS / Open Data
catalog (newrochelleny.gov/gis, /open-data) — the one route wave 1 could
not reach from the shell, being run separately; a City-published zoning
service, if the catalog holds one, is a second depiction for exactly
these parcels; (2) a targeted high-DPI label re-render of the specific
2020-map faces (Claude pipeline), aimed at the no-labeled-face set and the
conflict parcels' face labels.

=====================================================================
WHAT THIS CLOSES
=====================================================================
Peekskill: 1,107 -> 84 named remainder (92.4% resolved digitally).
New Rochelle: 1,767 -> 290 named remainder (83.6% resolved digitally).
Neither queue survives as a person-check class. The remainders are named
fetch items, each parcel listed with its reason and its next route, with
the wave-1 + wave-2 exhaustion logs attached. Basis labels are exact:
EVIDENCE means two depictions (or a codified source) agree; COUNTY
DEPICTION means one depiction only; INFERENCE means contiguity with the
measured accuracy printed; nothing was upgraded to close a count.
