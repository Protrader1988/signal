"""Config-driven town build for the Dec 14 all-towns expansion (Nikko's direction, relayed by Muse).
Usage: python expansion_town.py <slug> [<slug> ...]
Reads the town's verified rules (bounty/rules/expansion/towns/<slug>_rules.json, built only from Muse's verified pack) and its parcel
snapshot (bounty/snapshot/<slug>/parcels.csv), then writes, in the same formats as the six live towns:
  bounty/data/<slug>_envelope.csv, bounty/data/town_briefs/<slug>/*.md, bounty/data/town_finder_<slug>.csv, bounty/data/town_build_<slug>.json
Pricing is Nikko's two lines (Dec 18, 2026): screen / track at $150 per lawful BSF; ceilings (most payable) at $120/BSF standard, never above $125/BSF; opening offers $80-$100/BSF; every brief
prints the ceiling (max) at $125 with the standard ceiling at $120 alongside (the most payable, not offers) and the opening offer at $80-$100; a live ask or broker-confirmed figure prints its $/BSF at ask and its band (OFFERABLE
at or under $125, IN-SCREEN $125-150, OVER-SCREEN above $150); a recorded sale is a dated reference line, never a verdict;
no rents, taxes or NOI at the town stage (full underwriting is per property at decision stage only);
ceiling and opening-offer math only where there is no ask; assessed value a reference line; hard $200-250/SF ($200 floor), TDC $350-400/SF.
Existing apartment buildings (the class-411 equivalent), condominium units and public / institutional parcels are set aside and counted.
Nothing here releases a town: status comes from town_release.json (HELD unless released by Nikko after Muse's verification)."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write; import guard  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, json, math, os, re, sys
from collections import Counter
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "ui"))
from names_addr import norm_addr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import town_schema as TS
PUBLIC_OWNER = re.compile(r"\b(CITY OF|TOWN OF|VILLAGE OF|COUNTY OF|STATE OF|BOROUGH OF|TOWNSHIP OF|UNITED STATES|HOUSING AUTH|BOARD OF ED|SCHOOL DIST|REDEVELOPMENT AGENCY|PARKING AUTH|CHURCH|DIOCESE|SYNAGOGUE|TEMPLE|HOSPITAL|CEMETERY)\b", re.I)
REL = json.load(open(os.path.join(ROOT, "rules", "expansion", "towns", "town_release.json")))

def lot_of(p, B):
    """Lot area in SF: GIS polygon area, or a calculated-acreage field where the layer's own area is not in square feet (NJOGIS Web Mercator)."""
    f = B.get("lot_acres_field")
    if f:
        try: return float(p.get(f) or 0) * 43560
        except ValueError: return 0.0
    return float(p.get("lot_sf") or 0)

def assemblage_parcels(R, par):
    """Dec 27 (Nikko's ruling, Dec 26): town-stage plan-area assemblage parcels, one synthetic parcel per plan area whose minimum lot only
    the assembled area meets. Lot = the sum of the members' lot areas on the backbone; the members stay in the set as themselves.
    The brief is labeled a plan-area assemblage, not an offering (separately held, not marketed together)."""
    out, by = [], {p.get("printkey"): p for p in par}
    for a in R.get("assemblages", []):
        mem = [by[k] for k in a["members"] if k in by]
        if len(mem) != len(a["members"]): continue   # a member missing from the backbone: no assembled figure
        q = {k: "" for k in mem[0]}
        q.update(printkey=a["key"], address=a["address"], owner=mem[0].get("owner", ""), **{"class": "ASM"})
        lf = R["backbone"].get("lot_acres_field")
        tot = sum(round(lot_of(m, R["backbone"])) for m in mem)   # each member to the whole SF, so the lot is the member-lot sum the brief prints (Muse, Dec 26: Garden 38,407 x 95% x 8 = 291,893)
        if lf: q[lf] = repr(tot / 43560)
        else: q["lot_sf"] = repr(tot)
        out.append(q)
    return out

def _ins(how, txt):
    """Insert envelope text before the count marker (LAWFUL COUNT / DENSITY ALLOWS), which must stay last."""
    for m in ("; LAWFUL COUNT: ", "; DENSITY ALLOWS: "):
        if m in how: return how.replace(m, txt + m, 1)
    return how + txt

_YG = {}
def _yard_geom(town):
    if town not in _YG:
        import json as _j
        from shapely.geometry import shape
        import shapely, numpy as _np
        from pyproj import Transformer
        f = os.path.join(ROOT, "snapshot", town, "layers", "parcels_geometry.geojson")
        tr = Transformer.from_crs(4326, 2234, always_xy=True).transform   # Connecticut State Plane, US ft
        out = {}
        if os.path.exists(f):
            for ft in _j.load(open(f))["features"]:
                try: out[ft["properties"]["printkey"]] = shapely.transform(shape(ft["geometry"]), lambda c: _np.column_stack(tr(c[:, 0], c[:, 1])))
                except Exception: pass
        _YG[town] = out
    return _YG[town]

def rule_at(rule, lot):
    """The rule that governs this lot: a lot-size tier's own keys (approval_route, count_open, ...) override the district's (Dec 27: Jersey City AHO tiers)."""
    if isinstance(rule, dict) and rule.get("tiers"):
        for t in rule["tiers"]:
            if lot < t.get("max_lot", float("inf")): return {**{k: v for k, v in rule.items() if k != "tiers"}, **t}
    return rule if isinstance(rule, dict) else {}

