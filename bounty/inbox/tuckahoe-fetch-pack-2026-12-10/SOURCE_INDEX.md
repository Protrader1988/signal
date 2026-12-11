# TUCKAHOE FETCH PACK — SOURCE INDEX (routes and exhaustion logs)

Fetched December 10, 2026. Status: awaiting Muse verification.
All sources below were read directly; nothing was contacted, emailed or filed.

## Code text
| Item | Route | Result |
|---|---|---|
| Codifier identity | Village website "Village of Tuckahoe Codes" page; eCode360 library search | Village Code hosted at eCode360, library **TU1441**; zoning = **Appendix A** (Zoning Ordinance of 2001, L.L. No. 1-2001) |
| Full text, Arts. I, II, IV, V, VI, Attachments | Zoneomics mirror of the codified ordinance: staging.zoneomics.com/code/tuckahoe-NY/chapter_1, _2, _4, _6, _14 (chapter_4 = Art. IV; chapter_6 = Art. VI; chapter_14 = Attachments 1–3) | Read in full for Arts. IV–VI; Arts. I–II operative sections (§§1-1, 1-2, 2-1, 2-2) read |
| Corroboration of Art. V | eCode360's own indexed Article V page, ecode360.com/42355996 (node 42355996, alias 15686427) | Article history bracket [L.L. No. 2-2004, § 1; L.L. No. 1-2005, § 1; L.L. No. 1-2013, § 2; 9-18-2017] and §§5-1.8.9–5-1.8.12 text match the mirror read |
| Why the mirror was used | eCode360 TU1441 TOC page via fetch shell | Returns only a JavaScript stub to the fetch shell (same wall as other TU libraries); the mirror carries the identical codified text and was corroborated as above. eCode360 node IDs recorded: Art. V = 42355996, Art. VII = 15686610 |
| Leads only | Aldo / offsite.camp Tuckahoe pages | Used as leads only; its "9 districts" = the 8 code districts + county UNZONED. No standard was taken from it |
| Currency | eCode360 TU1441 New Laws page | "There are currently no known new laws for this Code" — no adopted-but-uncodified instruments posted (checked Dec 10, 2026) |
| §6-1 text | Mirror chapter_6 | NOT carried (page opens at §6-2.1). §6-1's existence is proven by the code's own cross-references (§4-5.1.2 "§§ 6-1 to 6-2.4"; §4-1.1.3(i) "§ 6-1.6(e)"). Open item G1; closing route = live-browser read of the eCode360 TU1441 Article VI node |
| §5-1.8 enacting law | Codified text brackets; web search for a dated Tuckahoe AFFH adoption | Not bracketed in the text as published; search surfaced the code text itself and unrelated housing-authority material only. Open item G2; closing route = DOS filing search / codifier disposition list. NOT asserted |

## Map instrument
| Item | Route | Result |
|---|---|---|
| Adopted map | §2-2 [L.L. No. 6-2007, § 2], mirror chapter_2 | "Zoning Map, Village of Tuckahoe," dated and adopted **July 2007**, made part of the chapter; editor's note: copy included at the end of the chapter |
| Published sheet | tuckahoe.gov sitemap → "Tuckahoe Zoning Map" (Zoning Board of Appeals and Building Department sections) | Page tuckahoe.gov/264/Tuckahoe-Zoning-Map serves **"Village of Tuckahoe Zoning Map (2014)"** (file "Zoning Map 2014-11x17.indd") — Village-published depiction; no adoption language for a post-2007 edition located |

## GIS
| Item | Route | Result |
|---|---|---|
| Village ArcGIS service | Village website; ArcGIS Online org enumeration (the method that found Mamaroneck Town's own service in Wave 1) | **None found.** The Village publishes only the PDF sheet and the code link |
| County parcels | giswww.westchestergov.com MunicipalTaxParcels_Query MapServer — directory, Layer 464 page, count query (via browser fetcher; direct curl to the host returned no data) | **Layer 464 "Tuckahoe Parcels" — 1,984 parcels**; service data last updated April 2025; no ZONING field (capture 03-A) |
| County zoning depiction #1 | AGOL TUC_ZoneeCode FeatureServer layer 0 (org XKEHpOulfycN9cGC), REST queries | 33 polygons, MUN='TUC'; district counts incl. 3 UNZONED; 2011–2016 compilation, "not an officially adopted map" (capture 03-B) |
| County zoning depiction #2 | MunicipalTaxParcels_Query Layer 10 "Generalized Zoning," envelope query over the Tuckahoe extent | TUC polygons AP 3 / RES B / BUS / BUS RES, all YEARUPDATED 2011 (capture 03-C) |
| Excluded | AGOL "Village_Parcels" service | Not Tuckahoe (1,743 features, foreign values) — excluded with reason (capture 03-D) |
| Also present, not zoning sources | County org services Tuckahoe_AOI, Tuckahoe_Sanitary_Sewer, Tuckahoe_Stormwater | Noted; not used |

## Moratorium / pending-rewrite sweep
| Check | Route | Result |
|---|---|---|
| Village multifamily / land-use moratorium | Village website + code search; web search | **None found.** Hits were (a) the Con Edison natural-gas service moratorium — a utility instrument, not Village zoning — and (b) Ch. 11A Historic Preservation's landmark-pendency permit hold (L.L. No. 4-2022), property-specific |
| Pending rewrite | Village website | **Final 2025 Comprehensive Plan** adopted and posted — a plan, not a zoning amendment. Watch item only |
| DOS local-law cross-check | NYS DOS Local Laws database | **NOT RUN** — interactive form; the standing gap carried by every Wave-1 pack. Open item G3 |

## Funding
| Check | Route | Result |
|---|---|---|
| Tuckahoe-specific funding items | grep "tuckahoe" (case-insensitive) over hidden_files/westchester-funding-2026-12-08/funding-sources-memo.md | **Zero matches.** No Tuckahoe-specific items; county-wide programs apply generically |

## Open items carried by this pack (memo §9)
G1 §6-1 text (eCode360 Art. VI node read) · G2 §5-1.8 enacting law (DOS / disposition list) ·
G3 DOS cross-check (interactive form) · G4 Article III definitions (mirror chapter_3) ·
G5 county depiction's 3 UNZONED polygons (build-stage spatial read vs the Village's 2014 sheet).
None of G1–G5 blocks the district ledger or the 6+ test; all are named, none is a person-check,
Clerk, FOIL or purchase route.
