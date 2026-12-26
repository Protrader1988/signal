#!/usr/bin/env python3
"""
validate_underwriting_t8.py — BOUNTY underwriting T8: brief reconciliation.

T1-T7 (validate_underwriting.py) validate the underwriting file internally.
They cannot catch a row that cites the right program family but prices the
WRONG route or the WRONG tier of its own site brief — the Boone failure class
(a generic 4% LIHTC route substituted for the brief's priced UAP + 485-x
route). T8 closes that hole by reconciling each priced row against the
platform's own per-site analysis:

  T8a  The route named in the row's aff_programs matches the brief's
       Job 9 BEST ROUTE (same program family and option/tier, program
       names normalized — not a string comparison).
  T8b  The unit count and tier SF stated in the row's aff text / notes
       match the brief's best-route tier (units exact within 1, SF
       within 1.5% — rounding).
  T8c  The row's aff_verdict agrees with the brief's best-stack outcome
       at the $200/SF floor (break-even >= $200 -> PENCILS;
       break-even < $200 -> FAILS), where the brief prints the figures.
  T8d  For rows priced from a zoning review instead of a brief (marker
       "priced from the zoning review"), the route/tier in the row
       matches the review's affordable_rule and envelope tiers in
       zoning.csv (units = tier SF / 680, the briefs' convention).

Applicability:
  - Rows with a brief AND a priced route claim in aff_programs are
    tested under T8a-c.
  - Rows whose aff text explicitly declines to credit the brief's route
    (e.g. "No valid route prices ... rests on the superseded ...") are
    reported as EXPLAINED DIVERGENCE, not failures: the row is a
    documented supersession of the brief, which is the opposite defect
    direction (row refuses a void brief).
  - Review-priced rows are tested under T8d.
  - All other rows are NOT APPLICABLE, listed with the reason.

Row -> brief mapping: zoning.csv parcel_id yields the lot BBL(s); briefs
are BBL-named files (assemblages are underscore-joined BBL sets). The
brief whose BBL set exactly equals the row's set wins; else the smallest
superset; else a member single-lot brief. Rows whose marker says "brief
best priced routes" (plural) are tested against each member lot's own
brief.

Usage:
  python3 validate_underwriting_t8.py underwriting.csv briefs_dir zoning.csv

Exit code 0 if no FAIL, 1 otherwise. Stdlib only.
"""

import csv
import os
import re
import sys

FLOOR = 200.0
SF_TOL = 0.015   # 1.5% rounding tolerance on tier SF
UNIT_TOL = 1     # unit counts are integers; allow off-by-one rounding


# ---------------------------------------------------------------- utilities

def money(s):
    return float(s.replace(",", ""))


def tier_class(text):
    """Normalize a tier label to standard / mih / affordable."""
    t = text.lower()
    if "standard" in t:
        return "standard"
    if "mih" in t:
        return "mih"
    if "affordable" in t or "uap" in t or "qualifying" in t:
        return "affordable"
    return None


def route_family(text):
    """Normalize a route string to (family, option)."""
    t = text.lower()
    m = re.search(r"mih option\s*(\d)", t)
    if m:
        return ("MIH", int(m.group(1)))
    if "uap" in t and "485" in t:
        return ("UAP+485X", None)
    if "485-x only" in t or "485x only" in t:
        return ("485X", None)
    if "485" in t:
        return ("485X", None)
    if "9% lihtc" in t:
        return ("LIHTC9", None)
    if "4% lihtc" in t:
        return ("LIHTC4", None)
    return (None, None)


def fam_str(fam):
    f, o = fam
    if f is None:
        return "?"
    return f + ((" Option %d" % o) if o else "")


# ---------------------------------------------------------------- briefs

