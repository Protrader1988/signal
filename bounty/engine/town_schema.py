"""Structural rules for town-stage briefs (Nikko, Dec 14, 2026; recorded-sale and active-ask doctrine as restated Dec 14). Fail-closed:
every check raises; nothing is coerced, filled or defaulted.

 1. Price basis is an enumerated field: LIVE ASK / BROKER-CONFIRMED / NO ACTUAL PRICE. No other value is writable.
 2. Two lines (Nikko, Dec 18, 2026, as clarified the same day): screen / track at $150 per lawful BSF; $120 / $125 are CEILINGS, the most
    payable, never offers: every brief prints the ceiling (max) at $125/BSF with the standard ceiling at $120/BSF alongside, and the opening
    offer band at $80-$100/BSF, from which offers negotiate up toward the ceiling. An active ask (or broker-confirmed figure) prints with its $/BSF at ask and
    its band: OFFERABLE (at or under $125), IN-SCREEN ($125 to $150), OVER-SCREEN (above $150); it never values the site. An ask that is no
    longer active comes off. Off-market sites carry no price input of any kind.
    A recorded sale may print as background context only (recorded_sale_context: price and date, display-only): price_fields() takes no
    recorded-sale argument, so no calculation can read it; no $/BSF is derived from it and no band is drawn from it.
 3. Hard cost is a band of $200-250/SF; any value outside 200-250 is rejected, so a brief below the $200 floor cannot be generated.
 4. Town-stage briefs have no rent, tax, NOI or debt fields: the schema below is closed, and the brief text is checked for those inputs.
 5. Missing inputs render only as named open items ("UNREAD or MISSING: ..."); a blank, None, nan or placeholder value is rejected.
"""
import re

class SchemaError(ValueError):
    pass

PRICE_BASIS = ("LIVE ASK", "BROKER-CONFIRMED", "NO ACTUAL PRICE")
CEILING_STANDARD, CEILING_MAX, SCREEN_LINE = 120, 125, 150
MIXED_USE_RULE = 'Ruling 1 (Nikko, Dec 21, 2026; one rule, platform-wide): the ceiling prices on the most floor area the code lawfully allows for residential use. Where a district caps the residential component separately from total floor area, the residential cap governs the priced BSF. Where the code requires a non-residential ground floor (residential above the ground floor only, or residential-only buildings not permitted as of right), the residential floors are the most floor area lawfully allowed for residential use and govern; the total lawful envelope prints alongside, not priced.'   # forms with "nonres" price residential floors only (expansion_town.envelope)   # two lines (Dec 18): ceilings (most payable) $120 standard, never above $125; screen / track at $150
RUNG_HIGH, RUNG_LOW = 100, 80                                  # the ladder's improvement rungs below the ceiling (Nikko, Dec 22): the ends of the opening band
RUNGS = (110, 100, 90, 80)                                      # the ladder in $10 steps below the $120 standard ceiling (Nikko, Dec 22, 2026): $110, $100, $90, $80
OPEN_LOW, OPEN_HIGH = 80, 100                                  # opening offers start at $80-$100/BSF and negotiate up toward the ceiling (Nikko, Dec 18)
PRICE_LINES = "ceiling (max) $125/BSF with the standard ceiling $120/BSF alongside, the most payable, not offers; opening offer $80-$100/BSF; screen / track at $150/BSF"
BANDS = ("OFFERABLE", "IN-SCREEN", "OVER-SCREEN")
RETIRED = re.compile(r"approvals (not )?in hand|\$125 only|CEILING-ONLY|(at|under|over) the ceiling"                       # the $125-approvals tier and the old position words
                     r"|offers? (at |of )?\$12[05]|\$12[05](/BSF)? (standard )?offer|standard offer|offer maximum|(?<!opening-)offer math only|- Offer: \$", re.I)   # $120 / $125 presented as an offer (Dec 18 clarification)
HARD_LOW, HARD_HIGH = 200, 250
FIELDS = ("town", "printkey", "address", "district", "units", "bsf", "lot_sf", "price_basis", "market", "ask", "ask_basis", "ask_per_bsf", "ask_band",
          "ceiling_125", "ceiling_120", "rung_110", "rung_100", "rung_90", "rung_80", "opening_low", "opening_high", "price_lines", "hard_low_psf", "hard_high_psf", "recorded_sale_context", "screen", "owner", "class", "status")
