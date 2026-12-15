"""Structural rules for town-stage briefs (Nikko, Dec 14, 2026). Fail-closed: every check raises; nothing is coerced, filled or defaulted.

 1. Price basis is an enumerated field: LIVE ASK / BROKER-CONFIRMED / RECORDED SALE (reference only) / NO ACTUAL PRICE. No other value is writable.
 2. $/BSF computes only from a real price. With no real price the brief prints ceiling math only; a recorded sale never carries a verdict.
    Ceiling = lawful BSF x $120, or x $125 only where approvals are in hand (a sourced approvals_in_hand row).
 3. Hard cost is a band of $200-250/SF; any value outside 200-250 is rejected, so a brief below the $200 floor cannot be generated.
 4. Town-stage briefs have no rent, tax, NOI or debt fields: the schema below is closed, and the brief text is checked for those inputs.
 5. Missing inputs render only as named open items ("UNREAD or MISSING: ..."); a blank, None, nan or placeholder value is rejected.
"""
import re

class SchemaError(ValueError):
    pass

PRICE_BASIS = ("LIVE ASK", "BROKER-CONFIRMED", "RECORDED SALE (reference only)", "NO ACTUAL PRICE")
RATE_AS_OF_RIGHT, RATE_APPROVED = 120, 125
HARD_LOW, HARD_HIGH = 200, 250
FIELDS = ("town", "printkey", "address", "district", "units", "bsf", "lot_sf", "price_basis", "acq", "acq_basis", "acq_per_bsf",
          "ceiling", "ceiling_rate", "position", "price_kind", "hard_low_psf", "hard_high_psf", "price_reference", "screen", "owner", "class", "status")
FORBIDDEN_FIELD = re.compile(r"rent|tax|noi|debt|loan|dscr|stack|cap_?rate|yield|recycle|tdc", re.I)
FORBIDDEN_TEXT = re.compile(r"\b(rents?|rental income|NOI|net operating income|DSCR|debt|loan|stacked|tax rate|property tax(es)?|cap rate|yield on cost|recycle|TDC)\b", re.I)
PLACEHOLDER = re.compile(r"\bNone\b|\bnan\b|\bNaN\b|(?i:\bTBD\b|\bn/a\b|\bplaceholder\b|\btemplate\b|\btown average\b|\bproxy\b)")

def hard_band(low=HARD_LOW, high=HARD_HIGH):
    for v in (low, high):
        if not isinstance(v, (int, float)) or not (HARD_LOW <= v <= HARD_HIGH):
            raise SchemaError(f"hard cost ${v}/SF is outside Nikko's $200-250/SF band ($200 floor)")
    if low > high: raise SchemaError("hard-cost band reversed")
    return low, high

def ceiling_rate(approved):
    return RATE_APPROVED if approved else RATE_AS_OF_RIGHT

def position(psf, rate):
    return "at the ceiling" if abs(psf - rate) < 0.5 else "under the ceiling" if psf < rate else "over the ceiling"

def price_fields(bsf, price, basis, approved):
    """The only constructor of a brief's price fields."""
    if basis not in PRICE_BASIS: raise SchemaError(f"price basis {basis!r} is not one of {PRICE_BASIS}")
    if not bsf or bsf <= 0: raise SchemaError("no lawful buildable SF: no brief")
    rate = ceiling_rate(approved)
    out = {"price_basis": basis, "ceiling": round(bsf * rate), "rate": rate}
    if basis == "NO ACTUAL PRICE":
        if price is not None: raise SchemaError("a price was supplied with basis NO ACTUAL PRICE")
        out.update({"acq": None, "psf": None, "position": None, "screen": "CEILING-ONLY", "price_kind": "off-market"})
        return out
    if price is None or not isinstance(price, (int, float)) or price <= 0: raise SchemaError(f"basis {basis} needs a real price; got {price!r}")
    psf = price / bsf; pos = position(psf, rate)
    if basis == "RECORDED SALE (reference only)":
        out.update({"acq": price, "psf": psf, "position": pos, "screen": f"CEILING-ONLY (recorded sale {pos}; reference only)", "price_kind": "recorded sale reference"})
    else:
        out.update({"acq": price, "psf": psf, "position": pos, "screen": f"LIVE PRICE {pos}", "price_kind": "live"})
    return out

