#!/usr/bin/env python3
"""BOUNTY underwriting.csv regression validator (stdlib only).

Encodes the standing rules whose violation produced the Dec 13, 2026
underwriting defects, so the failure class cannot silently recur:

  T1  No blank aff_programs or aff_verdict on any row.
  T2  No generic affordable basis: aff_programs must carry at least one
      site-specific marker (code citation, named program/district, or an
      explicit route-source phrase). A bare list of program names fails.
  T3  Verdict vocabulary for conv_verdict / aff_verdict / combined_verdict.
  T4  Verdict logic: combined PENCILS requires a PENCILS track;
      combined CEILING-ONLY requires no live price; a row priced on an ASK
      basis must not be combined CEILING-ONLY; any parcel listed in
      listing_status.json as OFF-MARKET / PENDING / SOLD must carry no live
      ask and must not be combined PENCILS/OFFERABLE (LA4).
  T5  Arithmetic identities (tolerance 1.5%): supportable loan vs NOI under
      the bank rule (lesser of 70% of value at a 6.25% cap and the 1.20x
      DSCR loan at 6.75%/30-yr); yield_on_cost = NOI / total_dev_cost;
      max_land_value vs the 6.5% yield test (priced rows; total_dev_cost
      includes land at ask); offer_price <= asking_price; offer equals the
      conventional clamp min(max(max_land,0), ask) or equals the full ask
      on a combined-PENCILS row; cut_pct_needed consistent with ask/offer.
  T6  Every NOT DETERMINED row's notes must name a resolving source / missing
      input (pattern match; borderline rows reported as WARN, not FAIL,
      when a weaker naming pattern is present).
  T7  Duplicate site_id check; zoning.csv coverage accounting (report-only).

Usage:
  python3 validate_underwriting.py underwriting.csv [zoning.csv] [listing_status.json]

Exit code is non-zero if any test FAILs. WARNs do not fail the run.
"""

import csv
import json
import re
import sys

TOL = 0.015  # 1.5%

VOCAB_TRACK = {"PENCILS", "FAILS", "TIGHT", "UNVERIFIED", "STRETCH",
               "OFFERABLE", "CEILING-ONLY", "BENCHED"}
# Dec 26, 2026 ruling: the aff_verdict value UNVERIFIED is renamed NOT DETERMINED platform-wide.
# The old value now fails T3 on aff_verdict; T6 applies to NOT DETERMINED.
AFF_UNDETERMINED = "NOT DETERMINED"
VOCAB_AFF = (VOCAB_TRACK - {"UNVERIFIED"}) | {AFF_UNDETERMINED}
# Dec 26, 2026 ruling: no $/unit screen anywhere on the platform; max_land_per_unit is dropped.
RETIRED_COLUMNS = {"max_land_per_unit"}
VOCAB_COMBINED = {"PENCILS", "FAILS", "TIGHT", "UNVERIFIED", "STRETCH",
                  "OFFERABLE", "CEILING-ONLY", "BENCHED"}

# Site-specific markers for T2. A generic basis is a bare list of program
# family names ("4% LIHTC; HDC; HPD NCF; 485-x") with none of these.
MARKER_PATTERNS = [
    r"Sec\s*\d", r"§", r"\bCh\.?\s*\d", r"\bArt(?:icle)?\s+(?:XV|\d)",
    r"\bOption\s*[A-Z0-9]", r"brief best priced route",
    r"priced from the zoning review", r"no mandatory set-aside",
    r"DETERMINED to attach", r"No valid route", r"none as-of-right",
    r"None -", r"\bMIH\b", r"\bUAP\b", r"485-x", r"\bIZO\b",
    r"set-aside", r"ZR\s*\d", r"\bCGS\b", r"\bUHAC\b",
    r"Redevelopment Plan", r"none priced", r"BARRED",
]
MARKER_RE = re.compile("|".join(MARKER_PATTERNS), re.IGNORECASE)

# T6: strong patterns name the resolving source outright; weak patterns
# gesture at one and earn a WARN.
T6_STRONG = re.compile(
    r"confirming source|would price it|resolving source|term sheet|"
    r"published at|published by|confirmable only|named fetch item",
    re.IGNORECASE)