BEST_RES = [
    # BEST: UAP + 485-x (affordable tier): recycles up to $217.16/SF, trapped none at $200
    re.compile(r"BEST:\s*(.+?)\s*\(([^)]+)\)(?::|,?\s*built to \d+ units:)\s*recycles up to \$([\d.]+)/SF", re.I),
    # NO STACK CLEARS: best is MIH Option 2 + 485-x (MIH tier) (break-even $177/SF, ...)
    re.compile(r"NO STACK CLEARS:\s*best is\s*(.+?)\s*\(([^)]+)\)\s*\(break-even \$([\d.]+)/SF", re.I),
    # looser fallback
    re.compile(r"best is\s*(.+?)\s*\(([^)]+)\)\s*\(break-even \$([\d.]+)/SF", re.I),
]

# "14 = qualifying affordable tier, 9,750 SF" / "99 = built-to-99 variant: ..." (SF optional)
UNIT_BASIS_RE = re.compile(r"(\d+)\s*=\s*([^,;:]+?)(?:[:,]\s*(?:floor area[^,;]*)?,?\s*([\d,]+)\s*SF|[:,])")


def parse_brief(path):
    """Return dict(route, tier, breakeven, tiers={class: (units, sf)}),
    or {"no_stack": True} when the brief's Job 9 prices NO PRICED STACK."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    best = None
    for line in text.splitlines():
        if "SUBSIDY ROUTE (Job 9)" not in line:
            continue
        if "NO PRICED STACK" in line:
            return {"no_stack": True}
        for rx in BEST_RES:
            m = rx.search(line)
            if m:
                best = {
                    "route": m.group(1).strip(),
                    "tier": m.group(2).strip(),
                    "be": float(m.group(3)),
                }
                bu = re.search(r"built to (\d+) units", line, re.I)
                if bu:
                    best["built_units"] = int(bu.group(1))
                break
        if best:
            break
    tiers = {}
    for m in UNIT_BASIS_RE.finditer(text):
        units, tname = int(m.group(1)), m.group(2)
        sf = money(m.group(3)) if m.group(3) else None
        tc = tier_class(tname)
        if tc and tc not in tiers:
            tiers[tc] = (units, sf)
    if best:
        best["family"] = route_family(best["route"])
        best["tier_class"] = tier_class(best["tier"])
        best["tiers"] = tiers
    return best


def brief_tier(best, row_tc):
    """The brief's (units, SF) for the BEST tier. The briefs' unit-basis
    lines call the MIH tier the 'qualifying affordable tier', so the two
    vocabularies are interchangeable for lookup."""
    if best.get("built_units"):
        # The BEST line's own built-to variant governs over the generic
        # unit-basis table (e.g. E 147th: BEST prices the built-to-99
        # variant; the table also carries the un-scaled 108-unit tier).
        return (best["built_units"], None)
    tiers = best.get("tiers", {})
    for tc in (best.get("tier_class"), row_tc, "affordable", "standard"):
        if tc and tc in tiers:
            return tiers[tc]
    return None


def brief_inventory(briefs_dir):
    inv = {}
    for fn in os.listdir(briefs_dir):
        if fn.endswith(".md"):
            bbls = frozenset(re.findall(r"\d{10}", fn))
            if bbls:
                inv[fn] = bbls
    return inv


def row_bbls(parcel_id):
    bbls = set(re.findall(r"\d{10}", parcel_id or ""))
    for m in re.finditer(r"(\d{6})(\d{4})-(\d{4})", parcel_id or ""):
        head, lo, hi = m.group(1), int(m.group(2)), int(m.group(3))
        if 0 <= hi - lo <= 40:
            for lot in range(lo, hi + 1):
                bbls.add("%s%04d" % (head, lot))
    return bbls


def pick_brief(bbls, inv):
    """Return (filename, mode) — exact set, superset, member, or plural list."""
    if not bbls:
        return None, None
    exact = [fn for fn, s in inv.items() if s == bbls]
    if exact:
        return sorted(exact)[0], "exact"
    supers = [fn for fn, s in inv.items() if s > bbls]
    if supers:
        return sorted(supers, key=lambda f: (len(inv[f]), f))[0], "superset"
    singles = [fn for fn, s in inv.items() if len(s) == 1 and s & bbls]
    if len(bbls) > 1 and len(singles) == len(bbls):
        return singles, "plural"
    if singles:
        return sorted(singles)[0], "member"
    return None, None


# ---------------------------------------------------------------- rows

def row_route_claim(aff):
    """The route claim = text before the basis marker parenthesis."""
    head = re.split(r"\((?:brief|priced|documented)", aff, flags=re.I)[0]
    return head.strip().rstrip(";").strip()


AFF_SENTENCE_MARKERS = ("aff", "485", "uap", "mih", "job 9", "stack", "subsidy")


def aff_scoped_text(aff, notes):
    """aff_programs plus only the affordable-track sentences of the notes
    (so conventional-track figures in the same notes are never compared
    against the brief's affordable tier)."""
    sents = re.split(r"(?<=[.;])\s+", notes or "")
    keep = [s for s in sents if any(mk in s.lower() for mk in AFF_SENTENCE_MARKERS)]
    return (aff or "") + " " + " ".join(keep)


TIER_HINTS = (("standard tier", "standard"), ("uap tier", "affordable"),
              ("qualifying tier", "affordable"), ("affordable tier", "affordable"),
              ("mih tier", "mih"))


def row_aff_figures(aff, notes, row_tc):
    """(units, tier SF) the row states for its affordable stack — taken
    from aff_programs first, else from aff-scoped notes sentences whose
    tier hints do not contradict the row's claimed tier. A figure tied
    to a different tier (e.g. a UAP-tier count on a standard-tier row)
    is never borrowed; ambiguity returns None (NOT CHECKABLE)."""
    m = re.search(r"(\d+)\s*[- ]units?\b", aff or "", re.I)
    if m:
        units = int(m.group(1))
        msf = re.search(r"([\d,]+)\s*SF", aff or "")
        return units, (money(msf.group(1)) if msf else None)
    text = aff_scoped_text(aff, notes)
    found = []
    for s in re.split(r"(?<=[.;])\s+", text):
        hints = {tc for w, tc in TIER_HINTS if w in s.lower()}
        if hints and row_tc and hints != {row_tc}:
            continue  # figure belongs to a different tier than the row claims
        for m in re.finditer(r"(\d+)\s*[- ]units?\b", s, re.I):
            msf = re.search(r"([\d,]+)\s*SF", s)
            found.append((int(m.group(1)), money(msf.group(1)) if msf else None))
    vals = {u for u, _ in found}
    if len(vals) != 1:
        return None, None
    units = vals.pop()
    sfs = {sf for u, sf in found if u == units and sf}
    return units, (sfs.pop() if len(sfs) == 1 else None)


DIVERGENT_MARKERS = ("no valid route", "not credited", "no route credited",
                     "rests on the superseded", "is not credited")


# ---------------------------------------------------------------- T8d

MIH_NEGATIONS = ("not in an mih", "not an mih", "no mih area", "outside an mih area",
                 "not in a mandatory", "no mih option", "records no mih",
                 "mih status for this lot not verified", "not an mih area")


def review_facts(zrow):
    """Extract (is_mih, mih_option, std_units680, std_sf, aff_sf).
    Tier units follow the briefs' convention: units = tier SF / 680
    (floored) unless the review prints the @680 count itself."""
    rule = zrow["affordable_rule"] or ""
    env = zrow["envelope_note"] or ""
    est = zrow["max_units_estimate"] or ""
    low_rule = rule.lower()
    negated = any(n in low_rule for n in MIH_NEGATIONS)
    is_mih = (not negated) and bool(
        re.search(r"MIH Area|Mandatory Inclusionary Housing Area|mih_opt\d", rule))
    mih_opt = None
    m = re.search(r"mih_opt(\d)", rule) or re.search(r"MIH Option\s*(\d)", rule)
    if m:
        mih_opt = int(m.group(1))
    std_units = std_sf = None
    m = re.search(r"governing ([\d,]+) SF std \(\d+ u @795 / (\d+) @680\)", env)
    if m:
        std_sf, std_units = money(m.group(1)), int(m.group(2))
    if std_sf is None:  # envelope_note empty on some reviews; tiers live in the estimate text
        for rx in (r"standard ([\d,]+) sf",
                   r"standard [\d.]+\s*x\s*[\d,]+\s*=\s*([\d,]+) sf",
                   r"standard\b[^;]*?=\s*([\d,]+)\s*sf"):
            m = re.search(rx, est, re.I)
            if m:
                std_sf = money(m.group(1))
                break
    if std_units is None and std_sf:
        std_units = int(std_sf // 680)
    aff_sf = None
    m = re.search(r"with qualifying affordable housing: ([\d,]+) sf", est, re.I) \
        or re.search(r"with UAP: ([\d,]+) sf", est, re.I)
    if m:
        aff_sf = money(m.group(1))
    if aff_sf is None:
        m = re.search(r"UAP affordable tier \+([\d,]+)", env)
        if m and std_sf:
            aff_sf = std_sf + money(m.group(1))
    return is_mih, mih_opt, std_units, std_sf, aff_sf


# ---------------------------------------------------------------- main

def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    uw_path, briefs_dir, zoning_path = argv[1], argv[2], argv[3]
    with open(uw_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with open(zoning_path, newline="", encoding="utf-8") as fh:
        zoning = {r["id"]: r for r in csv.DictReader(fh)}
    inv = brief_inventory(briefs_dir)

    results = {"T8a": [], "T8b": [], "T8c": [], "T8d": []}   # (status, label, detail)
    na = []            # (label, reason)
    divergences = []   # explained divergences

    # Dec 26, 2026 rulings, enforced here as well as in validate_underwriting.py T3/T6:
    # the aff_verdict value UNVERIFIED is renamed NOT DETERMINED, and max_land_per_unit is retired
    # (no $/unit screen anywhere on the platform). The old value or the retired column fails T8c.
    if rows and "max_land_per_unit" in rows[0]:
        results["T8c"].append(("FAIL", "underwriting.csv", "retired column max_land_per_unit present (no $/unit screen, Dec 26, 2026)"))
    for r in rows:
        if (r.get("aff_verdict") or "").strip() == "UNVERIFIED":
            results["T8c"].append(("FAIL", "%s | %s" % (r["site_id"], r["address"]),
                                   "aff_verdict UNVERIFIED is retired; the value is NOT DETERMINED (Dec 26, 2026)"))

    for r in rows:
        label = "%s | %s" % (r["site_id"], r["address"])
        aff = r["aff_programs"] or ""
        notes = r["notes"] or ""
        low = aff.lower()

        # ---- review-priced rows -> T8d
        if "priced from the zoning review" in low:
            zr = zoning.get(r["site_id"])
            if zr is None:
                results["T8d"].append(("FAIL", label, "no zoning review row for site_id"))
                continue
            is_mih, mih_opt, std_units, std_sf, aff_sf = review_facts(zr)
            fam = route_family(row_route_claim(aff))
            tc = tier_class(aff)
            units = row_aff_figures(aff, notes, tc)[0]
            problems = []
            if is_mih:
                if fam[0] != "MIH" or (mih_opt and fam[1] != mih_opt):
                    problems.append("review is MIH%s but row route is %s"
                                    % ((" Option %d" % mih_opt) if mih_opt else "", fam_str(fam)))
                want_units = int(aff_sf // 680) if aff_sf else None
            else:
                if fam[0] not in ("UAP+485X", "485X"):
                    problems.append("review is non-MIH (UAP/485-x family) but row route is %s"
                                    % fam_str(fam))
                if tc == "standard":
                    want_units = std_units
                else:
                    want_units = int(aff_sf // 680) if aff_sf else None
            if want_units is not None and units is not None \
                    and abs(units - want_units) > UNIT_TOL:
                problems.append("row carries %d units; review tier gives %d (SF/680)"
                                % (units, want_units))
            if problems:
                results["T8d"].append(("FAIL", label, "; ".join(problems)))
            elif want_units is None or units is None:
                results["T8d"].append(("NOT CHECKABLE", label,
                                       "review tier units or row units unparseable "
                                       "(review aff_sf=%s std_units=%s; row units=%s)"
                                       % (aff_sf, std_units, units)))
            else:
                results["T8d"].append(("PASS", label,
                                       "route %s, tier %s, %d units vs review %d"
                                       % (fam_str(fam), tc, units, want_units)))
            continue

        # ---- brief mapping
        zr = zoning.get(r["site_id"])
        bbls = row_bbls(zr["parcel_id"]) if zr else set()
        if not bbls:
            m = re.match(r"nyc-(\d{10})$", r["site_id"])
            if m:
                bbls = {m.group(1)}
        picked, mode = pick_brief(bbls, inv) if bbls else (None, None)
        has_brief = picked is not None
        head_low = row_route_claim(aff).lower()
        no_route_head = head_low.startswith(("none", "no mandatory", "no affordable", "no valid"))
        has_route_claim = (not no_route_head) and (
            "brief best priced route" in low
            or route_family(row_route_claim(aff))[0] is not None
            and ("tier" in low or "485" in low or "mih" in low))
        divergent = any(mk in low for mk in DIVERGENT_MARKERS)

        if not has_brief:
            na.append((label, "no brief in bounty/data/briefs for its BBL(s)"))
            continue
        if divergent:
            divergences.append((label, "row explicitly declines the brief's route "
                                       "(documented supersession); brief file %s" % (picked,)))
            continue
        if "brief best priced route" not in low and not has_route_claim \
                and "job 9" not in low and "priced stack" not in low:
            na.append((label, "has brief %s but aff basis is not a priced route claim" % (picked,)))
            continue

        # ---- T8a-c against the brief(s)
        brief_files = picked if mode == "plural" else [picked]
        briefs = []
        unparsed = []
        for fn in brief_files:
            b = parse_brief(os.path.join(briefs_dir, fn))
            (briefs if b else unparsed).append(b or fn)
        if unparsed:
            for sub in ("T8a", "T8b", "T8c"):
                results[sub].append(("NOT CHECKABLE", label,
                                     "Job 9 BEST line unparseable in %s" % ", ".join(unparsed)))
            continue
        if any(b.get("no_stack") for b in briefs):
            # The brief itself prices NO PRICED STACK: agreement means the
            # row claims no priced route and fails the affordable track.
            if no_route_head and r["aff_verdict"] == "FAILS":
                results["T8a"].append(("PASS", label,
                                       "brief prices NO PRICED STACK and the row claims none (%s)"
                                       % ", ".join(brief_files)))
                results["T8c"].append(("PASS", label,
                                       "brief prices no stack; row aff_verdict=FAILS agrees"))
                results["T8b"].append(("NOT CHECKABLE", label, "no tier is priced in the brief"))
            else:
                results["T8a"].append(("FAIL", label,
                                       "brief prices NO PRICED STACK but the row claims a route: %s"
                                       % aff[:100]))
                results["T8c"].append(("FAIL", label,
                                       "brief prices no stack but row aff_verdict=%s" % r["aff_verdict"]))
                results["T8b"].append(("NOT CHECKABLE", label, "no tier is priced in the brief"))
            continue

        row_fam = route_family(row_route_claim(aff))
        row_tc = tier_class(aff)
        units, sf = row_aff_figures(aff, notes, row_tc)

        # T8a — route + tier
        bad = [b for b in briefs
               if b["family"] != row_fam or (b["tier_class"] and row_tc and b["tier_class"] != row_tc)]
        if bad:
            results["T8a"].append(("FAIL", label,
                                   "row route %s (%s) vs brief BEST %s (%s) in %s"
                                   % (fam_str(row_fam), row_tc,
                                      fam_str(bad[0]["family"]), bad[0]["tier_class"],
                                      ", ".join(brief_files))))
        else:
            results["T8a"].append(("PASS", label,
                                   "route %s, tier %s == brief BEST (%s)"
                                   % (fam_str(row_fam), row_tc, ", ".join(brief_files))))

        # T8b — units / tier SF (plural rows: the brief tiers SUM)
        tiers = [brief_tier(b, row_tc) for b in briefs]
        probs = []
        if any(t is None for t in tiers):
            results["T8b"].append(("NOT CHECKABLE", label,
                                   "brief tier basis unparseable in %s" % ", ".join(brief_files)))
        else:
            bu = sum(t[0] for t in tiers)
            bsf = sum(t[1] for t in tiers) if all(t[1] for t in tiers) else None
            if units is not None and abs(units - bu) > UNIT_TOL:
                probs.append("row %d units vs brief tier %d" % (units, bu))
            if sf is not None and bsf is not None and abs(sf - bsf) > SF_TOL * bsf:
                probs.append("row %s SF vs brief tier %s SF" % (format(int(sf), ","), format(int(bsf), ",")))
            if probs:
                results["T8b"].append(("FAIL", label, "; ".join(probs)))
            elif units is None and sf is None:
                results["T8b"].append(("NOT CHECKABLE", label,
                                       "row states no affordable-tier units/SF in its aff text/notes"))
            else:
                results["T8b"].append(("PASS", label,
                                       "units %s, SF %s vs brief tier (%d, %s)"
                                       % (units, sf, bu, bsf)))

        # T8c — verdict vs brief outcome at the floor
        probs = []
        for b in briefs:
            clears = b["be"] >= FLOOR
            if clears and r["aff_verdict"] != "PENCILS":
                probs.append("brief BE $%.2f clears $200 but row aff_verdict=%s"
                             % (b["be"], r["aff_verdict"]))
            if not clears and r["aff_verdict"] != "FAILS":
                probs.append("brief BE $%.2f is below $200 but row aff_verdict=%s"
                             % (b["be"], r["aff_verdict"]))
        if probs:
            results["T8c"].append(("FAIL", label, "; ".join(probs)))
        else:
            results["T8c"].append(("PASS", label,
                                   "aff_verdict %s vs brief BE %s"
                                   % (r["aff_verdict"], ["$%.2f" % b["be"] for b in briefs])))

    # ---- report
    fails = 0
    print("=" * 78)
    print("T8 BRIEF RECONCILIATION — underwriting.csv vs bounty/data/briefs + zoning.csv")
    print("=" * 78)
    for sub in ("T8a", "T8b", "T8c", "T8d"):
        items = results[sub]
        npass = sum(1 for s, _, _ in items if s == "PASS")
        nfail = sum(1 for s, _, _ in items if s == "FAIL")
        nnc = sum(1 for s, _, _ in items if s == "NOT CHECKABLE")
        fails += nfail
        print("\n%s: PASS %d / FAIL %d / NOT CHECKABLE %d" % (sub, npass, nfail, nnc))
        for status, label, detail in items:
            if status != "PASS":
                print("  [%s] %s — %s" % (status, label, detail))
    print("\nNOT APPLICABLE rows: %d" % len(na))
    for label, reason in na:
        print("  [N/A] %s — %s" % (label, reason))
    print("\nEXPLAINED DIVERGENCES: %d" % len(divergences))
    for label, why in divergences:
        print("  [DIV] %s — %s" % (label, why))
    tested = sum(len(v) for v in results.values())
    print("\nSub-test results: %d | FAIL total: %d" % (tested, fails))
    print("OVERALL: %s" % ("FAIL" if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
