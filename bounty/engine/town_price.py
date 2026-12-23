"""Priced briefs for the Westchester expansion towns (White Plains, Mount Vernon).
Envelope rows: bounty/data/wp_envelope.csv, bounty/data/mv_envelope.csv (6+ units as-of-right only).
Pricing (Nikko, Dec 13 correction): Nikko's numbers only. Acquisition = an ACTUAL price for the parcel (a recorded arm's-length sale from
NYS ORPTS Sales Web, as pulled into Muse's inputs). Two lines (Dec 18, 2026): screen / track at $150/BSF; ceilings $120 standard, never above
$125 (the most payable); opening offers $80-$100; every brief prints the ceiling (max) at $125 with the standard ceiling at $120 alongside (the most payable, not offers) and the opening offer at $80-$100, and an ask's $/BSF with its band; no verdict. The assessed value prints as a labeled reference line only; no equalization-derived price, no proxy verdict.
Costs: hard $200-250/SF, TDC $350-400/SF on BSF (Nikko convention; $200/SF is a floor). Parking prints as code spaces only; no parking dollars.
Owner filter at pricing: public / institutional owners and 6xx-9xx property classes are set aside, counted, never priced.
Output: bounty/data/town_briefs/<town>/<printkey>.md and bounty/data/town_finder_<town>.csv, all HELD for Muse's verification."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write; import guard  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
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
          "MX-1": "<0.70 mi of a Metro-North station: 0.75 studio / 0.95 1BR / 1.15 other; farther: 1.00 / 1.20 / 1.33 (§267-19.A(7)(b))",
          "MVW-H": "0.7 per unit (2BR or fewer), 0.9 (more than 2BR) (§267-19.B(8))", "MVW-H (NC)": "0.7 per unit (2BR or fewer), 0.9 (more than 2BR) (§267-19.B(8))",
          "MVW-C": "1.0 per unit (2BR or fewer), 1.25 (more than 2BR) (§267-19.B(8))", "MVW-T": "1.5 per unit (2BR or fewer), 2.0 (more than 2BR) (§267-19.B(8))",
          "MVW-T (NC)": "1.5 per unit (2BR or fewer), 2.0 (more than 2BR) (§267-19.B(8))"}.get(d, "2 per dwelling unit (Attachment 3)"), "Mount Vernon City Code ch. 267")}
REL = json.load(open(os.path.join(ROOT, "rules", "expansion", "towns", "town_release.json")))
PARK["peekskill"] = lambda d: ("1.5 (1BR or fewer) / 1.75 (2BR) / 2.0 (3BR+) per unit + 0.5 guest per unit (§575-25)", "Peekskill City Code ch. 575")
PARK["new-rochelle"] = lambda d: ("MISSING: the verified New Rochelle pack carries no parking schedule (fetch item)", "New Rochelle pack")
PARK["port-chester"] = lambda d: ("2 per unit in SD-PRD; in the transit-oriented parking district 1 per unit + 1/4 per bedroom over 1; elsewhere 1 per unit + 1/4 per bedroom (Table 345.405.N-1)", "Port Chester Village Code ch. 345")
PARK["yonkers"] = lambda d: ("1 per unit + 0.33 per bedroom (Table 43-4); downtown districts within 1/4 mile of a train station 1 per unit (Table 43-10, §43-138)", "Yonkers City Code ch. 43")
NAMES = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "peekskill": "Peekskill", "port-chester": "Port Chester", "yonkers": "Yonkers"}
TOWN_LINES = {
 "new-rochelle": ["Inclusionary: §331-152 (as codified, Ord. 2021-58): Residential Development of 3+ new units; rental 10% set-aside at 70% AMI (credit equivalents at other bands); a rule, not priced here"],
 "peekskill": ["Inclusionary: Ch. 155 (L.L. 1-2022) §155-2A: 10+ units; rental at least 5% affordable (40-60% AMI) plus 5% workforce (61-80% AMI); a rule, not priced here"],
 "yonkers": ["Inclusionary: MISSING (no local inclusionary rule named in the verified Yonkers pack); Yonkers IDA PILOT policy MISSING"],
 "port-chester": ["Inclusionary: §345-405U: 10+ units set aside at least 10% as Affordable AFFH units; rental at or below 60% Westchester AMI; a rule, not priced here"],
}
SWIS_TOWN = {"551700": "white-plains", "550800": "mount-vernon", "551000": "new-rochelle", "551200": "peekskill", "554801": "port-chester", "551800": "yonkers"}
sys.path.insert(0, os.path.join(ROOT, "ui"))
from names_addr import norm_addr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import town_schema as TS
APPROVED = {(r["town"], r["printkey"]): r for r in (csv.DictReader(open(os.path.join(ROOT, "inbox", "approvals_in_hand.csv"))) if os.path.exists(os.path.join(ROOT, "inbox", "approvals_in_hand.csv")) else []) if r.get("source")}
WITHDRAWN = {}
def asks(town, env):
    """Listing asks from the platform's own listings file (bounty/inbox/listings.csv), matched to a parcel by normalized address in the town."""
    name = {"white-plains": "White Plains", "mount-vernon": "Mount Vernon", "new-rochelle": "New Rochelle", "peekskill": "Peekskill", "port-chester": "Port Chester", "yonkers": "Yonkers"}[town]
    ix = {}
    for e in env: ix.setdefault(norm_addr(e.get("address", "")), e["printkey"])
    out = {}
    try: ST = json.load(open(os.path.join(ROOT, "rules", "listing_status.json")))
    except Exception: ST = {}
    for l in csv.DictReader(open(os.path.join(ROOT, "inbox", "listings.csv"))):
        if (l.get("town") or "").strip().lower() != name.lower(): continue
        try: pr = float(l.get("price") or 0)
        except ValueError: continue
        k = ix.get(norm_addr(l.get("address", "")))
        if pr > 0 and k and k in ST: continue   # the listing is no longer active (listing_status.json): the ask comes off (Nikko, Dec 14)
        if pr > 0 and k and (k not in out or l["date"] > out[k][1]): out[k] = (pr, l["date"], f"listing ask ({l.get('source') or 'listings.csv'})")
    return out