def envelope(R, lot):
    """Form-based districts (no FAR, no density): the platform's massing convention (as for Mount Vernon MVW) per permitted as-of-right
    building form: BSF = coverage x lot x residential floors; units = BSF / divisor, capped by the form's unit cap; the best form prints."""
    if R.get("yield_only"):   # Dec 27 (D-21 answer): a unit count but no floor-area envelope: lawful units, no lawful BSF (bsf 0, never priced)
        Y = R["yield_only"]; u = math.floor(lot / Y["sfdu"])
        return u, 0, (f"{R['cite']}: {Y['rule']}; NO LAWFUL BSF: the district states no floor-area envelope; design floor area {u * 795:,} SF (design figure: {u} units x 795 SF; never priced)"
                      f"; LAWFUL COUNT: units = lot / {Y['sfdu']:,} SF of lot area per dwelling unit ({R['cite']})")
    if R.get("missing"): return None, None, f"{R['cite']}: {R['missing']}"
    if R.get("forms"):
        div = R.get("unit_divisor_override") or 795
        best, notes = None, []
        for f in R["forms"]:
            if lot < f.get("minlot", 0): notes.append(f"{f['name']}: below the {f['minlot']:,} SF minimum lot"); continue
            st = f["stories"]
            if f.get("stories_rule"):   # e.g. Newark high-rise: 10 stories + 1 per additional 1,000 SF of lot area over 10,000 SF, max 20
                r_ = f["stories_rule"]; st = min(r_["max"], r_["base"] + max(0, math.floor((lot - r_["over"]) / r_["per_sf"])))
            res = st - f.get("nonres", 0)   # TS.MIXED_USE_RULE: a required non-residential ground floor is not residential floor area; the residential floors are priced
            bsf = f["cov"] * lot * res
            if f.get("far") is not None and f["far"] * lot < bsf: bsf = f["far"] * lot
            u = math.floor(bsf / div); lc = None; dc = None
            if f.get("sfdu"):
                u2 = math.floor(lot / f["sfdu"])
                if u2 < u: u = u2; lc = f"units = lot / {f['sfdu']:,} SF of lot per unit ({f['cite']}); the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)"   # Dec 20 ruling (a), density path
                else: dc = f"{u2} units at {f['sfdu']:,} SF of lot per unit ({f['cite']})"
            if f.get("plan_unit_cap") and u > f["plan_unit_cap"]:   # Dec 27: a redevelopment plan's fixed maximum of dwelling units for its parcel is the lawful count (Newark Ferry and Main Parcel B: 66)
                u = f["plan_unit_cap"]; lc = f"the plan's fixed maximum of {f['plan_unit_cap']} dwelling units for the parcel ({f['cite']}); the floor area stays the lawful envelope"
            rc = None
            if f.get("cap_units") and u > f["cap_units"]: rc = f"the {f['name']} form ({f['cite']}) admits at most {f['cap_units']} units per development: a cap of that route, not the lot's count (the envelope holds {u})"   # Dec 24 platform rule (Nikko): envelope first; a route or form cap is labeled as the route's cap, never the lot's units
            txt = (f"{f['name']} ({f['cite']}): {f['cov']:.0%} coverage x {res} residential floor{'s' if res != 1 else ''}"
                   + (f" above a ground story of other use" if f.get("nonres") else "") + (f", capped at FAR {f['far']}" if f.get("far") is not None else "") + (f", {f['sfdu']:,} SF of lot per unit" if f.get("sfdu") else "")
                   + (f", route cap {f['cap_units']} units" if f.get("cap_units") else f", plan maximum {f['plan_unit_cap']} units" if f.get("plan_unit_cap") else ", no unit cap") + f" = {u} units the envelope holds")
            notes.append(txt)
            if best is None or (u, bsf) > (best[0], best[1]): best = (u, bsf, txt, lc, dc, rc)   # equal units (e.g. two forms at the cap): the larger lawful envelope
        if best is None: return None, None, f"{R['cite']}: " + "; ".join(notes)
        return best[0], best[1], f"{R['cite']}: best as-of-right form: {best[2]}; forms checked: " + " | ".join(notes) + f"; BSF / {div} SF avg gross where no town rule sets the count" + (f"; {R['note']}" if R.get("note") else "") + (f"; LAWFUL COUNT: {best[3]}" if best[3] else f"; DENSITY ALLOWS: {best[4]}" if best[4] else "") + (f"; ROUTE CAP: {best[5]}" if best[5] else "")
    return envelope_simple(R, lot)

