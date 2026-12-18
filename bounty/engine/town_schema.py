"""Structural rules for town-stage briefs (Nikko, Dec 14, 2026; recorded-sale and active-ask doctrine as restated Dec 14). Fail-closed:
every check raises; nothing is coerced, filled or defaulted.

 1. Price basis is an enumerated field: LIVE ASK / BROKER-CONFIRMED / NO ACTUAL PRICE. No other value is writable.
 2. The offer is the ceiling math alone: lawful BSF x $120, or x $125 only where approvals are in hand (a sourced approvals_in_hand row).
    An active ask (or broker-confirmed figure) prints with its $/BSF against the ceiling as the live number the offer negotiates against;
    it never values the site. An ask that is no longer active comes off. Off-market sites carry no price input of any kind.
    A recorded sale may print as background context only (recorded_sale_context: price and date, display-only): price_fields() takes no
    recorded-sale argument, so no calculation can read it; no $/BSF is derived from it and no comparison against the ceiling is drawn.
 3. Hard cost is a band of $200-250/SF; any value outside 200-250 is rejected, so a brief below the $200 floor cannot be generated.
 4. Town-stage briefs have no rent, tax, NOI or debt fields: the schema below is closed, and the brief text is checked for those inputs.
 5. Missing inputs render only as named open items ("UNREAD or MISSING: ..."); a blank, None, nan or placeholder value is rejected.
"""
import re

class SchemaError(ValueError):
    pass

PRICE_BASIS = ("LIVE ASK", "BROKER-CONFIRMED", "NO ACTUAL PRICE")
RATE_AS_OF_RIGHT, RATE_APPROVED = 120, 125
HARD_LOW, HARD_HIGH = 200, 250
FIELDS = ("town", "printkey", "address", "district", "units", "bsf", "lot_sf", "price_basis", "ask", "ask_basis", "ask_per_bsf", "ask_position",
          "ceiling", "ceiling_rate", "offer", "hard_low_psf", "hard_high_psf", "recorded_sale_context", "screen", "owner", "class", "status")
CONTEXT_FORBIDDEN = re.compile(r"/BSF|ceiling|under|over|PASS|FAIL|verdict|screen|per buildable", re.I)
FORBIDDEN_FIELD = re.compile(r"rent|tax|noi|debt|loan|dscr|stack|cap_?rate|yield|recycle|tdc", re.I)
FORBIDDEN_TEXT = re.compile(r"\b(rents?|rental income|NOI|net operating income|DSCR|debt|loan|stacked|tax rate|property tax(es)?|cap rate|yield on cost|recycle|TDC)\b", re.I)
PLACEHOLDER = re.compile(r"\bNone\b|\bnan\b|\bNaN\b|(?i:\bTBD\b|\bn/a\b|\bplaceholder\b|\btemplate (rent|price|value)s?\b|\btown average\b|\bproxy (price|value|rent|figure|acquisition)s?\b)")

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

def price_fields(bsf, ask, basis, approved):
    """The only constructor of a brief's price fields. There is no recorded-sale parameter: a recorded sale cannot enter any calculation."""
    if basis not in PRICE_BASIS: raise SchemaError(f"price basis {basis!r} is not one of {PRICE_BASIS}")
    if not bsf or bsf <= 0: raise SchemaError("no lawful buildable SF: no brief")
    rate = ceiling_rate(approved)
    ceil = round(bsf * rate)
    out = {"price_basis": basis, "ceiling": ceil, "offer": ceil, "rate": rate}
    if basis == "NO ACTUAL PRICE":
        if ask is not None: raise SchemaError("a price was supplied with basis NO ACTUAL PRICE (off-market sites carry no price input)")
        out.update({"ask": None, "psf": None, "position": None, "screen": "CEILING-ONLY"})
        return out
    if ask is None or not isinstance(ask, (int, float)) or ask <= 0: raise SchemaError(f"basis {basis} needs an active ask or broker figure; got {ask!r}")
    psf = ask / bsf; pos = position(psf, rate)
    out.update({"ask": ask, "psf": psf, "position": pos, "screen": f"{basis} {pos}; offer at the ceiling"})
    return out

def recorded_context(price, date, source):
    """Display-only background line for a recorded sale: price and date, nothing derived."""
    if not (isinstance(price, (int, float)) and price > 0 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(date))): raise SchemaError("recorded sale context needs a price and an ISO date")
    s = f"Recorded sale {date}: ${price:,.0f} ({source}); background context only"
    if CONTEXT_FORBIDDEN.search(source): raise SchemaError("recorded-sale source text carries a comparison or verdict word")
    return s

