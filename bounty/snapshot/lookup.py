"""Bronx address -> BBL resolution on the snapshot (no network).

Order: exact MapPLUTO address; DOF house-number ranges (housenum_lo..housenum_hi on the same street);
fuzzy (same street, nearest house number of the same parity within 12). Every answer says how it matched
and which address it matched, so a fuzzy hit is shown for confirmation, never taken silently.
"""
import csv, gzip, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
BX = os.path.join(HERE, "bx")
ABBR = {"AVENUE": "AVE", "AV": "AVE", "STREET": "ST", "BOULEVARD": "BLVD", "BLV": "BLVD", "PLACE": "PL", "ROAD": "RD", "PARKWAY": "PKWY", "PY": "PKWY", "PKY": "PKWY",
        "TERRACE": "TER", "COURT": "CT", "DRIVE": "DR", "LANE": "LN", "EXPRESSWAY": "EXPY", "SQUARE": "SQ", "EAST": "E", "WEST": "W",
        "NORTH": "N", "SOUTH": "S", "SAINT": "ST", "CONCOURSE": "CONC", "CONCOURS": "CONC", "HIGHWAY": "HWY"}

def norm_street(s):
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", r"\1", s)
    return " ".join(ABBR.get(t, t) for t in s.split())

def split_address(a):
    """'1347-1351 Intervale Ave (3-lot package)' -> ([1347, 1351], 'INTERVALE AVE')"""
    a = re.sub(r"\(.*?\)", " ", str(a or "")).upper()
    m = re.match(r"^\s*((?:\d+[A-Z]?\s*(?:-|–|&|,|AND)\s*)*\d+)[A-Z]?\s+([^,]*)", a)
    if not m: return [], norm_street(a.split(",")[0])
    nums = [int(x) for x in re.findall(r"\d+", m.group(1))]
    street = norm_street(re.sub(r"\b(BRONX|NY|NEW YORK)\b.*$", "", m.group(2)).strip())
    street = re.sub(r"\b([A-Z]{3,})S\b(?= (AVE|ST|PL|RD)$)", r"\1", street)      # "ST RAYMONDS AVE" -> "ST RAYMOND AVE"
    return nums, street

def _csv(name):
    with gzip.open(os.path.join(BX, name), "rt", newline="") as f: return list(csv.DictReader(f))

class Resolver:
    def __init__(self):
        self.pluto = {r["BBL"]: r for r in _csv("pluto.csv.gz")}
        self.exact, self.by_street = {}, {}
        for b, r in self.pluto.items():
            nums, st = split_address(r.get("Address"))
            if nums and st:
                self.exact.setdefault((nums[0], st), b)
                self.by_street.setdefault(st, []).append((nums[0], b))
        self.ranges = {}
        try:
            for r in _csv("dof_valuation.csv.gz"):
                st = norm_street(r.get("street_name"))
                lo, hi = (re.sub(r"\D", "", r.get("housenum_lo") or "") or None), (re.sub(r"\D", "", r.get("housenum_hi") or "") or None)
                if st and lo and r.get("bbl"):
                    self.ranges.setdefault(st, []).append((int(lo), int(hi or lo), r["bbl"]))
        except FileNotFoundError:
            pass

    def resolve(self, address):
        nums, st = split_address(address)
        if not nums or not st: return None
        for n in nums:
            b = self.exact.get((n, st))
            if b: return {"bbl": b, "method": "exact", "matched": self.pluto[b]["Address"]}
        for n in nums:
            for lo, hi, b in self.ranges.get(st, []):
                if lo <= n <= hi and b in self.pluto:
                    return {"bbl": b, "method": "dof-range", "matched": f"{self.pluto[b]['Address']} (DOF range {lo}-{hi})"}
        cands = [(abs(h - nums[0]), h, b) for h, b in self.by_street.get(st, []) if h % 2 == nums[0] % 2 and abs(h - nums[0]) <= 12]
        if cands:
            d, h, b = min(cands)
            return {"bbl": b, "method": "fuzzy", "matched": self.pluto[b]["Address"], "confirm": True}
        return None
