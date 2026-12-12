# ZD1 / portal captures — basis-check jobs (awaiting Muse verification)

## 3009 Barker Ave — job X01482336 (captured Dec 11, 2026, ~9:31 PM EST, via Nikko's own browser)

Source: Nikko's screenshot of the DOB NOW Public Portal, BUILD: Job Filings list for BIN 2054732 (3009 Barker Avenue), after the cloud browser's BUILD route failed all evening with the portal's "Error retrieving data" dialog (portal loads fine on Nikko's connection — route problem, not an outage; see AGENTS.md).

Property profile (visible in the same screenshot): Special Flood Hazard Area Check: No. DOF Building Classification: B2-2 FAMILY DWELLING.

Job filings shown:
- X01482336 S5 — New Building, work type SP — Filing Status: Plan Examiner Review
- X01482336 S4 — New Building, work type PL — Filing Status: Plan Examiner Review
- X01482336 S3 — New Building, work type SE — Filing Status: Objections
- X01482336 S2 — New Building, work type FO — Filing Status: Objections
- X01482336 S1 — New Building, work type ST — Filing Status: Objections
- X01482336 I1 — New Building, work type GC — Filing Status: "Chief Plan Examiner/ Assista…" (truncated in the capture; reads as Chief Plan Examiner / Assistant Chief Plan Examiner assignment)
- X01409425 I1 — Alteration, work type FN — Filing Status: Permit Entire
- X01363177 I1 — Full Demolition, work type FD — Filing Status: Approved

What this confirms: the basis check's status read is exactly right — three Objections sequences (S1–S3), current sequences S4/S5 in Plan Examiner Review, the I1 escalated to Chief Plan Examiner level, demolition approved. Job NOT approved.

What this does NOT capture: the ZD1 exhibit itself (zoning lot / claimed FAR / sections cited) and the objection texts — those sit one level deeper (View on the I1 row → Documents). ZD1 confirmation for Barker remains outstanding; the Dec 12 morning portal retry still covers all five jobs' ZD1s and objection sheets.

## Route status, Dec 11, 2026 ~10:12 PM EST