def actual_prices(town):
    """Recorded arm's-length sales by print key (latest per parcel).
    1) NYS ORPTS Sales Web county file, Westchester County 2023-Current (pulled 2026-12-13 with Nikko's approval):
       arms-length, whole-parcel rows; a sale that covers more than one parcel, or a condominium unit, does not price the parcel and is skipped.
    2) White Plains: Muse's ORPTS Sales Web pull (08-orpts-sales-web-comps.txt), partial-parcel sales kept out."""
    out = {}
    p = os.path.join(ROOT, "inbox", "orpts-sales-2026-12-13", "westchester_sales_2023_current_filtered.psv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p), delimiter="|"):
            if SWIS_TOWN.get(r["swis"]) != town: continue
            if (r.get("nbr_of_parcels") or "1").strip() not in ("1", "") or (r.get("condo_flag") or "0").strip() not in ("0", "", "N"): continue
            k = (r["vlg_print_key"] if town == "port-chester" and r.get("vlg_print_key") else r["print_key"]).strip()
            try: pr = float(r["sale_price"])
            except ValueError: continue
            if pr <= 0: continue
            if k not in out or r["sale_date"] > out[k][1]: out[k] = (pr, r["sale_date"], "ORPTS Sales Web county file (Westchester 2023-Current, pulled 2026-12-13)")
    if town == "white-plains":
        p = os.path.join(ROOT, "inbox", "white-plains-inputs", "08-orpts-sales-web-comps.txt")
        if os.path.exists(p):
            for line in open(p):
                if re.search(r"part of parcel|P/O", line, re.I): continue
                m = re.search(r"(?:SBL )?(\d{3}\.\d{2}-\d+-[\d.]+)\s+—\s+(?:class \d+\s+—\s+)?(\d{2}/\d{2}/\d{4})\s+—\s+\$([\d,]+)", line)
                if not m: continue
                k, dt, pr = m.group(1), m.group(2), float(m.group(3).replace(",", ""))
                iso = f"{dt[6:]}-{dt[:2]}-{dt[3:5]}"
                if k not in out or iso > out[k][1]: out[k] = (pr, iso, "NYS ORPTS Sales Web, pulled 2026-12-10 (Muse)")
    return out
def run(town):
    rel_t = REL.get(town, {})
    sc = rel_t.get("schema_conversion", {})
    if sc.get("held"):
        banner = f"**HELD: schema conversion {sc['date']} ({sc['by']}'s direction); not live until Muse verifies and Nikko releases. The prior form was released by {rel_t.get('by')} on {rel_t.get('date')}.**"
        status = f"HELD for Muse verification (schema conversion {sc['date']})"
    elif sc.get("released"):
        banner = f"**LIVE: released by {sc['released_by']} on {sc['released_date']} after {sc['verified_by']}'s verification of the schema conversion.**"
        status = f"LIVE (released {sc['released_date']})"
    else:
        banner = f"**LIVE: released by {rel_t['by']} on {rel_t['date']} after {rel_t['verified_by']}'s verification.**" if rel_t.get("released") else "**HELD: not live until Muse verifies.**"
        status = f"LIVE (released {rel_t['date']})" if rel_t.get("released") else "HELD for Muse verification"
    env = list(csv.DictReader(open(os.path.join(ROOT, "data", {"white-plains": "wp_envelope.csv", "mount-vernon": "mv_envelope.csv"}.get(town, f"{town}_envelope.csv")))))
    rp = os.path.join(SNAP, town, "roll.csv.gz")
    if not os.path.exists(rp): print(f"{town}: roll snapshot MISSING ({rp}); pricing not run"); return
    roll = {r["print_key_code"].strip(): r for r in csv.DictReader(gzip.open(rp, "rt"))}
    guard.check_derived(f"town_{town}", "roll_parcels", len(roll), "parcels"); guard.check_derived(f"town_{town}", "envelope_rows", len(env), "rows")   # Dec 15 input-size guard, before any work
    global ROLLKEYS
    ROLLKEYS = list(roll)
    SALES = actual_prices(town)
    ASKS = asks(town, env)
    swis = {"white-plains": "551700", "mount-vernon": "550800", "new-rochelle": "551000", "peekskill": "551200"}.get(town, "")
    eq = eq_from_file(swis) or EQ.get(town)
    meta = json.load(open(os.path.join(SNAP, "manifest.json"))).get("datasets", {}).get(f"nys_roll_{town}", {})
    rel = meta.get("publisher_release", "roll year unread")
    final_dir = os.path.join(ROOT, "data", "town_briefs", town)
    out_dir = guard.stage_dir(final_dir)     # Dec 15: built beside the live folder and swapped in only after every brief passes
    finder, set_aside, missing, condo, existing_apts = [], 0, 0, 0, 0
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
            if alt in roll or "/" in pk or pk.endswith("-COMMON") or sum(1 for k in ROLLKEYS if k.startswith(pk + ".")) >= 3:
                condo += 1; continue   # condominium unit, condominium common element ('-COMMON') or condominium base parcel (units on the roll as '<key>.N'): an existing building, not a site
        owner = (r or {}).get("primary_owner_last_name") or e.get("owner") or ""
        cls = str((r or {}).get("property_class") or e.get("class") or "")
        if cls.startswith("411"):
            existing_apts += 1; continue   # Nikko, Dec 13: existing apartment buildings are out (too expensive to buy, will not pencil after redevelopment)
        if PUBLIC.search(owner) or re.fullmatch(r"\s*(THE )?(CITY|WHITE PLAINS|MOUNT VERNON|MT VERNON|WESTCHESTER)( CITY| COUNTY)?\s*", owner, re.I) or cls[:1] in ("6", "7", "8", "9") or str((r or {}).get("roll_section") or "").strip() == "8":
            set_aside += 1; continue
        bsf = float(e["bsf"])
        ask = ASKS.get(pk)        # active listing asks only
        rec = SALES.get(pk)       # recorded sale: display-only background context
        ap = APPROVED.get((town, pk))
        basis_p = "NO ACTUAL PRICE" if ask is None else "BROKER-CONFIRMED" if "broker" in ask[2] else "LIVE ASK"
        PF = TS.price_fields(bsf, None if ask is None else float(ask[0]), basis_p)   # cannot see `rec`
        askv, psf, band, screen = PF["ask"], PF["psf"], PF["band"], PF["screen"]
        ctx = TS.recorded_context(float(rec[0]), rec[1], rec[2]) if rec else ""
        HL, HH = TS.hard_band()
        ap_txt = f"approvals on record (not a price tier; the two lines govern): {ap['source']}" if ap else ""
        if askv is None: missing += 1
        av_ref = (f"assessed total ${float(r['assessment_total']):,.0f} on the NYS {rel} (reference only; not a price; no verdict rests on it)" if r and (r.get("assessment_total") or "").strip() else "assessed value not on the roll")
        pk_txt, pk_src = PARK[town](d)
        basis = e.get("district_basis") or "City zoning layer (ZoningWPcurrent) joined to county parcels; Muse-verified pack"
        flags = "; ".join(x for x in [e.get("flags", ""), "district depiction: COUNTY DEPICTION" if "COUNTY DEPICTION" in basis else "", "RMF-SC overlay text on this parcel; overlay footprint not parcel-accurate" if "RMF-SC" in (e.get("county_overlay") or "") else ""] if x)
        held_d = d in rel_t.get("held_districts", [])
        rp = rel_t.get("repricing", {})
        fb = rel_t.get("form_based", {})
        if fb.get("held") and d in fb.get("districts", []):
            row_banner, row_status = f"**HELD: not live until Muse verifies ({d}: form-based massing convention of {fb['date']}; the town itself is released).**", "HELD for Muse verification (form-based massing)"
        elif held_d and rel_t.get("mvw", {}).get("held", True) is not False and not sc.get("held"):
            row_banner, row_status = f"**HELD: not live until Muse verifies ({d}, Option 3 massing convention adopted Dec 13).**", "HELD for Muse verification"
        else:
            row_banner, row_status = banner, status
            if rp.get("held") and not sc.get("held"):
                row_banner += f"\n\n**Re-pricing {rp['date']} (Nikko's conventions only; no proxy acquisition): HELD for Muse's verification.**"
                row_status += "; re-pricing HELD for Muse verification"
        lines = [f"# {e['address']} ({pk}), {NAMES[town]}, NY",
                 "", row_banner, "",
                 "## 1. Site", f"- Print key {pk}; lot {int(float(e['lot_sf'])):,} SF; property class {cls or 'MISSING on the roll'}; owner of record {owner or 'MISSING on the roll'} (NYS {rel})",
                 f"- District {d}; basis: {basis}",
                 "## 2. As-of-right envelope", TS.units_line(units, bsf, e.get('envelope_basis') or e.get('basis'))]
        if flags: lines.append(f"- Flags (not priced): {flags}")
        lines += [f"- {x}" for x in TOWN_LINES.get(town, [])]
        if town == "mount-vernon":
            lines.append("- Inclusionary: none citywide (Mount Vernon has no inclusionary mandate)")
            if d == "MX-1": lines.append("- §267-19.A(10)(g): no less than 50% of the residential units shall be market rate")
            lines.append("- Parking fee-in-lieu: 50% reduction applies to approvals Nov 1, 2025 to Jan 31, 2027 (Zoning Amendment 2026-05-27); stated as a fact, not priced")
        lines += [f"- Parking: {pk_txt}, in spaces ({pk_src}); bedroom mix not set, so the per-bedroom term prints as a rule; no parking cost",
                  "## 3. Price",
                  *TS.price_section(bsf, PF, None if askv is None else f"listing {ask[1]}; {ask[2]}", None, units, TS.town_unit_basis(NAMES[town], e.get('envelope_basis') or e.get('basis') or "", bsf)),   # Dec 22 ladder
                  *([f"- {ap_txt}"] if ap_txt else []),
                  *([f"- {ctx}"] if ctx else []),
                  f"- Assessed value: {av_ref}",
                  f"- Hard cost: ${bsf * HL:,.0f} to ${bsf * HH:,.0f} (${HL} to ${HH}/SF; $200 is a floor)"]
        lines += ["", "---", f"- Complete and cited: site, district, envelope, parking rule, ceiling (max) $125 with the standard ceiling $120 alongside, opening offer $80-$100, hard-cost band" + (", active ask $/BSF and band" if askv is not None else ""),
                  f"- UNREAD or MISSING: {'' if TS.LAWFUL_MARK in (e.get('envelope_basis') or e.get('basis') or '') else 'lawful unit count (the units shown are a design scenario @795, named open in section 2); '}bedroom mix (parking count){'' if askv is not None else '; active ask (none on an active listing)'}",
                  "- Acceptance: see bounty/data/acceptance_run.md"]
        text = "\n".join(lines) + "\n"
        row = {"town": town, "printkey": pk, "address": e["address"], "district": d, "units": units, "bsf": int(bsf), "lot_sf": e["lot_sf"], "price_basis": basis_p,
               "ask": "" if askv is None else round(askv), "ask_basis": "" if ask is None else f"active ask {ask[1]}", "ask_per_bsf": "" if psf is None else round(psf, 2),
               "ask_band": band or "", "ceiling_125": PF["ceiling_125"], "ceiling_120": PF["ceiling_120"], "rung_110": PF["rung_110"], "rung_100": PF["rung_100"], "rung_90": PF["rung_90"], "rung_80": PF["rung_80"], "opening_low": PF["opening_low"], "opening_high": PF["opening_high"], "price_lines": TS.PRICE_LINES, "market": PF["market"], "hard_low_psf": HL, "hard_high_psf": HH,
               "recorded_sale_context": ctx, "screen": screen, "owner": owner, "class": cls, "status": row_status}
        TS.check_row({k: row[k] for k in TS.FIELDS}); TS.check_brief(town, pk, text)   # fail closed
        atomic_write(os.path.join(out_dir, pk.replace("/", "_") + ".md"), text)
        finder.append({k: row[k] for k in TS.FIELDS})
    finder.sort(key=lambda x: (x["ask_per_bsf"] == "", x["ask_per_bsf"] if x["ask_per_bsf"] != "" else 0, -x["bsf"]))
    EXCL[town] = {"existing_apartment_buildings_411": existing_apts, "public_institutional": set_aside, "condominium_units": condo}
    guard.commit_dir(final_dir, f"town_{town}", "briefs")   # swap the rebuilt briefs in only now (fails closed on an empty or collapsed build)
    with atomic_open(os.path.join(ROOT, "data", f"town_finder_{town}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(TS.FIELDS)); w.writeheader(); w.writerows(finder)
    from collections import Counter
    c = Counter(x["screen"] for x in finder)
    print(f"{town}: {len(finder)} briefs ({status}); owner filter set aside {set_aside}; condominium unit parcels set aside {condo}; existing apartment buildings (class 411) excluded {existing_apts}; active ask MISSING {missing}; screen {dict(c)}; recorded sales in hand {len(SALES)}; asks matched {len(ASKS)}")
EXCL = {}
for t in (sys.argv[1:] or ["white-plains", "mount-vernon", "new-rochelle", "peekskill", "port-chester", "yonkers"]): run(t)
_xp = os.path.join(ROOT, "data", "town_exclusions.json")
try: _x = json.load(open(_xp))
except Exception: _x = {}
_x.update(EXCL); _x["_rule"] = "Nikko, Dec 13: existing large apartment buildings (property class 411) are out of the town universe: too expensive to buy and they do not pencil after redevelopment. Vacant land and small teardowns stay in."
atomic_write(_xp, json.dumps(_x, indent=1))