def envelope_simple(R, lot):
    M = "; the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)"
    if R.get("tiers"):   # lot-size tiers (e.g. under 1 acre / 1 acre and over): the tier the lot falls in governs
        for t in R["tiers"]:
            if lot < t.get("max_lot", float("inf")):
                T = dict(R); T.pop("tiers"); T.update(t); T["cite"] = R["cite"] + (f" ({t['label']})" if t.get("label") else "")
                return envelope_simple(T, lot)
    if R.get("lot_cap") and lot > R["lot_cap"]:   # a code maximum lot area: larger lots priced on the maximum (subdivision not assumed)
        T = dict(R); T.pop("lot_cap"); u, bsf, how = envelope_simple(T, R["lot_cap"])
        return u, bsf, how + f"; priced on the {R['lot_cap']:,} SF maximum lot area (lot is {int(lot):,} SF)"
    if R.get("max_site") and lot >= R["max_site"]:   # Dec 27: a route open only to sites under a stated size (Village of Mamaroneck §342-50C, E, F)
        return None, None, f"{R['cite']}: no 6+ route on this lot (district rule): the route admits sites under {R['max_site']:,} SF only (lot {int(lot):,} SF)"
    if R.get("missing"): return None, None, f"{R['cite']}: {R['missing']}"
    if R.get("escalating"):   # Tarrytown M districts: base lot + per-unit lot, every minimum standard raised 10% per unit beyond the first (§305-29A(4)(d), reading flagged)
        div = R.get("unit_divisor_override") or 795; E = R["escalating"]
        n = 0
        k = E.get("base_n", 1)   # units covered by the base lot area
        while (E["base"] + E["add"] * max(0, n + 1 - k)) * (1 + E["step"] * n) <= lot and n < 100000: n += 1
        u = n   # n units fit: required lot for n units = (base + add x (n-1)) x (1 + step x (n-1))
        how = (f"{R['cite']}: units = largest n with ({E['base']:,} + {E['add']:,} x (n-1)) x (1 + {E['step']:.0%} x (n-1)) SF <= lot" if E["step"] else
               f"{R['cite']}: {E['base']:,} SF of lot for the first {k} units plus {E['add']:,} SF per additional unit")
        lc = f"the {R['cite']} lot-area schedule ({n} units)"
        if R.get("cov") and R.get("stories"):   # Dec 20 ruling (a): the schedule limits units only; BSF is the lawful coverage x stories envelope
            env = R["cov"] * lot * R["stories"]
            u2 = math.floor(env / div)
            if u2 < u: u = u2; lc = None; how += f" ({n} units by the code schedule)"
            else: lc += M
            how += f"; capped by {R['cov']:.0%} {R.get('cov_kind', 'principal-building coverage')} x {R['stories']} stories"
            return u, env, how + f"; BSF = {R['cov']:.0%} {R.get('cov_kind', 'coverage')} x lot x {R['stories']} stories ({R.get('env_label', 'lawful envelope')})" + (f"; {R['note']}" if R.get("note") else "") + (f"; LAWFUL COUNT: {lc}" if lc else "")
        return u, u * div, how + f"; BSF = units x {div} (DESIGN FIGURE: the verified figures give no coverage-and-height or FAR envelope)" + (f"; {R['note']}" if R.get("note") else "") + (f"; LAWFUL COUNT: {lc}" if lc else "")
    if R.get("density_only"):   # the verified figures give land per unit but no residential FAR or coverage: units from density, BSF = units x divisor
        div = R.get("unit_divisor_override") or 795
        if lot < R.get("minlot", 0): return None, None, f"below the {R['minlot']:,} SF minimum lot ({R['cite']})"
        u = math.floor(lot / R["sfdu"])
        rc = (f"; ROUTE CAP: the as-of-right route admits at most {R['cap_units']} DU per development ({R['cite']}): a cap of that route, not the lot's count" if R.get("cap_units") and u > R["cap_units"] else "")   # Dec 24 platform rule: never shrink the lot to a route cap
        return u, u * div, f"{R['cite']}: units = lot / {R['sfdu']:,} SF of land per unit (no residential FAR or coverage in the verified figures); BSF = units x {div}" + (f"; {R['note']}" if R.get("note") else "") + f"; LAWFUL COUNT: units = lot / {R['sfdu']:,} SF of land per unit ({R['cite']})" + rc
    """Units on the verified figures only: BSF = lesser of FAR x lot and coverage x lot x stories; units = BSF / divisor, capped by land per unit and by any as-of-right unit ceiling."""
    div = R.get("unit_divisor_override") or 795
    if lot < R.get("minlot", 0): return None, None, f"below the {R['minlot']:,} SF minimum lot ({R['cite']})"
    parts = []
    bsf = None
    if R.get("far") is not None: bsf = R["far"] * lot; parts.append(f"FAR {R['far']} x lot")
    if R.get("cov") is not None and R.get("stories"):
        b2 = R["cov"] * lot * R["stories"]; parts.append(f"{R['cov']:.0%} {R.get('cov_kind', 'coverage')} x {R['stories']} stories")
        bsf = b2 if bsf is None else min(bsf, b2)
    if bsf is None: return None, None, f"{R['cite']}: no FAR or coverage-and-height figure in the verified ledger (units MISSING)"
    if R.get("bsf_cap") and bsf > R["bsf_cap"]: bsf = R["bsf_cap"]; parts.append(f"the {R['bsf_cap']:,} SF floor-area cap per lot")
    u = math.floor(bsf / div); how = "BSF = " + ("lesser of " if len(parts) > 1 else "") + " and ".join(parts); lc = None
    if R.get("sf_per_unit_of_floor"):   # code divisor of residential floor area per unit (e.g. Hastings MR-O §295-72.1E(5): floor area / 1,000, rounded)
        u2 = round(bsf / R["sf_per_unit_of_floor"])
        if u2 < u: u = u2; how += f"; units = residential floor area / {R['sf_per_unit_of_floor']:,} rounded (code rule)"; lc = f"units = residential floor area / {R['sf_per_unit_of_floor']:,}, rounded ({R['cite']})"
    dc = None
    if R.get("sfdu"):
        u2 = math.floor(lot * R.get("net", 1.0) / R["sfdu"] + (0.5 if R.get("sfdu_round") == "nearest" else 0))   # sfdu_round nearest: the code rounds lot / divisor to the nearest whole number (Hoboken C-3, §196-19D(3))
        if R.get("density_sets_count") and u2 >= u:   # Dec 21 ruling 2 (Yorktown R-3): the town density rule governs the count; the 795 fit prints only as a labeled design scenario
            how += f"; design scenario @{div} SF avg gross: {u} units (not the count)"; u = u2; dc = None
            lc = f"units = {'net ' if R.get('net') else ''}lot / {R['sfdu']:,} SF of land per unit ({R['cite']}); the town density rule governs the count (Nikko's ruling, Dec 21)"
        elif u2 >= u: dc = f"{u2} units at {R['sfdu']:,} SF of {'net ' if R.get('net') else ''}land per unit ({R['cite']})"
        if u2 < u: u = u2; lc = f"units = {'net ' if R.get('net') else ''}lot / {R['sfdu']:,} SF of land per unit{', rounded to the nearest whole number' if R.get('sfdu_round') == 'nearest' else ''} ({R['cite']}); the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)"   # Dec 20 ruling (a), density path
        how += f"; units capped at {R['sfdu']:,} SF of land per unit"
    if R.get("max_du_acre"):
        u3 = math.floor(lot / 43560 * R["max_du_acre"] + (0.5 if R.get("du_round") == "half_up" else 0))   # du_round half_up: a code footnote rounds fractions of 0.5 or more up (Jersey City §345-43.D.6)
        if u3 >= u and (dc is None or u3 < int(dc.split()[0])): dc = f"{u3} units at {R['max_du_acre']} DU per acre ({R['cite']})"
        if u3 < u: u = u3; lc = f"{R['max_du_acre']} DU per acre ({R['cite']}); the density rule limits units only, the floor area stays the lawful envelope (Nikko's ruling, Dec 20)"   # Dec 20 ruling (a), density path
        how += f"; units capped at {R['max_du_acre']} DU per acre" + (" (fractions of 0.5 or more round up, per the code footnote)" if R.get("du_round") == "half_up" else "")
    rc = None
    if R.get("cap_units") and u > R["cap_units"]:   # Dec 24 platform rule (Nikko): a per-development ceiling is the route's cap, labeled as such, never the lot's units
        rc = f"the as-of-right route admits at most {R['cap_units']} DU per development ({R['cite']}): a cap of that route, not the lot's count (the envelope holds {u})"
    return u, bsf, f"{R['cite']}: {how}; BSF / {div} SF avg gross where no town rule sets the count" + (f"; {R['note']}" if R.get("note") else "") + (f"; LAWFUL COUNT: {lc}" if lc else f"; DENSITY ALLOWS: {dc}" if dc else "") + (f"; ROUTE CAP: {rc}" if rc else "")

def sales_ct(slug, R):
    """CT OPM recorded sales (latest arm's-length sale per normalized address since the rules' 'since' date)."""
    p = os.path.join(ROOT, "snapshot", slug, "sales.csv")
    out = {}
    if not os.path.exists(p): return out
    rows = list(csv.DictReader(open(p)))
    multi = Counter((r.get("serialnumber"), r.get("listyear")) for r in rows)
    for r in rows:
        if (r.get("nonusecode") or "").strip(): continue          # non-arm's-length per the assessor's non-use code
        if multi[(r.get("serialnumber"), r.get("listyear"))] > 1: continue   # one sale over several parcels does not price a parcel
        d = (r.get("daterecorded") or "")[:10]
        if d < R["sales"].get("since", "2023-01-01"): continue
        try: pr = float(r.get("saleamount") or 0)
        except ValueError: continue
        if pr <= 0: continue
        k = norm_addr(r.get("address") or "")
        m = re.match(r"\s*([0-9A-Z]+(?:-[0-9A-Z]+){2,3})\b", (r.get("remarks") or "").upper())
        for key in ([("pid", m.group(1))] if R["sales"].get("remarks_is_parcel_id") and m else []) + [("addr", k)]:
            if key[1] and (key not in out or d > out[key][1]): out[key] = (pr, d, R["sales"]["basis"] + (" (matched by parcel ID in the OPM remarks field)" if key[0] == "pid" else " (matched by address)"))
    return out