def check_row(r):
    """Validate one finder row; raises SchemaError naming the brief."""
    pk = r.get("printkey", "?")
    def bad(m): raise SchemaError(f"{r.get('town', '?')} {pk}: {m}")
    if tuple(r.keys()) != FIELDS: bad(f"schema is closed: fields {sorted(set(r) ^ set(FIELDS))} differ from the town-stage schema")
    for k in r:
        if FORBIDDEN_FIELD.search(k) and k not in ("price_reference",): bad(f"forbidden town-stage field {k}")
    if r["price_basis"] not in PRICE_BASIS: bad(f"price basis {r['price_basis']!r} not enumerated")
    try: bsf = float(r["bsf"]); lo = float(r["hard_low_psf"]); hi = float(r["hard_high_psf"])
    except (TypeError, ValueError): bad("bsf or hard-cost field not numeric")
    try: hard_band(lo, hi)
    except SchemaError as e: bad(str(e))
    approved = "approvals in hand:" in str(r["ceiling_rate"])
    rate = ceiling_rate(approved)
    if not str(r["ceiling_rate"]).startswith(f"${rate}/BSF"): bad("ceiling rate text does not match the approvals state")
    if abs(float(r["ceiling"]) - bsf * rate) > 1: bad(f"ceiling {r['ceiling']} is not BSF x ${rate}")
    if r["price_basis"] == "NO ACTUAL PRICE":
        if any(str(r[k]).strip() for k in ("acq", "acq_per_bsf", "position")): bad("NO ACTUAL PRICE row carries a price, $/BSF or position")
        if r["screen"] != "CEILING-ONLY" or r["price_kind"] != "off-market": bad("NO ACTUAL PRICE row must print ceiling math only")
    else:
        try: acq = float(r["acq"]); psf = float(r["acq_per_bsf"])
        except (TypeError, ValueError): bad("priced row without a numeric price and $/BSF")
        if acq <= 0 or abs(acq / bsf - psf) > 0.01: bad("$/BSF does not compute from the real price")
        if r["position"] != position(acq / bsf, rate): bad("position does not match $/BSF against the ceiling")
        if r["price_basis"] == "RECORDED SALE (reference only)":
            if not r["screen"].startswith("CEILING-ONLY") or "reference only" not in r["screen"] or r["price_kind"] != "recorded sale reference": bad("a recorded sale carries a verdict")
        elif r["screen"] != f"LIVE PRICE {r['position']}" or r["price_kind"] != "live": bad("live price screen malformed")
    for k in ("town", "printkey", "district", "units", "bsf", "lot_sf", "ceiling", "ceiling_rate", "screen", "status", "price_basis"):
        v = str(r[k]).strip()
        if not v or PLACEHOLDER.search(v): bad(f"field {k} is blank or a placeholder ({v!r}); a missing input must be a named open item")
    return True

def check_brief(town, pk, text):
    def bad(m): raise SchemaError(f"{town} {pk} brief: {m}")
    body = text[text.find("## 2."):] if "## 2." in text else text   # section 1 carries the owner of record verbatim (an owner name may contain "LOAN"); inputs live in 2 onward
    m = FORBIDDEN_TEXT.search(body)
    if m: bad(f"town-stage brief carries a decision-stage input ({m.group(0)!r})")
    if "\n- Ceiling: " not in text: bad("no ceiling line")
    if "($200 to $250/SF; $200 is a floor)" not in text: bad("no hard-cost band line")
    hc = re.search(r"Hard cost: \$([\d,]+) to \$([\d,]+)", text)
    bsf = re.search(r"; ([\d,]+) SF buildable", text)
    if not hc or not bsf: bad("hard-cost or buildable line unreadable")
    b = float(bsf.group(1).replace(",", ""))
    try: hard_band(round(float(hc.group(1).replace(",", "")) / b), round(float(hc.group(2).replace(",", "")) / b))
    except SchemaError as e: bad(str(e))
    m = re.search(r":[ \t]*\n|: ,|owner of record ,|district ;|\(\)", text) or PLACEHOLDER.search(text)
    if m: bad(f"blank or placeholder value {m.group(0)!r} near {text[max(0, m.start() - 60):m.end() + 20]!r}; a missing input must be a named open item")
    if "UNREAD or MISSING:" not in text: bad("no named open-items line")
    return True