LAWFUL_MARK = "; LAWFUL COUNT: "
DENSITY_MARK = "; DENSITY ALLOWS: "
DESIGN_LABEL = "design scenario @795 SF avg gross (not an as-of-right count)"
COUNT_OPEN_DEFAULT = "the district text read states no per-acre, lot-area-per-unit or floor-area-per-unit standard, so no lawful unit count is set by the code read; named open item"
def units_line(units, bsf, basis, count_open=None):
    """Outside NYC the town's own density rule sets the count. A count no town rule sets prints only as a labeled design scenario, with the lawful count named open (Muse, Dec 18, 2026)."""
    if LAWFUL_MARK in basis:
        rule = basis.split(LAWFUL_MARK, 1)[1]
        return f"- {units} units, the lawful count under the town rule: {rule}; {int(bsf):,} SF buildable ({basis.split(LAWFUL_MARK, 1)[0]})"
    if DENSITY_MARK in basis:   # the code's density allows more units than the massing fits: the code sets a ceiling, not this count
        b0, dens = basis.split(DENSITY_MARK, 1)
        return f"- {units} units: {DESIGN_LABEL}; lawful count OPEN: the town's density rule allows up to {dens}, and the floor area at 795 SF avg gross fits {units}; the lawful count turns on unit sizes; {int(bsf):,} SF buildable ({b0})"
    return f"- {units} units: {DESIGN_LABEL}; lawful count OPEN: {count_open or COUNT_OPEN_DEFAULT}; {int(bsf):,} SF buildable ({basis})"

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
    if str(r["offer"]) != str(r["ceiling"]): bad("the offer is not the ceiling math")
    ctx = str(r["recorded_sale_context"] or "")
    if ctx and (CONTEXT_FORBIDDEN.search(ctx.split("(")[0] + ctx.split(")")[-1]) or not re.fullmatch(r"Recorded sale \d{4}-\d{2}-\d{2}: \$[\d,]+ \(.+\); background context only", ctx)):
        bad("recorded-sale context is not display-only (it carries a derived figure, comparison or verdict)")
    if r["price_basis"] == "NO ACTUAL PRICE":
        if any(str(r[k]).strip() for k in ("ask", "ask_basis", "ask_per_bsf", "ask_position")): bad("NO ACTUAL PRICE row carries an ask, $/BSF or position")
        if r["screen"] != "CEILING-ONLY": bad("NO ACTUAL PRICE row must print ceiling math only")
    else:
        try: ask = float(r["ask"]); psf = float(r["ask_per_bsf"])
        except (TypeError, ValueError): bad("live row without a numeric ask and $/BSF")
        if ask <= 0 or abs(ask / bsf - psf) > 0.01: bad("$/BSF does not compute from the active ask")
        if r["ask_position"] != position(ask / bsf, rate): bad("position does not match $/BSF against the ceiling")
        if r["screen"] != f"{r['price_basis']} {r['ask_position']}; offer at the ceiling": bad("live screen malformed")
        if not re.match(r"(active ask|broker-confirmed) \d{4}-\d{2}-\d{2}", str(r["ask_basis"])): bad("ask basis must name an active listing or broker figure with its date")
    for k in ("town", "printkey", "district", "units", "bsf", "lot_sf", "ceiling", "ceiling_rate", "offer", "screen", "status", "price_basis"):
        v = str(r[k]).strip()
        if not v or PLACEHOLDER.search(v): bad(f"field {k} is blank or a placeholder ({v!r}); a missing input must be a named open item")
    return True

def check_brief(town, pk, text):
    def bad(m): raise SchemaError(f"{town} {pk} brief: {m}")
    body = text[text.find("## 2."):] if "## 2." in text else text   # section 1 carries the owner of record verbatim (an owner name may contain "LOAN"); inputs live in 2 onward
    m = FORBIDDEN_TEXT.search(body)
    if m: bad(f"town-stage brief carries a decision-stage input ({m.group(0)!r})")
    if "\n- Ceiling: " not in text or "\n- Offer: " not in text: bad("no ceiling or offer line")
    for l in text.splitlines():
        if re.match(r"- Recorded sale \d", l) and (not l.rstrip().endswith("background context only") or CONTEXT_FORBIDDEN.search(re.sub(r"\(.*\)", "", l))): bad(f"recorded-sale line is not display-only: {l!r}")
        if re.search(r"screen: (PASS|FAIL)|^- All-in|^- TDC", l): bad(f"retired verdict or cost line: {l!r}")
    if "($200 to $250/SF; $200 is a floor)" not in text: bad("no hard-cost band line")
    ul = [l for l in text.splitlines() if re.match(r"- \d+ units", l)]
    if len(ul) != 1 or not (re.match(r"- \d+ units, the lawful count under the town rule: ", ul[0]) or re.match(r"- \d+ units: " + re.escape(DESIGN_LABEL) + r"; lawful count OPEN: \S", ul[0])):
        bad(f"units line neither cites the town's lawful count rule nor carries the design-scenario label with the lawful count named open: {ul[:1]!r}")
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