def modiv_sale(p, R):
    """NJ: the latest deed on the MOD-IV record (county tax list) prices the parcel when the sale is usable (blank SALES_CODE, the
    assessor's non-usable sale code), dated on or after the rules' 'since' date, and covers this parcel alone (no additional lots listed)."""
    S = R.get("sales", {})
    if S.get("kind") != "nj_modiv": return None
    if str(p.get("SALES_CODE") or "").strip() or str(p.get("ADD_LOTS1") or "").strip(): return None
    try: pr = float(p.get("SALE_PRICE") or 0)
    except ValueError: return None
    d = str(p.get("DEED_DATE") or "").strip()
    m = re.fullmatch(r"(\d{2})(\d{2})(\d{2})", d)
    if m: d = f"{'20' if int(m.group(1)) < 50 else '19'}{m.group(1)}-{m.group(2)}-{m.group(3)}"
    elif re.fullmatch(r"\d{10,13}", d): import datetime; d = datetime.datetime.utcfromtimestamp(int(d) / (1000 if len(d) > 10 else 1)).strftime("%Y-%m-%d")
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", d): d = d[:10]
    else: return None
    if pr <= 100 or d < S.get("since", "2023-01-01"): return None
    return (pr, d, S["basis"])

def orpts_sales(slug, R, par):
    """Westchester: NYS ORPTS Sales Web county file (whole-parcel, arm's-length rows), matched by print key within the town's SWIS codes.
    The file in hand was filtered to the six live towns' SWIS codes on Dec 13; for any other town it holds no rows, which is named, not hidden."""
    files = [os.path.join(ROOT, "inbox", "orpts-sales-2026-12-13", "westchester_sales_2023_current_filtered.psv"),
             os.path.join(ROOT, "inbox", "orpts-sales-2026-12-14", "westchester_sales_2023_current_briefkeys.psv")]   # Dec 14 re-pull: Westchester 2023-Current county file (reports run 12-13-2026), arm's-length rows on every Westchester expansion brief key
    keys = {x["printkey"] for x in par}
    out = {}
    munis = {m.lower() for m in R["sales"].get("muni", [R["town"]])}
    for p in files:
        if not os.path.exists(p): continue
        for r in csv.DictReader(open(p), delimiter="|"):
            if "arms_length_flag" in r and r["arms_length_flag"] != "Y": continue
            if r.get("muni") and not R["sales"].get("swis") and r["muni"].strip().lower() not in munis: continue
            if (r.get("nbr_of_parcels") or "1").strip() not in ("1", "") or (r.get("condo_flag") or "0").strip() not in ("0", "", "N"): continue
            if R["sales"].get("swis") and r.get("swis") not in R["sales"]["swis"]: continue
            if not R["sales"].get("swis") and not r.get("muni"): continue   # print keys repeat across municipalities: the town's own SWIS codes only
            for k in (r.get("vlg_print_key") or "").strip(), (r.get("print_key") or "").strip():
                if k in keys:
                    try: pr = float(r["sale_price"])
                    except ValueError: continue
                    if pr > 0 and r["sale_date"] >= R["sales"].get("since", "2023-01-01") and (("pid", k) not in out or r["sale_date"] > out[("pid", k)][1]):
                        out[("pid", k)] = (pr, r["sale_date"], R["sales"]["basis"])
                    break
    gap = "" if out else (f"Recorded sales: no arm's-length single-parcel sale since {R['sales'].get('since', '2023-01-01')} on any {R['town']} brief parcel in the ORPTS Sales Web Westchester 2023-Current county file (reports run 12-13-2026, pulled Dec 14, 2026)")
    return out, gap

def asks(R, rows):
    ix = {}
    for e in rows: ix.setdefault(norm_addr(e.get("address") or ""), e["printkey"])
    try: ST = json.load(open(os.path.join(ROOT, "rules", "listing_status.json")))
    except Exception: ST = {}
    out, withdrawn = {}, {}
    for l in csv.DictReader(open(os.path.join(ROOT, "inbox", "listings.csv"))):
        if (l.get("town") or "").strip().lower() != R["town"].lower(): continue
        try: pr = float(l.get("price") or 0)
        except ValueError: continue
        k = ix.get(norm_addr(l.get("address", "")))
        if not (pr > 0 and k): continue
        if k in ST: withdrawn[k] = f"Ask ${pr:,.0f} (listing {l['date']}) is not live: {ST[k]['status']} per {ST[k]['source']} ({ST[k]['date']}); reference only, not a price basis"; continue
        if k not in out or l["date"] > out[k][1]: out[k] = (pr, l["date"], f"listing ask ({l.get('source') or 'listings.csv'})")
    return out, withdrawn

