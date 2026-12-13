"""Shared normalization for the Finder (the page's JS mirrors these rules exactly; ui_test checks a fixed table of cases)."""
import re
ORD = {"FIRST": "1", "SECOND": "2", "THIRD": "3", "FOURTH": "4", "FIFTH": "5", "SIXTH": "6", "SEVENTH": "7", "EIGHTH": "8", "NINTH": "9", "TENTH": "10",
       "ELEVENTH": "11", "TWELFTH": "12", "THIRTEENTH": "13", "FOURTEENTH": "14", "FIFTEENTH": "15", "SIXTEENTH": "16", "SEVENTEENTH": "17", "EIGHTEENTH": "18", "NINETEENTH": "19", "TWENTIETH": "20"}
DIR = {"EAST": "E", "WEST": "W", "NORTH": "N", "SOUTH": "S", "NO": "N", "SO": "S"}
SUF = {"AVENUE": "AVE", "AV": "AVE", "STREET": "ST", "ROAD": "RD", "PLACE": "PL", "BOULEVARD": "BLVD", "PARKWAY": "PKWY", "PKY": "PKWY", "DRIVE": "DR", "TERRACE": "TER",
       "COURT": "CT", "LANE": "LN", "CONCOURSE": "CONC", "EXPRESSWAY": "EXPY", "HIGHWAY": "HWY", "TURNPIKE": "TPKE", "SQUARE": "SQ", "CIRCLE": "CIR", "HEIGHTS": "HTS"}
def norm_addr(s):
    s = str(s or "").upper()
    m = re.match(r"^(.*?)\s*,\s*([NSEW])\s*$", s)          # Mount Vernon roll style: "THIRD ST ,E" -> "E THIRD ST"
    if m: s = m.group(1)
    toks = re.sub(r"[^A-Z0-9]+", " ", s).split()
    out = []
    for i, t in enumerate(toks):
        t = re.sub(r"^(\d+)(ST|ND|RD|TH)$", r"\1", t)
        t = ORD.get(t, t)
        if t in DIR and i < len(toks) - 1: t = DIR[t]       # a direction word before the street name (not a trailing "Street" abbreviation)
        t = SUF.get(t, t)
        out.append(t)
    if m:
        num = out[0] if out and out[0].isdigit() and len(out) > 1 else None
        out = ([num] if num else []) + [m.group(2)] + (out[1:] if num else out)
    return " ".join(out)
def norm_name(s):
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9&]+", " ", str(s or "").upper())).strip()
CASES = [("8 FIRST AV ,S", "8 S 1 AVE"), ("315 THIRD ST ,E", "315 E 3 ST"), ("315 East 3rd Street", "315 E 3 ST"), ("60 SO BROADWAY", "60 S BROADWAY"),
         ("60 South Broadway", "60 S BROADWAY"), ("1720 Boone Avenue", "1720 BOONE AVE"), ("1720 BOONE AV", "1720 BOONE AVE"), ("171 Huguenot St", "171 HUGUENOT ST")]

def addr_match(q, lot):
    """Query and lot are both normalized. The house number must match and every other query token must appear in the lot address, in any position
    (so "8 FIRST AVE" -> "8 1 AVE" finds the roll's "8 S 1 AVE")."""
    qt, lt = q.split(), lot.split()
    return len(qt) > 1 and qt[0].isdigit() and bool(lt) and lt[0] == qt[0] and all(t in lt[1:] for t in qt[1:])
def name_match(q, name):
    """Token-order tolerant: every query word starts some word of the name ("MARSHA JACKSON" matches "JACKSON, MARSHA")."""
    qt, nt = norm_name(q).split(), norm_name(name).split()
    return bool(qt) and len("".join(qt)) >= 3 and all(any(w.startswith(t) for w in nt) for t in qt)
MATCH_CASES = [("8 First Ave", "8 FIRST AV ,S", True), ("8 1st Avenue", "8 FIRST AV ,S", True), ("8 S First Ave", "8 FIRST AV ,S", True), ("9 First Ave", "8 FIRST AV ,S", False),
               ("1720 boone avenue", "1720 BOONE AV", True), ("1720 boone", "1720 BOONE AV", True), ("172 boone", "1720 BOONE AV", False)]
NAME_CASES = [("Marsha Jackson", "JACKSON, MARSHA", True), ("jackson marsha", "JACKSON, MARSHA", True), ("Lumaj", "LUMAJ REALTY LLC", True), ("Marsha Jackson", "JACKSON, MARVIN", False)]