CONTEXT_FORBIDDEN = re.compile(r"/BSF|ceiling|offer|opening|under|over|PASS|FAIL|verdict|screen|band|per buildable", re.I)
FORBIDDEN_FIELD = re.compile(r"rent|tax|noi|debt|loan|dscr|stack|cap_?rate|yield|recycle|tdc", re.I)
FORBIDDEN_TEXT = re.compile(r"\b(rents?|rental income|NOI|net operating income|DSCR|debt|loan|stacked|tax rate|property tax(es)?|cap rate|yield on cost|recycle|TDC)\b", re.I)
PLACEHOLDER = re.compile(r"\bNone\b|\bnan\b|\bNaN\b|(?i:\bTBD\b|\bn/a\b|\bplaceholder\b|\btemplate (rent|price|value)s?\b|\btown average\b|\bproxy (price|value|rent|figure|acquisition)s?\b)")

def hard_band(low=HARD_LOW, high=HARD_HIGH):
    for v in (low, high):
        if not isinstance(v, (int, float)) or not (HARD_LOW <= v <= HARD_HIGH):
            raise SchemaError(f"hard cost ${v}/SF is outside Nikko's $200-250/SF band ($200 floor)")
    if low > high: raise SchemaError("hard-cost band reversed")
    return low, high

def band(psf):
    """$/BSF at ask against the two lines."""
    return "OFFERABLE" if psf <= CEILING_MAX + 1e-9 else "IN-SCREEN" if psf <= SCREEN_LINE + 1e-9 else "OVER-SCREEN"

def price_fields(bsf, ask, basis):
    """The only constructor of a brief's price fields. There is no recorded-sale parameter: a recorded sale cannot enter any calculation."""
    if basis not in PRICE_BASIS: raise SchemaError(f"price basis {basis!r} is not one of {PRICE_BASIS}")
    if not bsf or bsf <= 0: raise SchemaError("no lawful buildable SF: no brief")
    out = {"price_basis": basis, "ceiling_125": round(bsf * CEILING_MAX), "ceiling_120": round(bsf * CEILING_STANDARD), **{f"rung_{k}": round(bsf * k) for k in RUNGS},
           "opening_low": round(bsf * OPEN_LOW), "opening_high": round(bsf * OPEN_HIGH),
           "market": "OFF-MARKET" if basis == "NO ACTUAL PRICE" else "ACTIVE"}
    if basis == "NO ACTUAL PRICE":
        if ask is not None: raise SchemaError("a price was supplied with basis NO ACTUAL PRICE (off-market sites carry no price input)")
        out.update({"ask": None, "psf": None, "band": None, "screen": "OFF-MARKET: no ask; ceiling and opening-offer math only"})
        return out
    if ask is None or not isinstance(ask, (int, float)) or ask <= 0: raise SchemaError(f"basis {basis} needs an active ask or broker figure; got {ask!r}")
    psf = ask / bsf; b = band(psf)
    out.update({"ask": ask, "psf": psf, "band": b, "screen": f"{basis} {b}; opening offer $80-$100/BSF, ceiling $125 max"})
    return out

def pct_vs_ask(ask, v):
    """The ladder's figure against the ask: a rung under the ask is a discount (% below ask); a rung at or above the ask is headroom, never a discount."""
    if not ask: return "no ask, no discount figure (off-market)"
    if v < ask: return f"{(ask - v) / ask * 100:.1f}% below ask"
    return f"${v - ask:,.0f} headroom above ask (the ask is already at or under this rung)"

RUNG_NOTE = {110: "", 100: f" (top of the ${OPEN_LOW}\u2013${OPEN_HIGH} opening band)", 90: f" (within the ${OPEN_LOW}\u2013${OPEN_HIGH} opening band)", 80: f" (bottom of the ${OPEN_LOW}\u2013${OPEN_HIGH} opening band)"}

