# Guarded run: listing_intake (2026-12-15T12:55:58Z)

## Input changes since last run (listing_intake)

Last run: no previous run at code n/a. Inputs watched: 29 files under bounty/inbox/listings.csv, bounty/inbox/zoning.csv, bounty/inbox/church_cleared.csv, bounty/rules/standing_corrections.json, bounty/snapshot/bx.
Threshold for a resize line: more than 1% in bytes.

- Baseline: first guarded run; 29 input files recorded.
- ADDED bounty/inbox/church_cleared.csv (91 bytes, 0 rows)
- ADDED bounty/inbox/listings.csv (37,930 bytes, 76 rows)
- ADDED bounty/inbox/zoning.csv (525,354 bytes, 105 rows)
- ADDED bounty/rules/standing_corrections.json (796 bytes, 2 keys)
- ADDED bounty/snapshot/bx/acris_doc_types.csv.gz (2,115 bytes, 126 rows)
- ADDED bounty/snapshot/bx/acris_legals.csv.gz (258,337 bytes, 21,901 rows)
- ADDED bounty/snapshot/bx/acris_master.csv.gz (317,258 bytes, 19,264 rows)
- ADDED bounty/snapshot/bx/acris_parties.csv.gz (775,995 bytes, 50,569 rows)
- ADDED bounty/snapshot/bx/dcm_streets.json.gz (241,148 bytes)
- ADDED bounty/snapshot/bx/dec_remediation.csv.gz (83,815 bytes, 9,276 rows)
- ADDED bounty/snapshot/bx/dec_spills.csv.gz (547,556 bytes, 15,199 rows)
- ADDED bounty/snapshot/bx/dob_filings.csv.gz (11,386,429 bytes, 225,318 rows)
- ADDED bounty/snapshot/bx/dobnow_nb_dm.csv.gz (681,826 bytes, 11,894 rows)
- ADDED bounty/snapshot/bx/dof_valuation.csv.gz (5,675,713 bytes, 218,844 rows)
- ADDED bounty/snapshot/bx/e_designations.csv.gz (10,356 bytes, 1,665 rows)
- ADDED bounty/snapshot/bx/fema_panels.json.gz (1,328 bytes)
- ADDED bounty/snapshot/bx/fema_zones.json.gz (4,625,892 bytes)
- ADDED bounty/snapshot/bx/gtz.json.gz (408,912 bytes)
- ADDED bounty/snapshot/bx/hud_qct_dda.csv.gz (233,158 bytes, 89,169 rows)
- ADDED bounty/snapshot/bx/lot_context.csv.gz (1,246,824 bytes, 89,169 rows)
- ADDED bounty/snapshot/bx/lot_geom.json.gz (2,661,686 bytes)
- ADDED bounty/snapshot/bx/mih_areas.json.gz (11,581 bytes)
- ADDED bounty/snapshot/bx/pluto.csv.gz (5,803,478 bytes, 89,169 rows)
- ADDED bounty/snapshot/bx/special_districts.json.gz (24,758 bytes)
- ADDED bounty/snapshot/bx/zap_bbls.csv.gz (28,943 bytes, 5,928 rows)
- ADDED bounty/snapshot/bx/zap_projects.csv.gz (139,749 bytes, 2,209 rows)
- ADDED bounty/snapshot/bx/zola_layers.csv.gz (549,353 bytes, 89,169 rows)
- ADDED bounty/snapshot/bx/zoning_districts.json.gz (609,610 bytes)
- ADDED bounty/snapshot/bx/ztld.csv.gz (488,177 bytes, 89,301 rows)

## Input-size guard (listing_intake)

Rule: an input that grows or shrinks by more than 25% against the last successful run (and by at least 20 units) stops the job unless bounty/rules/input_reasons.json names a reason.

PASS: 22 inputs within the rule (baseline run)

## Result (listing_intake)

OK: exit 0; outputs verified (1 declared)
