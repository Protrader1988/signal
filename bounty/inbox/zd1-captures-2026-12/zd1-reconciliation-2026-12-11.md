# ZD1 Reconciliation — the five basis-check jobs, firsthand portal data (Dec 11, 2026, late evening)

Status: awaiting Muse verification (self-label cap). Sources: Muse's own DOB NOW Public Portal captures, Dec 11, 2026, 22:48–23:09 EST (full captures in zd1-portal-captures-2026-12.md), reconciling zd1-basis-check-2026-12-11.md and filings-miss-diagnosis-2026-12-11.md against the filers' own filed numbers. This memo SUPERSEDES the basis check's "over-claim" framing for the four low-density jobs.

## The corrected headline

The mechanism behind all five filings is ZONING-LOT ASSEMBLY plus the CURRENT-LAW density tier — UAP in R7-1 (Barker), the QUALIFYING RESIDENTIAL SITE (QRS) tier in R4A/R5 (the other four, R5D has no uplift). Every filed FAR sits just under its tier cap: 4.83 vs 5.01; 1.92 vs 2.00; 1.93 vs 2.00; 1.86 vs 2.00; 1.48 vs 1.50. That is a deliberate playbook, not over-claiming. The live question per job is no longer "does a basis exist" but "does the claimed zoning lot and the QRS conditions hold up in review" — which is what DOB's process is now testing, job by job.

The basis check's errors, for the record: (1) it priced each job on its HOME tax lot only, missing the claimed multi-lot zoning lots on 4 of 5 jobs; (2) its merger test used PLUTO ownername matching, which cannot see zoning-lot agreements — the claims are filed anyway, and their validity turns on recorded exhibits and review, not on PLUTO's owner field.

## Per-job posture (filed numbers are the filer's claims; status is DOB's, Dec 11, 2026)

1. **3009 Barker Ave — X01482336 (R7-1, UAP). BASIS ESTABLISHED, strongest file.** Zoning lot 46+47 (same owner per PLUTO), 4,255.94 SF, FAR 4.83 under the 5.01 UAP cap. Zoning Lot Certification required and exhibits 1 and 3 recorded. Six supporting documents already Accepted (incl. PD1, survey, ownership certification). I1 at Chief Plan Examiner review; S1–S3 in Objections. Residual caveat unchanged: the UAP increment above 3.44 must be permanently affordable — not verifiable from public data.
2. **422 E 237th St — X01497503 (R4A, QRS). STRONGEST OF THE FOUR.** Zoning lot 80+73+82, 16,152.60 SF, CORNER lot, width 167.42 ft, FAR 1.48 under the 1.50 QRS cap. Certification not required. I1 in Plan Examiner Review — the furthest along of the four, no sequences in Objections. QRS conditions facially met (area, frontage, corner; GTZ membership per the basis check).
3. **811 E 219th St — X01446133 (R5, QRS). LARGE ASSEMBLY, IN OBJECTIONS.** Zoning lot of SIX lots (32,33,42,46,48,49), 19,821.45 SF, width 175.38 ft, FAR 1.92 under the 2.00 cap. DU 38 in the building, 58 on the lot (other buildings on the zoning lot carry units). Certification not required per the form. I1 and five sequences in Objections; the job is a DevHub/MPP project. Validity turns on the six-lot zoning lot holding together in review.
4. **819 E 221st St — X01493821 (R5, QRS). CLAIM INCOMPLETE ON ITS FACE.** Zoning lot 28+45, 7,980.17 SF, width 50 ft, FAR 1.86 under the 2.00 cap. Zoning Lot Certification IS required and exhibits 1–5 are ALL recorded "N/A" — no exhibits filed. I1 status: Incomplete. The merger claim currently lacks its paperwork; watch for the filing to complete.
5. **3866 Laconia Ave — X01458360 (R5D, no uplift). THE OPEN DISCREPANCY.** Single lot 5, but claimed area 8,174 SF vs PLUTO's recorded 4,361 SF. At the claimed area FAR is 1.93 under the 2.00 cap; at PLUTO's area it would be 3.62, impossible. Everything turns on which area is real. I1 and both sequences in Objections. Route to settle: the accepted ZD1 / filed survey when either lands; ACRIS instruments on Block 4716 in the meantime. Do not price either way until settled.

All five ZD1s: status Submitted, no public view action (verified firsthand by direct click on Barker; identical row pattern on the other four). All five become downloadable on acceptance. All five I1s answer "No" to "Using Mandatory and/or Optional Zoning Provision?" — a uniform form pattern; the basis rides on the zoning-lot and FAR fields. Objection texts remain non-public.

## What this changes in the engine (for Claude)

- **E2 AMENDMENT (supersedes the ownership-bounding instruction as sent):** clusters bounded by ownership alone will miss the exact mechanism these filers use — zoning lots assembled across owners by agreement. Keep same-owner sub-clusters, but ADD a claimed-zoning-lot layer sourced from portal captures (tax lots as filed), and an ASSEMBLY-POTENTIAL screen: for a house lot, price the envelope of plausible assemblies with adjacent lots at the applicable tier FAR, printed as "assembly-flagged — zoning lot not assembled," never as if assembled. The Wakefield/Williamsbridge filers are running this play on R4A/R5 lots today; the platform should see the same board.
- **Validity evidence hierarchy for filed envelopes:** (i) zoning exhibits recorded where certification is required; (ii) QRS conditions — GTZ membership, minimum area 5,000 SF, frontage/width as filed; (iii) review posture (Incomplete / Objections / Plan Examiner Review / Chief PE) as a live status, never a verdict. A filed FAR is priced only with its posture printed.
- **The watch stratum consequence:** the stratum's two-basis pricing (standard / QRS-flagged) is validated by these five jobs — filers file at the QRS tier on assembled lots. Stratum rows adjacent to other house lots should carry the assembly note.
- **Standing watch item:** the five jobs' ZD1 acceptance flips and status changes are now polled by the weekly filings watch; an accepted ZD1 gets downloaded and filed to the captures folder the week it lands.

## Open items

1. Laconia area discrepancy (above) — Muse fetch problem, routes named.
2. 819 E 221st exhibits — watch for the Incomplete filing to complete with exhibits recorded.
3. Barker UAP affordability increment — unverifiable publicly; stands as a labeled caveat.
4. Portal profile owner field for Barker reads BARAHONA HOLDINGS LLC vs PLUTO's 3009 BARKER LLC — noted, unresolved, low stakes.