- **Route 1 (browser deep links / alternate UI paths) — EXHAUSTED.** Every path to a job's documents runs through the single filings data call, which fails identically from the cloud browser however it is reached; the browser cannot place the underlying data call directly.
- **Route 2 (Tailscale exit via Nikko's connection) — WITHDRAWN, not viable.** This VM's Tailscale client does not support exit nodes; it cannot route general traffic out through Nikko's connection. Nikko asked about hacking/monitoring risk before the correction landed; the answer given stands (client-only join, no monitoring, revocable) but the route itself is off the table — do not re-offer, and do not propose proxy software on Nikko's machine.
- **Route 3 (Claude's infrastructure) — ASKED Dec 11, 2026 ~10:12 PM EST, awaiting reply.** Claude has the service map, Barker first then the other four jobs, instructions to upload captures to bounty/inbox/zd1-captures-2026-12/ and reply per job (or the exact refusal error). Verify anything it returns in the repo before calling it retrieved.

## Muse cloud-browser capture — 2026-12-11 22:48–22:52 EST (job X01482336, 3009 Barker Ave)

BREAKTHROUGH: the BUILD — Job Filings grid loaded from Muse's cloud browser on the FIRST attempt this session (search by job number → Property Profile → 20-second settle wait → BUILD). No error modal. Earlier same-evening failures (15+ across two browsers) therefore read as service intermittency / session handling, not a hard block. Portal profile owner field: BARAHONA HOLDINGS LLC (PLUTO ownername: 3009 BARKER LLC — fields differ; noted, not resolved).

Filings grid (8 items): S5 SP Plan Examiner Review (mod 12/01/2026); S4 PL Plan Examiner Review (12/02); S3 SE Objections (12/03); S2 FO Objections (12/10); S1 ST Objections (12/10); I1 GC Chief Plan Examiner / Assistant Chief Plan Examiner Review (12/11), description "NEW SIX (6) STORY W/ PENTHOUSE THIRTY (30) DWELLING UNIT RESIDENTIAL BUILDING. QUALIFYING AFFORDABLE…"; X01409425 I1 Alteration FN Permit Entire; X01363177 I1 Full Demolition FD Approved.

I1 Documents (all Created 2026-10-29, all status Accepted — each name is a download link): DOF RP-602; House Number Verification TOPO Stamp; Other Documents - BORING LOGS; PD1 Document; Property Ownership Certification; Site Survey: Initial. PD1 Document link OPENED the real PDF (PD-1 Plot Diagram, Caliendo RA seal) — accepted documents ARE publicly downloadable. Download URL pattern: /Publish/DocumentStage/PortalDownloadedDocuments/BRONX/<job>/<filing>/Supporting Documents//<id>/<file>.pdf.

ZD1 — separate "Zoning Documents" tab: under "ZD1 Required/Review In progress," one row: "ZD1: DOB Zoning Diagram" | Status "Submitted" | Prior To "Filing." "ZD1 Document Accepted": No records to display. History empty. The row is PLAIN TEXT — no link, no icon; clicking it does nothing (verified by direct click + zoom). Firsthand conclusion: while a ZD1 is in Submitted status there is no public view/download action; on acceptance it moves to the Accepted list and becomes downloadable like the other documents.

Zoning Information (I1), key fields beyond Claude's capture: Tax Lots 46, 47; R7-1; Lot Area Total 4,255.94 SF; Lot Width 50; Interior lot; Lot Coverage 79.94%; Building Footprint 3,402 SF; Rear Yard 16.63 ft; Perimeter Wall / Total Height 62 ft; 6 stories; Floor Area 20,554.7 SF; FAR 4.83; DU 30/30; Density calc 141.864667; Parking 0 spaces; Zoning Lot Certification required: Yes; Zoning Exhibits 1 and 3 shown as 20260000XXXXX; "Using Mandatory and/or Optional Zoning Provision? No" (noted: job description claims QUALIFYING AFFORDABLE HOUSING ON SITE — the provision checkbox reads No; flagged for the basis file, not over-read). No job-level Documents section exists on the profile.

## Muse cloud-browser captures — 2026-12-11 23:03–23:09 EST (the other four basis-check jobs)

Method: one continuous session, search by job number, ~20s settle wait per profile; BUILD loaded first attempt for every job; no error modal. All four ZD1 rows identical in pattern: "ZD1: DOB Zoning Diagram," status Submitted, Prior To Filing, in "ZD1 Required/Review In progress"; Accepted section empty; History empty; plain-text row, no action/link. All four I1 Documents lists: "No records to display" (contrast Barker's 6 accepted documents). All four I1s: "Using Mandatory and/or Optional Zoning Provision? No" (same as Barker — a form pattern across all five jobs, not a per-job defect).

### X01446133 — 811 E 219th St (BIN 2058526, Block 4678 Lot 33, B3)
Grid: 15 items. I1 GC in OBJECTIONS (mod 11/04/2026); description asks for DevHub assignment, "MPP PROJECT - Project# 000000734," proposed new 6-story residential. S1 FN Approved; S2 FO/EA, S3 ST, S4 BP, S7 SE, S8 SP in Objections; S5 MS, S9 PL in Plan Examiner Review. Demo X01423962 Approved. I1 fee $6,659.35; Energy "Review Complete."
Zoning: Tax Lots 32,33,42,46,48,49; R5; Area 19,821.45 SF (Auto Populated: No); Lot Width 175.38 ft; Interior; Coverage 49.95%; Zoning Lot Certification required: NO (no exhibits); Floor Area 37,994.27; FAR 1.92; DU 38 building / 58 lot; density 521.617105; height 55 ft / 6 stories; footprint 10,232 SF; parking 0.

### X01458360 — 3866 Laconia Ave (BIN 2060086, Block 4716 Lot 5, A2)
Grid: 6 items. I1 GC in OBJECTIONS (mod 12/09/2026), "PROPOSED NEW FOUR-STORY AND PENTHOUSE BUILDING." S1 FO/EA and S3 ST in Objections; demo X01274430 Approved (11/14/2025); fence X01326556 Approved.
Zoning: Tax Lot 5 ONLY; R5D; Area claimed 8,174 SF (Auto Populated: No) — vs PLUTO recorded 4,361 SF for this BBL: THE OPEN DISCREPANCY (at 4,361 SF the filed floor area would be FAR 3.62 vs the 2.00 cap; at 8,174 SF it is 1.93). Lot Width 77.03 ft; street listed 100 ft; Interior; Coverage 80%; Certification required: No; Floor Area 15,797.62; FAR 1.93; DU 21 building / 24 lot; density 389.238095; height 55 ft / 4 stories; footprint 3,093 SF; parking: change Yes, 11 open spaces on completion.

### X01493821 — 819 E 221st St (BIN 2058620, Block 4680 Lot 28, B1)
Grid: 2 items. I1 GC status INCOMPLETE (mod 12/11/2026): new 4-story + penthouse, 21 DU. Companion demo X01482265 in Plan Examiner Review.
Zoning: Tax Lots 28;45; R5; Area 7,980.17 SF (Auto Populated: No); Lot Width 50 ft; Interior; Coverage 80%; Zoning Lot Certification required: YES — but Zoning Exhibits 1–5 ALL recorded "N/A" (no exhibits filed — consistent with the Incomplete status; the merger claim currently lacks its recorded exhibits); Floor Area 14,843.49; FAR 1.86; DU 21/21; density 380.008095; height 40 ft / 4 stories; rear yard 52.57 ft; footprint 2,989 SF; parking 0.

### X01497503 — 422 E 237th St / 4309 Vireo Ave (BIN 2019456, Block 3385 Lot 80, B3)
Grid: 3 items. I1 GC in PLAN EXAMINER REVIEW (mod 12/07/2026): "PROPOSED NEW 4 STORY 33 UNIT RESIDENTIAL BUILDING." Demo X01490052 in Plan Examiner Review; fence X01490042 Approved.
Zoning: Tax Lots 80;73;82; R4A; Area 16,152.60 SF (Auto Populated: No); Lot Width 167.42 ft; CORNER lot; Coverage 31.22%; Certification required: No; Floor Area 23,946.63; FAR 1.48; DU 33 building / 35 lot; density 489.472727; height 43 ft / 4 stories; footprint 5,042 SF; parking 0.
