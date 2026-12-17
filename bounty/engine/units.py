"""Python twin of site/envelope/units.js (Nikko's Dec 17 unit rule, ZR §23-52): lawful max = BSF / 680, a fraction of 0.75 or
more rounding up; design counts use the same rounding and are never the as-of-right count."""
import math
DUF, DESIGN_SF_PER_UNIT = 680, 795
CITE = "ZR §23-52 (BSF / 680, a fraction of 0.75 or more rounds up)"
def round_units(x):
    if not x or x <= 0: return 0
    f = math.floor(x)
    return f + 1 if x - f >= 0.75 - 1e-9 else f
def lawful_units(bsf): return round_units(float(bsf) / DUF)
def design_units(bsf, sf=DESIGN_SF_PER_UNIT): return round_units(float(bsf) / sf)
def special_density(bbl="", cd=0, spdist=""):
    b, c, s = str(bbl or ""), int(float(cd or 0)), str(spdist or "").upper()
    if b[:1] == "1" and 101 <= c <= 108: return f"§12-10 special density area (Manhattan Community District {c - 100}): no §23-52 cap"
    if s.startswith("DB") or "DOWNTOWN BROOKLYN" in s: return "§12-10 special density area (Special Downtown Brooklyn District): no §23-52 cap"
    return None