def ladder(bsf, ask, units, unit_basis, lab="lawful BSF"):
    """THE LADDER (Nikko, Dec 22, 2026; $10 steps added the same day): every site prints, together: the ask and its $/BSF on the lawful BSF; the ceiling
    at $125/BSF absolute and $120/BSF standard (the most payable, not opening offers); the rungs at $110, $100, $90 and $80/BSF; each in dollars with the
    % below the ask (headroom where the ask is already under the rung; no discount figure off-market); and the units with their basis in words.
    Computed on the same BSF the ceiling uses; it changes no figure."""
    if not bsf or bsf <= 0 or units in (None, ""): raise SchemaError("ladder needs the lawful BSF and a unit count")
    c125, c120 = round(bsf * CEILING_MAX), round(bsf * CEILING_STANDARD)
    return ([(f"- Ladder · ask: ${ask:,.0f} = ${ask / bsf:,.2f}/BSF on {int(bsf):,} {lab}" if ask else "- Ladder · ask: none (off-market, no price input); every rung prints in dollars, no discount figure"),
             f"- Ladder · ceiling, our maximum (not an opening offer): ${c125:,} at ${CEILING_MAX}/BSF absolute, {pct_vs_ask(ask, c125)}; ${c120:,} at ${CEILING_STANDARD}/BSF standard, {pct_vs_ask(ask, c120)}"]
            + [f"- Ladder · rung ${k}/BSF{RUNG_NOTE[k]}: ${round(bsf * k):,}, {pct_vs_ask(ask, round(bsf * k))}" for k in RUNGS]
            + [f"- Ladder · units: {units} {unit_basis}"])

def town_unit_basis(town, units_basis_text, bsf):
    """Units in words on a town brief, the way NYC briefs name the ZR 23-52 basis."""
    if LAWFUL_MARK in units_basis_text: return f"per {town} density/massing rules (the lawful count under the town rule)"
    if DENSITY_MARK in units_basis_text: return f"per {town} density/massing rules ({int(bsf):,} SF lawful envelope at 795 SF avg gross; the town density rule allows more and limits units only)"
    return f"per {town} density/massing rules (design scenario @795 SF avg gross; the code read sets no density count, named open item)"

