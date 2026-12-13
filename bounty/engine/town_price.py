"""Priced briefs for the Westchester expansion towns (White Plains, Mount Vernon).
Envelope rows: bounty/data/wp_envelope.csv, bounty/data/mv_envelope.csv (6+ units as-of-right only).
Acquisition: NYS assessment roll total (data.ny.gov 7vem-aaz7) / final equalization rate (ORPTS); PUBLISHED TERMS, derived.
Screen: acquisition $/BSF against $120 (as-of-right) and $125 (with approvals) ceilings (Nikko convention).
Costs: hard $200-250/SF, TDC $350-400/SF on BSF (Nikko convention; $200/SF is a floor). Parking prints as code spaces only; no parking dollars.
Owner filter at pricing: public / institutional owners and 6xx-9xx property classes are set aside, counted, never priced.
Output: bounty/data/town_briefs/<town>/<printkey>.md and bounty/data/town_finder_<town>.csv, all HELD for Muse's verification."""
import csv, gzip, json, os, re, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
SNAP = os.path.join(ROOT, "snapshot")
EQ = {"white-plains": (0.0218, "2025 final equalization rate 2.18% (Westchester County 2025 Equalization Table, NYS final; Muse WP inputs item 3)")}
PUBLIC = re.compile(r"\b(CITY OF|COUNTY OF|STATE OF|PEOPLE OF|UNITED STATES|DORMITORY AUTH|HOUSING AUTH|MUNICIPAL HOUSING|BOARD OF ED|SCHOOL DIST|URBAN RENEWAL|INDUSTRIAL DEV|METROPOLITAN TRANS|MTA\b|METRO.NORTH|CONSOLIDATED EDISON|CON ED|NEW YORK STATE|N Y S|NYS\b|PORT AUTH|PARKING AUTH|PUBLIC LIBRARY|FIRE DIST|SEWER DIST|WATER DIST|CHURCH|DIOCESE|SYNAGOGUE|TEMPLE|HOSPITAL|CEMETERY)\b", re.I)
def eq_from_file(swis):
    p = os.path.join(SNAP, "westchester_equalization.csv")
    if not os.path.exists(p): return None
    best = None
    for r in csv.DictReader(open(p)):
        if not any(str(v).startswith(swis) for v in r.values()): continue
        yk = next((k for k in r if "year" in k.lower()), None); rk = next((k for k in r if "equalization" in k.lower() and "rate" in k.lower()), None) or next((k for k in r if k.lower().endswith("rate")), None)
        if not (yk and rk): continue
        try: y, rate = int(str(r[yk])[:4]), float(r[rk])
        except ValueError: continue
        if best is None or y > best[0]: best = (y, rate)
    if not best: return None
    y, rate = best; rate = rate / 100 if rate > 1 else rate
    return rate, f"{y} equalization rate {rate:.2%} (NYS ORPTS, data.ny.gov e6pv-77bh)"
PARK = {"white-plains": lambda d: ("1 per dwelling unit (CPA, over 3 stories)" if False else
          "1 per dwelling unit + 1/3 per bedroom" if d in ("RM-1", "RM-1.5", "O-R", "BR-1", "BR-2") else
          "1 per dwelling unit (UR-4)" if d == "UR-4" else
          "1 per dwelling unit + 1/4 per bedroom (1 per DU in the Central Parking Area over 3 stories)" if d in ("RM-0.7", "RM-0.4", "RM-0.35", "B-1", "B-3", "CB-1", "CB-2", "CB-3", "CB-4", "LI-M2") else
          "1 per dwelling unit + 1/2 per bedroom", "White Plains Zoning Ordinance §8 schedule"),
        "mount-vernon": lambda d: ({"TOD-1": "0.50 per studio/1BR, 0.75 per 2BR+ (§267-27.2)", "DTOAD": "within 1/4 mile of Mt Vernon East: 0.4 studio/1BR/2BR, 0.7 3BR (§267-27.3F)",
          "MX-1": "<0.70 mi of a Metro-North station: 0.75 studio / 0.95 1BR / 1.15 other; farther: 1.00 / 1.20 / 1.33 (§267-19.A(7)(b))"}.get(d, "2 per dwelling unit (Attachment 3)"), "Mount Vernon City Code ch. 267")}