T6_WEAK = re.compile(
    r"published|named|missing|not in any source|no .* exists in any source|"
    r"what would|unverified",
    re.IGNORECASE)


def num(value):
    if value is None:
        return None
    s = str(value).replace(",", "").replace("$", "").strip()
    if s in ("", "-", "n/a", "N/A"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def rel_diff(a, b):
    return abs(a - b) / max(abs(b), 1.0)


class TestResult:
    def __init__(self, name):
        self.name = name
        self.failures = []
        self.warnings = []
        self.notes = []

    @property
    def status(self):
        return "FAIL" if self.failures else "PASS"


def load_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def t1(rows):
    r = TestResult("T1 no blank affordable fields")
    for row in rows:
        sid = row.get("site_id", "?")
        if not (row.get("aff_programs") or "").strip():
            r.failures.append(f"{sid}: aff_programs is blank")
        if not (row.get("aff_verdict") or "").strip():
            r.failures.append(f"{sid}: aff_verdict is blank")
    return r


def t2(rows):
    r = TestResult("T2 no generic affordable basis")
    for row in rows:
        prog = row.get("aff_programs") or ""
        if prog.strip() and not MARKER_RE.search(prog):
            r.failures.append(
                f"{row.get('site_id', '?')}: aff_programs has no site-specific "
                f"marker (generic basis?): {prog[:100]!r}")
    return r


def t3(rows):
    r = TestResult("T3 verdict vocabulary")
    for col in sorted(RETIRED_COLUMNS & set(rows[0].keys() if rows else [])):
        r.failures.append(f"retired column present: {col} (no $/unit screen, Dec 26, 2026)")
    for row in rows:
        sid = row.get("site_id", "?")
        for col, vocab in (("conv_verdict", VOCAB_TRACK),
                           ("aff_verdict", VOCAB_AFF),
                           ("combined_verdict", VOCAB_COMBINED)):
            v = (row.get(col) or "").strip()
            if v and v not in vocab:
                r.failures.append(f"{sid}: {col}={v!r} not in vocabulary")
    return r


def t4(rows, listing_status):
    r = TestResult("T4 verdict logic / price basis (LA4)")
    has_price_basis = bool(rows) and "price_basis" in rows[0]
    if not has_price_basis:
        r.notes.append(
            "file has no price_basis column; price basis inferred from "
            "asking_price presence (blank ask = ceiling-only basis)")
    offmarket_ids = set()
    if listing_status:
        for key, entry in listing_status.items():
            if key.startswith("_") or not isinstance(entry, dict):
                continue
            status = str(entry.get("status", "")).upper()
            if status in ("OFF-MARKET", "PENDING", "PENDING-WITHDRAWN", "SOLD"):
                offmarket_ids.add(key)
    for row in rows:
        sid = row.get("site_id", "?")
        conv = (row.get("conv_verdict") or "").strip()
        aff = (row.get("aff_verdict") or "").strip()
        comb = (row.get("combined_verdict") or "").strip()
        ask = num(row.get("asking_price"))
        if has_price_basis:
            basis = (row.get("price_basis") or "").strip().upper()
        else:
            basis = "ASK" if ask else "CEILING-ONLY"
        if comb == "PENCILS" and "PENCILS" not in (conv, aff):
            r.failures.append(
                f"{sid}: combined PENCILS but neither track is PENCILS "
                f"(conv={conv}, aff={aff})")
        if comb == "CEILING-ONLY" and basis == "ASK":
            r.failures.append(
                f"{sid}: combined CEILING-ONLY but row carries a live ask "
                f"(asking_price={row.get('asking_price')})")
        if basis != "ASK" and comb not in ("CEILING-ONLY", "BENCHED", ""):
            # Unpriced rows may only print ceiling math (BENCHED rows are
            # parked on a separate defect and carry their own banner).
            r.failures.append(
                f"{sid}: no live price but combined_verdict={comb} "
                f"(expected CEILING-ONLY)")
        # listing_status cross-check: match on the parcel key embedded in
        # site_id (e.g. yon-1.-176-29 -> 1.-176-29) or the raw site_id.
        keys = {sid}
        parts = sid.split("-", 1)
        if len(parts) == 2:
            keys.add(parts[1])
        if keys & offmarket_ids:
            if ask:
                r.failures.append(
                    f"{sid}: parcel is OFF-MARKET in listing_status.json but "
                    f"carries a live asking_price={row.get('asking_price')}")
            if comb in ("PENCILS", "OFFERABLE"):
                r.failures.append(
                    f"{sid}: parcel is OFF-MARKET in listing_status.json but "
                    f"combined_verdict={comb}")
    return r


# Annual debt service per $1 of loan at 6.75% / 30 years.
_MORT_CONST = 12 * (0.0675 / 12) / (1 - (1 + 0.0675 / 12) ** -360)


AFF_ML_RE = re.compile(r"\bMax land aff\b(?!\s*\(retired)[^$\n]{0,40}\$(-?[\d,]+)", re.IGNORECASE)


def aff_max_land(notes):
    """Labeled affordable-track max supportable land in the notes ('Max land aff $N'); None if absent.
    Figures labeled as retired debt ('max land aff (retired 5.75% HDC debt) $N') are excluded."""
    hits = [m for m in AFF_ML_RE.finditer(notes) if "retired" not in m.group(0).lower()]
    return float(hits[-1].group(1).replace(",", "")) if hits else None


def t5(rows):
    r = TestResult("T5 arithmetic identities (bank rule / 6.5% yield test)")
    for row in rows:
        sid = row.get("site_id", "?")
        noi = num(row.get("noi_conv"))
        tdc = num(row.get("total_dev_cost"))
        ask = num(row.get("asking_price"))
        loan = num(row.get("supportable_loan_conv"))
        ml = num(row.get("max_land_value"))
        off = num(row.get("offer_price"))
        cut = num(row.get("cut_pct_needed"))
        yoc = num(row.get("yield_on_cost_pct"))
        if noi is not None and loan is not None:
            expected = min(0.70 * noi / 0.0625, (noi / 1.20) / _MORT_CONST)
            if rel_diff(loan, expected) > TOL:
                r.failures.append(
                    f"{sid}: supportable_loan_conv={loan:,.0f} vs bank-rule "
                    f"{expected:,.0f} from NOI {noi:,.0f}")
        if noi is not None and tdc:
            if yoc is not None and abs(yoc - noi / tdc * 100) > 0.15:
                r.failures.append(
                    f"{sid}: yield_on_cost_pct={yoc} vs NOI/TDC "
                    f"{noi / tdc * 100:.2f}")
            # max_land identity holds on priced rows: total_dev_cost
            # includes land at ask, so max land = NOI/6.5% - (TDC - ask).
            # Ceiling rows carry the $/BSF ceiling figure instead and are
            # excluded by design (noted, not failed).
            if ask and ml is not None:
                expected_ml = noi / 0.065 - (tdc - ask)
                if rel_diff(ml, expected_ml) > TOL:
                    r.failures.append(
                        f"{sid}: max_land_value={ml:,.0f} vs 6.5% yield test "
                        f"{expected_ml:,.0f}")
        if ask and off is not None:
            if off > ask * (1 + TOL):
                r.failures.append(
                    f"{sid}: offer_price={off:,.0f} exceeds asking_price="
                    f"{ask:,.0f}")
            comb = (row.get("combined_verdict") or "").strip()
            if ml is not None:
                # Dec 26, 2026: the clamp follows the better track, as the combined verdict does:
                # better = max(conventional max land, affordable max land). The affordable figure is
                # read from the row's labeled notes phrase "Max land aff $N" (retired-debt figures,
                # "max land aff (retired ...)", are not a track and are never read).
                aff_ml = aff_max_land(row.get("notes") or "")
                better_aff = bool(re.search(r"[Bb]etter track:\s*affordable", row.get("notes") or ""))
                if better_aff and aff_ml is None and not (abs(off - ask) <= max(1.0, TOL * ask) and comb == "PENCILS"):
                    r.failures.append(f"{sid}: notes name the affordable track as better but carry no labeled 'Max land aff $N' figure")
                better = ml if aff_ml is None else max(ml, aff_ml)
                clamp = min(max(better, 0.0), ask)
                at_ask_pencils = (abs(off - ask) <= max(1.0, TOL * ask)
                                  and comb == "PENCILS")
                if rel_diff(off, clamp) > TOL and not at_ask_pencils:
                    r.failures.append(
                        f"{sid}: offer_price={off:,.0f} vs better-track clamp "
                        f"{clamp:,.0f} (conv max land {ml:,.0f}"
                        + (f", aff max land {aff_ml:,.0f}" if aff_ml is not None else "")
                        + "; and not an at-ask PENCILS row)")
            if cut is not None:
                expected_cut = (ask - off) / ask * 100
                if abs(cut - expected_cut) > 1.5:
                    r.failures.append(
                        f"{sid}: cut_pct_needed={cut} vs (ask-offer)/ask "
                        f"{expected_cut:.1f}")
    r.notes.append(
        "max_land identity checked on priced rows only; ceiling rows carry "
        "the $/BSF ceiling figure by design (LA4)")
    return r


def t6(rows):
    r = TestResult("T6 NOT DETERMINED rows name a resolving source")
    for row in rows:
        if (row.get("aff_verdict") or "").strip() != AFF_UNDETERMINED:
            continue
        sid = row.get("site_id", "?")
        notes = (row.get("notes") or "") + " " + (row.get("aff_programs") or "")
        if T6_STRONG.search(notes):
            continue
        if T6_WEAK.search(notes):
            r.warnings.append(
                f"{sid}: NOT DETERMINED names an input only weakly (WARN) - "
                f"no explicit resolving-source phrase")
        else:
            r.failures.append(
                f"{sid}: NOT DETERMINED but notes name no resolving source or "
                f"missing input")
    return r


def t7(rows, zoning_rows):
    r = TestResult("T7 site_id integrity / zoning coverage (report-only)")
    seen = {}
    for row in rows:
        sid = row.get("site_id", "")
        seen[sid] = seen.get(sid, 0) + 1
    for sid, n in seen.items():
        if n > 1:
            r.failures.append(f"{sid}: duplicate site_id ({n} rows)")
    if zoning_rows is not None:
        zids = [z.get("id", "") for z in zoning_rows]
        zset = set(zids)
        uset = set(seen)
        only_uw = sorted(uset - zset)
        only_z = sorted(zset - uset)
        r.notes.append(f"zoning.csv reviewed ids: {len(zset)}; "
                       f"underwriting ids: {len(uset)}")
        r.notes.append(f"underwriting ids with no zoning review id "
                       f"(report-only): {only_uw}")
        r.notes.append(f"zoning reviews with no underwriting row "
                       f"(report-only): {only_z}")
    else:
        r.notes.append("zoning.csv not supplied; coverage accounting skipped")
    return r


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    rows = load_rows(argv[1])
    zoning_rows = load_rows(argv[2]) if len(argv) > 2 else None
    listing_status = None
    if len(argv) > 3:
        with open(argv[3], encoding="utf-8") as f:
            listing_status = json.load(f)
    results = [t1(rows), t2(rows), t3(rows), t4(rows, listing_status),
               t5(rows), t6(rows), t7(rows, zoning_rows)]
    print(f"underwriting.csv validation - {len(rows)} rows\n")
    any_fail = False
    for res in results:
        any_fail = any_fail or bool(res.failures)
        print(f"{res.name}: {res.status} "
              f"({len(res.failures)} failures, {len(res.warnings)} warnings)")
        for note in res.notes:
            print(f"  note: {note}")
        for w in res.warnings:
            print(f"  WARN: {w}")
        for f_ in res.failures:
            print(f"  FAIL: {f_}")
    print(f"\nOVERALL: {'FAIL' if any_fail else 'PASS'}")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