def price_section(bsf, PF, ask_desc=None, design_note=None, units=None, unit_basis=None, bsf_label=None):
    """Section 3 head lines, the same in every town brief: the two lines, the ceiling (max) at $125 with the standard ceiling at $120 alongside
    (the most payable, not offers), the opening offer band at $80-$100, and the ask (active, with $/BSF at ask and its band) or the off-market statement."""
    # Dec 21 (ruling (a)): where the governing text sets no floor-area envelope at all, the BSF is a design figure and is printed as one, never as lawful BSF
    lab = "design BSF" if design_note else (bsf_label or "lawful BSF")   # Dec 24: a convention or flagged-reading envelope names itself, never "lawful"
    L = [f"- Two lines: screen / track at ${SCREEN_LINE}/BSF; ceilings at ${CEILING_STANDARD}/BSF standard, never above ${CEILING_MAX}/BSF: the most payable, not offers",
         f"- Ceiling (max): ${PF['ceiling_125']:,.0f} ({int(bsf):,} {lab} x ${CEILING_MAX}), with the standard ceiling ${PF['ceiling_120']:,.0f} ({int(bsf):,} {lab} x ${CEILING_STANDARD}) alongside; the most payable, not an offer; no price input values the site",
         f"- Opening offer: ${PF['opening_low']:,.0f}\u2013${PF['opening_high']:,.0f} ({lab} \u00d7 ${OPEN_LOW}\u2013${OPEN_HIGH}); offers start here and negotiate up toward the ceiling"]
    if design_note: L.insert(2, f"- Ceiling basis: DESIGN FIGURE, not lawful BSF: {design_note}; named open item")
    if PF["ask"] is not None:
        L.append(f"- Active ask: ${PF['ask']:,.0f} ({ask_desc}); ${PF['psf']:,.2f}/BSF at ask: {PF['band']} (OFFERABLE at or under ${CEILING_MAX}, IN-SCREEN ${CEILING_MAX} to ${SCREEN_LINE}, OVER-SCREEN above ${SCREEN_LINE}); the live number the opening offer negotiates against")
    else:
        L.append("- No active ask: off-market, no price input")
    if units is not None: L += ladder(bsf, PF["ask"], units, unit_basis, lab)
    return L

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
    for k, v in r.items():
        if RETIRED.search(str(v)): bad(f"field {k} states retired wording ($125-approvals tier, or $120 / $125 as an offer): {RETIRED.search(str(v)).group(0)!r}")
    for k in r:
        if FORBIDDEN_FIELD.search(k) and k not in ("price_reference",): bad(f"forbidden town-stage field {k}")
    if r["price_basis"] not in PRICE_BASIS: bad(f"price basis {r['price_basis']!r} not enumerated")
    try: bsf = float(r["bsf"]); lo = float(r["hard_low_psf"]); hi = float(r["hard_high_psf"])
    except (TypeError, ValueError): bad("bsf or hard-cost field not numeric")
    try: hard_band(lo, hi)
    except SchemaError as e: bad(str(e))
    if str(r["price_lines"]) != PRICE_LINES: bad("price lines text is not the two-lines doctrine")
    for f_, rate in (("ceiling_125", CEILING_MAX), ("ceiling_120", CEILING_STANDARD), *((f"rung_{k}", k) for k in RUNGS), ("opening_low", OPEN_LOW), ("opening_high", OPEN_HIGH)):
        if abs(float(r[f_]) - bsf * rate) > 1: bad(f"{f_} {r[f_]} is not BSF x ${rate}")
    if r["market"] != ("OFF-MARKET" if r["price_basis"] == "NO ACTUAL PRICE" else "ACTIVE"): bad("market field does not match the price basis")
    ctx = str(r["recorded_sale_context"] or "")
    if ctx and (CONTEXT_FORBIDDEN.search(ctx.split("(")[0] + ctx.split(")")[-1]) or not re.fullmatch(r"Recorded sale \d{4}-\d{2}-\d{2}: \$[\d,]+ \(.+\); background context only", ctx)):
        bad("recorded-sale context is not display-only (it carries a derived figure, comparison or verdict)")
    if r["price_basis"] == "NO ACTUAL PRICE":
        if any(str(r[k]).strip() for k in ("ask", "ask_basis", "ask_per_bsf", "ask_band")): bad("NO ACTUAL PRICE row carries an ask, $/BSF or band")
        if r["screen"] != "OFF-MARKET: no ask; ceiling and opening-offer math only": bad("NO ACTUAL PRICE row must print ceiling and opening-offer math only")
    else:
        try: ask = float(r["ask"]); psf = float(r["ask_per_bsf"])
        except (TypeError, ValueError): bad("live row without a numeric ask and $/BSF")
        if ask <= 0 or abs(ask / bsf - psf) > 0.01: bad("$/BSF does not compute from the active ask")
        if r["ask_band"] != band(ask / bsf): bad("band does not match $/BSF at ask against the two lines")
        if r["screen"] != f"{r['price_basis']} {r['ask_band']}; opening offer $80-$100/BSF, ceiling $125 max": bad("live screen malformed")
        if not re.match(r"(active ask|broker-confirmed) \d{4}-\d{2}-\d{2}", str(r["ask_basis"])): bad("ask basis must name an active listing or broker figure with its date")
    for k in ("town", "printkey", "district", "units", "bsf", "lot_sf", "ceiling_125", "ceiling_120", "rung_110", "rung_100", "rung_90", "rung_80", "opening_low", "opening_high", "price_lines", "market", "screen", "status", "price_basis"):
        v = str(r[k]).strip()
        if not v or PLACEHOLDER.search(v): bad(f"field {k} is blank or a placeholder ({v!r}); a missing input must be a named open item")
    return True

def check_brief(town, pk, text):
    def bad(m): raise SchemaError(f"{town} {pk} brief: {m}")
    body = text[text.find("## 2."):] if "## 2." in text else text   # section 1 carries the owner of record verbatim (an owner name may contain "LOAN"); inputs live in 2 onward
    m = FORBIDDEN_TEXT.search(body)
    if m: bad(f"town-stage brief carries a decision-stage input ({m.group(0)!r})")
    if "\n- Ceiling (max): " not in text or "\n- Opening offer: " not in text or "\n- Two lines: " not in text: bad("no ceiling, opening-offer or two-lines line")
    for k in ("\n- Ladder · ask: ", "\n- Ladder · ceiling, our maximum (not an opening offer): $", *(f"\n- Ladder · rung ${r}/BSF" for r in RUNGS), "\n- Ladder · units: "):
        if k not in text: bad(f"ladder line missing ({k.strip()!r}): a blank rung is a defect (Nikko, Dec 22)")
    m = RETIRED.search(text)
    if m: bad(f"brief states the retired $120-ceiling / $125-approvals wording: {m.group(0)!r}")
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