REL = json.load(open(os.path.join(ROOT, "rules", "expansion", "towns", "town_release.json")))
def run(town):
    rel_t = REL.get(town, {})
    banner = f"**LIVE: released by {rel_t['by']} on {rel_t['date']} after {rel_t['verified_by']}'s verification.**" if rel_t.get("released") else "**HELD: not live until Muse verifies.**"
    status = f"LIVE (released {rel_t['date']})" if rel_t.get("released") else "HELD for Muse verification"
    env = list(csv.DictReader(open(os.path.join(ROOT, "data", f"{'wp' if town == 'white-plains' else 'mv'}_envelope.csv"))))
    rp = os.path.join(SNAP, town, "roll.csv.gz")
    if not os.path.exists(rp): print(f"{town}: roll snapshot MISSING ({rp}); pricing not run"); return
    roll = {r["print_key_code"].strip(): r for r in csv.DictReader(gzip.open(rp, "rt"))}
    swis = "551700" if town == "white-plains" else "550800"
    eq = eq_from_file(swis) or EQ.get(town)
    meta = json.load(open(os.path.join(SNAP, "manifest.json"))).get("datasets", {}).get(f"nys_roll_{town}", {})
    rel = meta.get("publisher_release", "roll year unread")
    out_dir = os.path.join(ROOT, "data", "town_briefs", town); os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir): os.remove(os.path.join(out_dir, f))
    finder, set_aside, missing, condo = [], 0, 0, 0
    seen = set()
    for e in sorted(env, key=lambda x: -float(x.get("lot_sf") or 0)):   # one brief per print key (largest polygon kept)
        if e["printkey"] in seen: continue
        seen.add(e["printkey"])
        try: units = int(e["units"])
        except (ValueError, KeyError): continue
        if units < 6: continue
        d = e["district"]; pk = e["printkey"]; r = roll.get(pk)
        if r is None:
            alt = re.sub(r"\.(\d+)$", r"..\1", pk) if town == "white-plains" else pk.replace("/", ".")
            if alt in roll or "/" in pk:
                condo += 1; continue   # condominium unit parcel on the roll (WP '..N', MV '/N'): an existing building, not a site
        owner = (r or {}).get("primary_owner_last_name") or e.get("owner") or ""
        cls = str((r or {}).get("property_class") or e.get("class") or "")
        if PUBLIC.search(owner) or re.fullmatch(r"\s*(THE )?(CITY|WHITE PLAINS|MOUNT VERNON|MT VERNON|WESTCHESTER)( CITY| COUNTY)?\s*", owner, re.I) or cls[:1] in ("6", "7", "8", "9") or str((r or {}).get("roll_section") or "").strip() == "8":
            set_aside += 1; continue
        bsf = float(e["bsf"])
        if not r or not eq or not (r.get("assessment_total") or "").strip() or float(r.get("assessment_total") or 0) <= 0:
            missing += 1; acq = None
        else:
            av = float(r["assessment_total"]); acq = av / eq[0]
        psf = acq / bsf if acq is not None and bsf else None
        screen = ("MISSING (no roll match, zero assessment, or no equalization rate)" if psf is None else "PASS at $120/BSF" if psf <= 120 else "PASS only with approvals ($125/BSF)" if psf <= 125 else "FAIL (> $125/BSF)")
        pk_txt, pk_src = PARK[town](d)
        basis = e.get("district_basis") or "City zoning layer (ZoningWPcurrent) joined to county parcels; Muse-verified pack"
        flags = "; ".join(x for x in [e.get("flags", ""), "district depiction: COUNTY DEPICTION" if "COUNTY DEPICTION" in basis else "", "RMF-SC overlay text on this parcel; overlay footprint not parcel-accurate" if "RMF-SC" in (e.get("county_overlay") or "") else ""] if x)
        held_d = d in rel_t.get("held_districts", [])
        row_banner = "**HELD: not live until Muse verifies (MX-1 width convention, adopted Dec 13).**" if held_d else banner
        row_status = "HELD for Muse verification" if held_d else status
        lines = [f"# {e['address']} ({pk}), {'White Plains' if town == 'white-plains' else 'Mount Vernon'}, NY",
                 "", row_banner, "",
                 "## 1. Site", f"- Print key {pk}; lot {int(float(e['lot_sf'])):,} SF; property class {cls or 'n/a'}; owner of record {owner or 'n/a'} (NYS {rel})",
                 f"- District {d}; basis: {basis}",
                 "## 2. As-of-right envelope", f"- {units} units; {int(bsf):,} SF buildable ({e.get('envelope_basis') or e.get('basis')}; 795 SF/unit divisor)"]
        if flags: lines.append(f"- Flags (not priced): {flags}")
        if town == "mount-vernon":
            lines.append("- Inclusionary: none citywide (Mount Vernon has no inclusionary mandate)")
            if d == "MX-1": lines.append("- §267-19.A(10)(g): no less than 50% of the residential units shall be market rate")
            lines.append("- Parking fee-in-lieu: 50% reduction applies to approvals Nov 1, 2025 to Jan 31, 2027 (Zoning Amendment 2026-05-27); stated as a fact, not priced")
        lines += [f"- Parking: {pk_txt}, in spaces ({pk_src}); bedroom mix not set, so the per-bedroom term prints as a rule; no parking cost",
                  "## 3. Price",
                  f"- Acquisition: {'MISSING' if acq is None else f'${acq:,.0f}'}" + ("" if acq is None else f" = assessed total ${float(r['assessment_total']):,.0f} / {eq[1]} (NYS {rel}; full value, PUBLISHED TERMS derived)"),
                  "- Acquisition basis note: assessed full value is a proxy, not a sale price or ask; it is the stated official basis until a sale or listing replaces it",
                  f"- Acquisition per buildable SF: {'MISSING' if psf is None else f'${psf:,.0f}/BSF'}; screen: {screen}",
                  f"- Hard cost: ${bsf * 200:,.0f} to ${bsf * 250:,.0f} ($200 to $250/SF; $200 is a floor)",
                  f"- TDC: ${bsf * 350:,.0f} to ${bsf * 400:,.0f} ($350 to $400/SF)",
                  f"- All-in with acquisition: {'MISSING' if acq is None else f'${acq + bsf * 350:,.0f} to ${acq + bsf * 400:,.0f} (${(acq + bsf * 350) / units:,.0f} to ${(acq + bsf * 400) / units:,.0f} per unit)'}"]
        if town == "white-plains":
            lines += ["## 4. Market evidence (reference, not underwritten)",
                      "- Asking rents, AVE Hamilton Green, 5 Cottage Pl (RentCafe, read Dec 10, 2026; LOCAL OBSERVED): studio $3,142; 1BR $3,463 to $4,460; 3BR $7,595 to $8,040",
                      "- Land comps (LOCAL OBSERVED): 90-114 Westmoreland Ave, about $198/SF land (County BOL 2026-400/401/402); 60 S Kensico Ave, $1,030,000 on 8,712 SF, about $118/SF land, 12 approved units (Apr 3, 2025)"]
        lines += ["", "---", f"- Complete and cited: site, district, envelope, parking rule{', acquisition, screen' if psf is not None else ''}, cost conventions",
                  f"- UNREAD or MISSING: bedroom mix (parking count); {'acquisition (no roll match)' if psf is None else 'none further for this brief'}",
                  "- Acceptance: see bounty/data/acceptance_run.md"]
        fn = pk.replace("/", "_") + ".md"
        open(os.path.join(out_dir, fn), "w").write("\n".join(lines) + "\n")
        finder.append({"town": town, "printkey": pk, "address": e["address"], "district": d, "units": units, "bsf": int(bsf), "lot_sf": e["lot_sf"],
                       "acq": "" if acq is None else round(acq), "acq_per_bsf": "" if psf is None else round(psf, 1), "screen": screen, "owner": owner, "class": cls, "status": row_status})
    finder.sort(key=lambda x: (x["acq_per_bsf"] == "", x["acq_per_bsf"] if x["acq_per_bsf"] != "" else 0))
    with open(os.path.join(ROOT, "data", f"town_finder_{town}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(finder[0].keys())); w.writeheader(); w.writerows(finder)
    from collections import Counter
    c = Counter(x["screen"] for x in finder)
    print(f"{town}: {len(finder)} priced briefs ({status}); owner filter set aside {set_aside}; condominium unit parcels set aside {condo}; acquisition MISSING {missing}; screen {dict(c)}; equalization {eq[1] if eq else 'MISSING'}")
for t in (sys.argv[1:] or ["white-plains", "mount-vernon"]): run(t)