APPROVED = {(r["town"], r["printkey"]): r for r in (csv.DictReader(open(os.path.join(ROOT, "inbox", "approvals_in_hand.csv"))) if os.path.exists(os.path.join(ROOT, "inbox", "approvals_in_hand.csv")) else []) if r.get("source")}
def run(slug):
    R = json.load(open(os.path.join(ROOT, "rules", "expansion", "towns", f"{slug}_rules.json")))
    meta = json.load(open(os.path.join(ROOT, "snapshot", slug, "parcels_meta.json")))
    par = list(csv.DictReader(open(os.path.join(ROOT, "snapshot", slug, "parcels.csv"))))
    if R.get("traced_file"):   # Dec 17: district traced from the adopted map onto these parcels (bounty/snapshot/<slug>/<file>); its columns join by printkey
        TR = {r["printkey"]: r for r in csv.DictReader(open(os.path.join(ROOT, "snapshot", slug, R["traced_file"])))}
        for p in par:
            t = TR.get(p.get("printkey"))
            if t: p.update({k: v for k, v in t.items() if k != "printkey"})
    guard.check_derived(f"town_{slug}", "parcels", len(par), "parcels")   # Dec 15 input-size guard, before any work
    par += assemblage_parcels(R, par)   # Dec 27: plan-area assemblage parcels (rules key "assemblages"); none in most towns
    B = R["backbone"]; rel = REL.get(slug, {})
    status = f"LIVE (released {rel['date']})" if rel.get("released") else "HELD for Muse verification and Nikko's release"
    banner = (f"**LIVE: released by {rel['by']} on {rel['date']} after {rel['verified_by']}'s verification.**" if rel.get("released")
              else f"**HELD: built {R.get('built', 'Dec 14, 2026')} on the verified pack; not live until Muse verifies this build and Nikko releases it.**")
    vintage = f"{B['basis']} (last edited {meta.get('parcel_backbone', {}).get('last_edit') or 'date not published on the layer'})"
    # ---------- envelope
    env, dist_count, excl_count, missing_dist = [], Counter(), Counter(), 0
    held_count, other_count = Counter(), Counter()
    PD = R.get("parcel_districts", {})
    def dist_of(p):
        if p.get("printkey") in PD: return PD[p["printkey"]]   # district fixed by an adopted law's own parcel list (overrides the depiction)
        d = R.get("district_constant") or (p.get(R["district_field"]) or "").strip()   # district_constant: a town-wide verified answer (e.g. zero as-of-right 6+ routes) that holds for every parcel
        if R.get("district_split") and d: d = d.split(R["district_split"])[0].strip()   # layers whose code field joins code and name ("R-1 / Neighborhood Housing")
        d = R.get("district_alias", {}).get(d, d)   # assessor spellings mapped to the code's district names (RMF -> R-MF), each alias listed in the rules file
        if d and R.get("district_prefix_field"): d = f"{(p.get(R['district_prefix_field']) or '').strip()}:{d}"
        return d
    for p in par:
        d = dist_of(p)
        if not d: missing_dist += 1; continue
        dist_count[d] += 1
        if d in R.get("excluded", {}): excl_count[d] += 1; continue
        rule = R["districts"].get(d)
        if not rule:
            if d in R.get("held_districts", {}): held_count[d] += 1
            else: other_count[d] += 1
            continue
        lot = lot_of(p, R["backbone"])
        if p["printkey"] in R.get("parcel_lots", {}): lot = float(R["parcel_lots"][p["printkey"]]["lot_sf"])   # Dec 26: a lot re-derived from county parcel geometry where the layer's figure does not match it (geometry governs); the basis prints in parcel_flags
        rule_p = dict(rule, unit_divisor_override=R.get("unit_divisor"))
        yard_note = ""
        if rule.get("yard_ft"):   # required side and rear yards measured on the parcel shape (taken on every side: conservative)
            g = _yard_geom(slug).get(p["printkey"])
            if g is None or g.area <= 0:
                rule_p = dict(rule_p, missing="parcel shape not in the geometry pull, so the required yards cannot be measured: units MISSING")
            else:
                eff = max(0.0, g.buffer(-rule["yard_ft"]).area) / g.area
                if eff < rule_p["cov"]:
                    rule_p["cov"] = eff; yard_note = f"; coverage {eff:.0%} after the {rule['yard_ft']} ft side and rear yards, taken on every side of the parcel shape (conservative), is below the {rule['cov']:.0%} cap"
        u, bsf, how = envelope(rule_p, lot)
        how = _ins(how, yard_note)
        PE = R.get("parcel_envelopes", {}).get(p["printkey"])   # Dec 24: a per-lot envelope computed from the code's yard rules where the district sets no FAR or coverage (Scarsdale Business A)
        if PE and u is not None:
            bsf, g_, r_ = TS.yard_envelope(lot, PE); how = re.sub(r"; BSF = units x \d+", "", how)
            how = _ins(how, f"; BSF = " + PE["basis"].replace("{total}", f"{bsf:,}").replace("{ground}", f"{g_:,}").replace("{res}", f"{r_:,}"))
        for sb in rule.get("street_bonus_units", []):   # e.g. Hoboken C-2: lot area / 330 plus one unit on Court Street (density count only)
            if u is not None and re.search(sb["re"], (p.get("address") or "").upper()) and TS.LAWFUL_MARK in how and u < math.floor(bsf / (R.get("unit_divisor_override") or 795)) + 1:
                u += sb["units"]; how = how + f"; plus {sb['units']} unit ({sb['why']})"
        fl = []
        ov = (p.get(R.get("overlay_field") or "") or "").strip()
        if ov: fl.append(R.get("overlay_flags", {}).get(ov, f"overlay {ov}: standards not in the verified pack (UNREAD)"))
        if d in R.get("district_flags", {}): fl.append(R["district_flags"][d])
        for af in R.get("address_flags", []):
            if re.search(af["re"], (p.get("address") or "").upper()): fl.append(af["flag"])
        if rule.get("capped"): fl.append("CAPPED ROUTE: " + rule["capped"])
        env.append(dict(printkey=p["printkey"], sbl=p.get("sbl"), address=p.get("address"), district=d, district_basis=R.get("parcel_basis_override", {}).get(p["printkey"]) or ((R["parcel_districts_basis"].get(p["printkey"], R["district_basis"]) if isinstance(R.get("parcel_districts_basis"), dict) else R.get("parcel_districts_basis")) if p["printkey"] in R.get("parcel_districts", {}) and R.get("parcel_districts_basis") else R["district_basis"]), overlay=ov, lot_sf=int(lot),
                        units="" if u is None else u, bsf="" if bsf is None else int(bsf), envelope_basis=how, flags="; ".join(fl), owner=p.get("owner"), **{"class": p.get("class")}))
    AB = R.get("abutting_cap")
    if AB:   # a code rule capping density by the most restrictive ABUTTING residential district (e.g. Stamford App B fn 11): parcel geometry adjacency
        from shapely.geometry import shape
        from shapely.strtree import STRtree
        gj = json.load(open(os.path.join(ROOT, "snapshot", slug, "layers", "parcels_geometry.geojson")))
        dmap = {}
        for p in sorted(par, key=lambda p: lot_of(p, R["backbone"])): dmap[p["printkey"]] = dist_of(p)
        G = [(shape(f["geometry"]), f["properties"]["printkey"]) for f in gj["features"] if f.get("geometry")]
        tree = STRtree([g for g, _ in G]); GK = {}
        for g, k in G:
            if k not in GK or g.area > GK[k].area: GK[k] = g
        for e in env:
            g = GK.get(e["printkey"])
            if g is None or e["units"] == "": continue
            nb = {}
            for j in tree.query(g.buffer(AB.get("buffer_deg", 0.00002))):
                k = G[j][1]
                if k == e["printkey"]: continue
                dd = dmap.get(k, ""); base = re.split(r"\s*/\s*", dd)[0]
                if base in AB["sf_per_du"] and G[j][0].distance(g) <= AB.get("buffer_deg", 0.00002): nb[base] = AB["sf_per_du"][base]
            if not nb: e["abutting_cap"] = ""; continue
            worst = max(nb, key=nb.get); cap = nb[worst]; lot = e["lot_sf"]
            u2 = math.floor(lot / cap); e["abutting_cap"] = cap
            if u2 < e["units"]:
                e["units"] = u2   # Dec 20 ruling (a): the abutting-district density limits units only; bsf stays the lawful envelope
                e["envelope_basis"] = re.sub(r"; (LAWFUL COUNT|DENSITY ALLOWS): .*$", "", e["envelope_basis"]) + f"; {AB['cite']}: the most restrictive abutting residential district is {worst} at {cap:,} SF of lot area per unit, so units cap at {u2}; LAWFUL COUNT: {u2} units at {cap:,} SF of lot area per unit ({AB['cite']}, abutting {worst})"
            else:
                e["envelope_basis"] = _ins(e["envelope_basis"], f"; {AB['cite']}: most restrictive abutting residential district {worst} ({cap:,} SF/unit) does not bind")
    F = ["printkey", "sbl", "address", "district", "district_basis", "overlay", "lot_sf", "units", "bsf", "envelope_basis", "flags", "owner", "class"] + (["abutting_cap"] if AB else [])
    with atomic_open(os.path.join(ROOT, "data", f"{slug}_envelope.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, F); w.writeheader(); w.writerows(env)
    # ---------- pricing and briefs
    SALES = sales_ct(slug, R) if R.get("sales", {}).get("kind") == "ct_opm" else {}
    sales_gap = ""
    if R.get("sales", {}).get("kind") == "orpts_county":
        SALES, sales_gap = orpts_sales(slug, R, par)
    ASKS, WITHDRAWN = asks(R, env)
    snap = {p["printkey"]: p for p in par}
    final_dir = os.path.join(ROOT, "data", "town_briefs", slug)
    out_dir = guard.stage_dir(final_dir)     # Dec 15: built beside the live folder and swapped in only after every brief passes
    finder, setaside, seen = [], Counter(), set()
    ybriefs, yfinder = {}, []   # Dec 27: yield-only briefs and rows, kept apart from the priced finder
    shared = Counter((str(p.get("lot_sf")), str(p.get("lon")), str(p.get("lat"))) for p in par if p.get("lon") not in (None, ""))   # one polygon carried by several parcel keys = units on a common lot (condo / townhouse association)
    for e in sorted(env, key=lambda x: -x["lot_sf"]):
        pk = (e["printkey"] or "").strip()
        if not pk: setaside["no parcel key on the parcel layer"] += 1; continue
        if pk in seen: continue
        seen.add(pk)
        if e["units"] == "" or e["units"] < 6:
            why = ("under 6 units as-of-right" if e["units"] != "" else "below the minimum lot area for every 6+ form" if "minimum lot" in e["envelope_basis"]
                   else "no 6+ route on this lot (district rule)" if re.search(r"no 6\+ route|capped at 4 units", e["envelope_basis"]) else R["districts"].get(e["district"], {}).get("missing_label", "units MISSING (named in the envelope basis)"))
            setaside[why] += 1; continue
        p = snap[e["printkey"]]; cls = (p.get("class") or "").strip(); owner = (p.get("owner") or "").strip()
        dw = B.get("dwellings_field")
        try: ndw = int(float(p.get(dw) or 0)) if dw else 0
        except ValueError: ndw = 0
        if re.search(B["existing_apartments"], cls) or (dw and ndw >= B.get("dwellings_min", 4)): setaside["existing apartment buildings (class-411 equivalent)"] += 1; continue
        if re.search(B["condo"], cls) or (B.get("condo_field") and re.search(B["condo_field_re"], str(p.get(B["condo_field"]) or ""))): setaside["condominium units / common elements"] += 1; continue
        ld = B.get("land_desc_field") and re.match(r"^\s*(\d+(?:\.\d+)?)\s*X\s*(\d+(?:\.\d+)?)", str(p.get(B["land_desc_field"]) or ""), re.I)
        if ld:   # MOD-IV CALC_ACRE checked against the assessor's own frontage x depth; a 3x disagreement is a data conflict, not a site
            a2 = float(ld.group(1)) * float(ld.group(2))
            if a2 > 0 and not (1 / 3 <= lot_of(p, B) / a2 <= 3): setaside["lot area conflict: MOD-IV calculated acreage disagrees with the assessor land description (route: municipal tax map)"] += 1; continue
        if shared.get((str(p.get("lot_sf")), str(p.get("lon")), str(p.get("lat"))), 0) > 1: setaside["units on a shared common lot (one polygon, several parcel keys: condo / association)"] += 1; continue
        if re.search(B["public"], cls) or PUBLIC_OWNER.search(owner): setaside["public / institutional / exempt"] += 1; continue
        sa = next((a for a in R.get("address_setaside", []) if re.search(a["re"], (p.get("address") or "").upper()) and e["district"] in a.get("districts", [e["district"]])), None)   # Dec 27: an entry may name the districts it applies in
        if sa: setaside[sa["why"]] += 1; continue   # e.g. riparian grants (land under water): named, never priced
        RY = rule_at(R["districts"].get(e["district"]), e["lot_sf"])
        if RY.get("yield_only"):   # Dec 27: the named YIELD-ONLY form (TS.YIELD_FORM): lawful count, design floor area in section 2 only, a price block that computes nothing
            Y = RY["yield_only"]; u = e["units"]; ask = ASKS.get(pk); HP = rel.get("held_parcels", {})
            st_y, bn_y = (status, banner) if pk not in HP else (f"HELD by name: {HP[pk]['why']}", f"**HELD by name ({HP[pk]['by']}, {HP[pk]['date']}): {HP[pk]['why']}. Not live until the hold is closed.**")
            av = p.get("Assessed_Total") or p.get("assessed_total") or ""
            rule_txt = f"units = lot / {Y['sfdu']:,} SF of lot area per dwelling unit ({RY['cite']})"
            addr = e["address"] or f"Parcel {pk} (no street address on the parcel layer)"
            L = [f"# {addr} ({pk}), {R['name']}", "", bn_y, "", "## 1. Site",
                 f"- Parcel {pk}; lot {e['lot_sf']:,} SF ({B.get('lot_basis', 'parcel layer')}); land use {cls or 'MISSING on the parcel layer'}; owner of record {owner or B.get('owner_missing', 'MISSING on the parcel layer')} ({vintage})",
                 f"- District {e['district']}; basis: {e['district_basis']}",
                 "## 2. Lawful envelope (approval route)" if RY.get("approval_route") else "## 2. Lawful yield",
                 *([f"- Route: {RY['approval_route']}"] if RY.get("approval_route") else []),
                 f"- {u} units, the lawful count under the town rule: {rule_txt}; {Y['rule']}",
                 f"- Floor area: {u * 795:,} SF (design figure): {u} units x 795 SF avg gross; not lawful BSF, because the district states no FAR, height or building-only coverage; never priced"]
            if e["flags"]: L.append(f"- Flags (not priced): {e['flags']}")
            L += [f"- {x}" for x in R.get("flags_all", []) if not (pk in R.get("parcel_districts", {}) and re.match(r"District from (the assessor|the \d{4} county depiction)", x))]
            L += [f"- {x}" for x in R.get("town_lines", [])] + [f"- {x}" for x in R.get("parcel_flags", {}).get(pk, [])]
            L += [f"- Parking: {R['parking']}, in spaces ({R['parking_source']}); bedroom mix not set, so the count prints as a rule; no parking cost",
                  "## 3. Price", f"- Price form: {TS.YIELD_FORM}", f"- {Y['price_block']} ({Y['ruling']})",
                  (f"- Active ask: ${float(ask[0]):,.0f} ({ask[1]}; {ask[2]}); no $/BSF at ask can be computed without lawful BSF" if ask else "- No active ask: off-market, no price input"),
                  "- Assessed value: " + (f"assessed total ${float(av):,.0f} on the {B['basis'].split(' (')[0]} (reference only; not a price; no verdict rests on it)" if str(av).strip() not in ("", "None", "0", "0.0") else "assessed value not on the parcel layer"),
                  "", "---", "- Complete and cited: site, district, lawful unit count, route, parking rule, yield-only price statement",
                  f"- UNREAD or MISSING: bedroom mix (parking count){'' if ask else '; active ask (none on an active listing or broker figure)'}",
                  "- Acceptance: see bounty/data/acceptance_run.md"]
            text = "\n".join(L) + "\n"
            yrow = {"town": slug, "printkey": pk, "address": e["address"], "district": e["district"], "lawful_units": u, "unit_rule": rule_txt, "lot_sf": e["lot_sf"], "design_floor_area": u * 795,
                    "price_form": TS.YIELD_FORM, "price_basis": "LAWFUL UNIT COUNT", "ask": "" if ask is None else round(float(ask[0])), "ask_basis": "" if ask is None else f"active ask {ask[1]}",
                    "route": RY.get("approval_route") or "as-of-right", "owner": owner, "class": cls, "status": st_y}
            TS.check_yield_row(yrow); TS.check_yield_brief(slug, pk, text)
            ybriefs[re.sub(r"[^A-Za-z0-9._-]+", "_", pk) + ".md"] = text; yfinder.append(yrow); continue
        d, units, bsf = e["district"], e["units"], float(e["bsf"])
        k = norm_addr(e["address"] or "")
        ask = ASKS.get(pk)                                                   # active listing asks only (an ask that is no longer active is not in ASKS)
        rec = SALES.get(("pid", pk)) or SALES.get(("addr", k))               # recorded sale: display-only background context
        ap = APPROVED.get((slug, pk))
        basis = "NO ACTUAL PRICE" if ask is None else "BROKER-CONFIRMED" if "broker" in ask[2] else "LIVE ASK"
        PF = TS.price_fields(bsf, None if ask is None else float(ask[0]), basis)   # the only constructor of price fields; it cannot see `rec`
        askv, psf, band, screen = PF["ask"], PF["psf"], PF["band"], PF["screen"]
        ctx = TS.recorded_context(float(rec[0]), rec[1], rec[2]) if rec else ""
        HL, HH = TS.hard_band()
        ap_txt = f"approvals on record (not a price tier; the two lines govern): {ap['source']}" if ap else ""
        av = p.get("Assessed_Total") or p.get("assessed_total") or ""
        av_ref = f"assessed total ${float(av):,.0f} on the {B['basis'].split(' (')[0]} (reference only; not a price; no verdict rests on it)" if str(av).strip() not in ("", "None", "0", "0.0") else "assessed value not on the parcel layer"
        cama_sale = ""
        if R.get("sales", {}).get("kind") == "nj_modiv_ref" and str(p.get("SALE_PRICE") or "").strip() not in ("", "0", "None"):
            cama_sale = (f"Latest deed on the MOD-IV record: ${float(p['SALE_PRICE']):,.0f} (deed date {p.get('DEED_DATE') or 'not on the record'}, YYMMDD; sales code {str(p.get('SALES_CODE') or '').strip() or 'blank'}); "
                         "the MOD-IV sales-price code is not an arm's-length flag, so reference only (route: NJ Treasury SR1A sales file for this parcel)")
        if p.get("Sale_Price") not in (None, "", "0", "0.0", "None"):
            cama_sale = f"Assessor's last sale on the CAMA record: ${float(p['Sale_Price']):,.0f} ({(p.get('Sale_Date') or '')[:10] or 'sale date not on the record'}); no arm's-length flag on the CAMA layer, so reference only"
        addr = e["address"] or f"Parcel {pk} (no street address on the parcel layer)"
        HP = rel.get("held_parcels", {})   # Dec 20: parcels held by name inside a town, each with its printed reason (town_release.json)
        st_p, bn_p = (status, banner) if pk not in HP else (f"HELD by name: {HP[pk]['why']}", f"**HELD by name ({HP[pk]['by']}, {HP[pk]['date']}): {HP[pk]['why']}. Not live until the hold is closed.**")
        FB = rel.get("form_based", {})   # Dec 23: a released town can hold its form-based districts as a group (as Yonkers and Port Chester do), named in town_release.json
        if pk not in HP and FB.get("held") and e["district"] in FB.get("districts", []):
            st_p, bn_p = "HELD for Muse verification (form-based massing)", f"**HELD: not live until Muse verifies ({e["district"]}: form-based massing convention of {FB['date']}; the town itself is released).**"
        RT = rule_at(R["districts"].get(d), e["lot_sf"])   # Dec 27: route and count text from the lot's tier where the tier sets them
        lines = [f"# {addr} ({pk}), {R['name']}", "", bn_p, "",
                 "## 1. Site",
                 f"- Parcel {pk}; lot {e['lot_sf']:,} SF ({B.get('lot_basis', 'parcel layer')}); land use {cls or 'MISSING on the parcel layer'}; owner of record {owner or B.get('owner_missing', 'MISSING on the parcel layer')} ({vintage})",
                 f"- District {d}; basis: {e['district_basis']}",
                 *((["## 2. Lawful envelope (approval route)", f"- Route: {RT['approval_route']}; the envelope is what the zoning itself allows, not shrunk for the approval, and a cap the code sets for the route prints separately as a route cap"]) if RT.get("approval_route") else ["## 2. As-of-right envelope"]),   # Nikko, Dec 25, 2026: as-of-right where it applies; approval-route briefs carry the lawful envelope under their own heading with the route named
                 TS.units_line(units, bsf, e['envelope_basis'], RT.get("count_open"))]
        if e["flags"]: lines.append(f"- Flags (not priced): {e['flags']}")
        PG = R["districts"].get(d, {}).get("plan_governs")   # Dec 26: a redevelopment plan supersedes the town code for its area; the code's own town lines print only where the plan applies them (keep regex)
        keep = (lambda x: bool(re.search(PG["keep"], x))) if PG else (lambda x: True)
        lines += [f"- {x}" for x in R.get("flags_all", []) if keep(x) and not (pk in R.get("parcel_districts", {}) and re.match(r"District from (the assessor|the \d{4} county depiction)", x))]   # a parcel whose district comes from a named list or map does not carry the assessor-field or county-depiction caveat (Dec 27, D-23: its basis line names the adopted map)
        if sales_gap: lines.append(f"- {sales_gap}")
        lines += [f"- {x}" for x in R.get("town_lines", []) if keep(x)]
        if PG: lines += [f"- {x}" for x in PG.get("lines", [])]
        lines += [f"- {x}" for x in R.get("parcel_flags", {}).get(pk, [])]   # per-parcel labeled notes from an adopted-map read (overlays shown on the adopted map; never a basis change)
        lines += [(f"- Parking: {PG['parking']}" if PG and PG.get("parking") else f"- Parking: {R['parking']}, in spaces ({R['parking_source']}); bedroom mix not set, so the count prints as a rule; no parking cost"),
                  "## 3. Price",
                  *TS.price_section(bsf, PF, None if askv is None else f"{'broker-confirmed ' if basis == 'BROKER-CONFIRMED' else 'listing '}{ask[1]}; {ask[2]}", (R["districts"].get(e["district"], {}).get("design_bsf_note") if isinstance(R["districts"].get(e["district"]), dict) and pk not in R.get("parcel_envelopes", {}) else None), units, TS.town_unit_basis(R["name"], e["envelope_basis"], bsf), bsf_label=("envelope BSF (flagged readings, see section 2)" if pk in R.get("parcel_envelopes", {}) else "convention-envelope BSF (PLATFORM CONVENTION height)" if isinstance(R["districts"].get(e["district"]), dict) and "CONVENTION" in R["districts"][e["district"]].get("env_label", "") else None)),   # Dec 22 ladder
                  *([f"- {ap_txt}"] if ap_txt else []),
                  *([f"- {ctx}"] if ctx else []),
                  f"- Assessed value: {av_ref}",
                  *([f"- {cama_sale}"] if cama_sale and not ctx else []),
                  f"- Hard cost: ${bsf * HL:,.0f} to ${bsf * HH:,.0f} (${HL} to ${HH}/SF; $200 is a floor)",
                  "", "---",
                  f"- Complete and cited: site, district, envelope, parking rule, ceiling (max) $125 with the standard ceiling $120 alongside, opening offer $80-$100, hard-cost band" + (", active ask $/BSF and band" if askv is not None else ""),
                  f"- UNREAD or MISSING: {'' if TS.LAWFUL_MARK in e['envelope_basis'] else 'lawful unit count (the units shown are a design scenario @795, named open in section 2); '}bedroom mix (parking count){'' if askv is not None else '; active ask (none on an active listing or broker figure)'}" + ("; " + "; ".join(x for x in [e['flags']] if 'UNREAD' in x) if 'UNREAD' in e['flags'] else ""),
                  "- Acceptance: see bounty/data/acceptance_run.md"]
        text = "\n".join(lines) + "\n"
        row = {"town": slug, "printkey": pk, "address": e["address"], "district": d, "units": units, "bsf": int(bsf), "lot_sf": e["lot_sf"], "price_basis": basis,
               "ask": "" if askv is None else round(askv), "ask_basis": "" if ask is None else (f"broker-confirmed {ask[1]}" if basis == "BROKER-CONFIRMED" else f"active ask {ask[1]}"),
               "ask_per_bsf": "" if psf is None else round(psf, 2), "ask_band": band or "", "ceiling_125": PF["ceiling_125"], "ceiling_120": PF["ceiling_120"], "rung_110": PF["rung_110"], "rung_100": PF["rung_100"], "rung_90": PF["rung_90"], "rung_80": PF["rung_80"], "opening_low": PF["opening_low"], "opening_high": PF["opening_high"], "price_lines": TS.PRICE_LINES, "market": PF["market"],
               "hard_low_psf": HL, "hard_high_psf": HH, "recorded_sale_context": ctx, "screen": screen, "owner": owner, "class": cls, "status": st_p}
        TS.check_row({k: row[k] for k in TS.FIELDS}); TS.check_brief(slug, pk, text)   # fail closed: one violation stops the town build
        atomic_write(os.path.join(out_dir, re.sub(r"[^A-Za-z0-9._-]+", "_", pk) + ".md"), text)
        finder.append({k: row[k] for k in TS.FIELDS})
    finder.sort(key=lambda x: (x["ask_per_bsf"] == "", x["ask_per_bsf"] if x["ask_per_bsf"] != "" else 0, -x["bsf"]))
    cols = list(TS.FIELDS)
    guard.commit_dir(final_dir, f"town_{slug}", "briefs")   # swap the rebuilt briefs in only now (fails closed on an empty or collapsed build)
    with atomic_open(os.path.join(ROOT, "data", f"town_finder_{slug}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(finder)
    ydir = os.path.join(ROOT, "data", "town_yield_briefs", slug); yfp = os.path.join(ROOT, "data", f"town_yield_{slug}.csv")
    if yfinder or os.path.isdir(ydir):   # staged and swapped in like the priced briefs (no deletes here); a town that loses all its yield rows fails closed at the guard
        ystg = guard.stage_dir(ydir)
        for f_, tx in ybriefs.items(): atomic_write(os.path.join(ystg, f_), tx)
        guard.commit_dir(ydir, f"town_{slug}", "yield-only briefs")
        with atomic_open(yfp, "w", newline="") as fh:
            w = csv.DictWriter(fh, TS.YIELD_FIELDS); w.writeheader(); w.writerows(sorted(yfinder, key=lambda x: -x["lawful_units"]))
    summary = {"town": R["name"], "built": "2026-12-14", "status": status, "parcels": len(par), "parcels_without_district": missing_dist,
               "parcels_by_district": dict(dist_count), "excluded_district_parcels": sum(excl_count.values()),
               "multifamily_district_parcels": len(env),
               "held_district_parcels": {d: {"parcels": n, "why": R["held_districts"][d]} for d, n in held_count.items()},
               "unledgered_district_codes": dict(other_count), "briefs": len(finder), "yield_only_briefs": len(yfinder), "set_aside": dict(setaside),
               "screen": dict(Counter(x["screen"] for x in finder)), "recorded_sales_in_hand": len(SALES), "sales_gap": sales_gap, "asks_matched": len(ASKS),
               "units_6plus": sum(x["units"] for x in finder), "sources": {"parcels": meta.get("parcel_backbone"), "district_layer": meta.get("layers", {}).get(R["district_field"], {}).get("url"),
               "district_layer_last_edit": meta.get("layers", {}).get(R["district_field"], {}).get("last_edit"), "sales": meta.get("sales")}}
    atomic_write(os.path.join(ROOT, "data", f"town_build_{slug}.json"), json.dumps(summary, indent=1))
    print(f"{slug}: {len(par)} parcels ({missing_dist} without a district); {len(env)} in multifamily districts; {len(finder)} briefs at 6+ units{f" + {len(yfinder)} yield-only" if yfinder else ""}; set aside {dict(setaside)}; screen {summary['screen']}; sales {len(SALES)}, asks {len(ASKS)}")

if __name__ == "__main__":
    for s in sys.argv[1:]: run(s)