def yard_envelope(lot, PE):
    """Dec 24 (Scarsdale Business A): yard-bounded envelope on the lot's bounding rectangle W x D (frontage W), plates scaled by lot / (W x D).
    Returns (total, ground plate, residential plates combined), each rounded to whole SF."""
    W, D = PE["rect"]; k = lot / (W * D)
    def plate(s): return max(0.0, W - 2 * s["side"]) * max(0.0, D - s["front"] - s["rear"]) * k
    g, r = plate(PE["ground"]), PE["res_plates"] * plate(PE["res"])
    return round(g + r), round(g), round(r)


# ---------- YIELD-ONLY form (named exception to "no lawful buildable SF: no brief"; Muse's ruling D-21, answered Dec 27, 2026)
# A district that states a unit count but no floor-area envelope (Mahopac and Broadbridge precedent; Elmsford NB) prints the lawful
# unit count, the design floor area in section 2 only, labeled (design figure), and a price block that computes nothing. These rows
# never enter town_finder_<town>.csv: they carry no ceiling, ladder, opening band or hard-cost figure, so the priced checks stay strict.
YIELD_FORM = "YIELD-ONLY (no lawful BSF; Muse's ruling D-21, Dec 27, 2026)"
YIELD_FIELDS = ("town", "printkey", "address", "district", "lawful_units", "unit_rule", "lot_sf", "design_floor_area", "price_form", "price_basis", "ask", "ask_basis", "route", "owner", "class", "status")
YIELD_FORBIDDEN = re.compile(r"Ceiling \(max\):|Opening offer:|Ladder \u00b7|Hard cost:|Two lines:|\$[\d,]+(\.\d+)?/BSF|SF buildable|lawful BSF x|rung \$", re.I)

def check_yield_row(r):
    pk = r.get("printkey", "?")
    def bad(m): raise SchemaError(f"{r.get('town', '?')} {pk} (yield-only): {m}")
    if tuple(r.keys()) != YIELD_FIELDS: bad("schema is closed: yield-only fields differ")
    if r["price_form"] != YIELD_FORM: bad("price form is not the named yield-only form")
    if r["price_basis"] != "LAWFUL UNIT COUNT": bad("price basis must be the lawful unit count")
    if int(r["lawful_units"]) < 6: bad("under 6 lawful units")
    if int(r["design_floor_area"]) != int(r["lawful_units"]) * 795: bad("design floor area is not lawful units x 795")
    if not str(r["unit_rule"]).strip() or not str(r["route"]).strip(): bad("unit rule or route blank")

def check_yield_brief(town, pk, text):
    def bad(m): raise SchemaError(f"{town} {pk} (yield-only brief): {m}")
    m = YIELD_FORBIDDEN.search(text)
    if m: bad(f"price math on a yield-only brief: {m.group(0)!r}")
    s2, s3 = text.split("## 2. ", 1)[-1].split("## 3. Price", 1) if "## 3. Price" in text else ("", "")
    if not s3: bad("no price section")
    if "(design figure)" not in s2 or "(design figure)" in s3 or "design floor area" in s3.lower(): bad("design floor area must print in section 2 only, labeled (design figure)")
    if f"- Price form: {YIELD_FORM}" not in s3 or "no lawful BSF exists" not in s3 or "price basis is the lawful unit count" not in s3: bad("price block lacks the yield-only statement")
    if not re.search(r"^- \d+ units, the lawful count under the town rule: \S", text, re.M): bad("no lawful unit count line")
    if FORBIDDEN_TEXT.search(text): bad(f"forbidden decision-stage text: {FORBIDDEN_TEXT.search(text).group(0)!r}")
