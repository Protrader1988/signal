"""BOUNTY offer stage for the expansion towns (Nikko's pricing doctrine, Dec 14, 2026).

Doctrine, exactly as relayed:
 1. Live on-market only: a verdict rests on a real market price (the live ask while the listing is live, or a broker-confirmed figure).
    A recorded sale is evidence of what the parcel traded for; it screens against the ceiling, never sets the offer, never prices an off-market parcel.
 2. Off-market: no price is assumed. Every brief prints two numbers from the pencil:
    CEILING price: highest land price at which the deal still pencils: recycle break-even >= $200/SF (WORKING) and yield on cost >= 6.5%; capped by the $125/buildable-SF acquisition ceiling (the binding cap is printed).
    GREAT-DEAL price: highest land price at which the recycle break-even is >= $225/SF (STRONG), in $, $/BSF and $/unit.
 3. A recorded sale prints beside the two numbers as a dated reference line; the verdict language follows its position
    (under great-deal / between great-deal and ceiling / over ceiling). It is never the verdict basis off-market.
 4. Any input not covered by a source or Nikko's conventions stops that brief's offer stage as a named open item.

Nikko's conventions used (brief_config.json unless stated): hard $200-250/SF, $200 floor, planning band $200-225; soft 20% + contingency 5% of hard
(this doctrine); 5% vacancy; opex $6,500/unit; closing 3% of price; carry 0.5% of hard; construction loan (85% LTC / 70% of base value, 8.75%,
1.25% origination, 14 months, 55% average draw); exit cap 6.25%; perm = lesser of 70% of value and 1.20x DSCR at 6.75% / 30 yr;
Outside NYC there is no stacked case (Nikko's ruling, Dec 14): rents are sourced market rents, taxes are full, and the perm loan sizes on the
base case alone (lesser of 70% of base value and 1.20x DSCR on base NOI, both legs printed). Units that a town's verified code mandates as
affordable price at that mandate's own verified terms (aff=..., share=...), never as a subsidy stack. Default mix 20% studio / 50% 1BR / 30% 2BR on the legal-max unit count (largest-remainder rounding).
Property tax: the official municipal full-value (equalized / effective) rate on the stabilized value: NOI = (EGI - opex) / (1 + rate / cap).
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "brief_config.json")))
DOC = {"soft_pct": 0.20, "contingency_pct": 0.05, "yoc_hurdle": 0.065, "working_psf": 200.0, "strong_psf": 225.0, "acq_cap_psf": 125.0,
       "planning_band": (200, 225), "hard_floor": 200}
C, F = CFG["construction_loan"], CFG["refi"]
FIN = C["origination"] + C["rate"] * (C["build_months"] / 12) * C["avg_drawn"]

def k_of(rate, years):
    r = rate / 12; n = years * 12
    return 12 * r / (1 - (1 + r) ** -n)
K = k_of(F["perm_rate"], F["amort_years"])

def mix(units, M=None):
    """Largest-remainder rounding of the default mix on the legal-max unit count."""
    M = M or CFG["brief_rent_case"]["default_mix"]
    raw = [(b, units * s) for b, s in M]
    got = {b: math.floor(x) for b, x in raw}
    for b, x in sorted(raw, key=lambda z: -(z[1] - math.floor(z[1])))[: units - sum(got.values())]: got[b] += 1
    return got

def noi(units, rents, tax_rate, aff=None, aff_share=0.0):
    """rents: {bedroom: monthly market rent}; aff: {bedroom: monthly mandated-unit rent} for the share a town's code mandates (else none);
    tax_rate: full-value rate as a fraction of value per year. One case only: base (market rents + mandated units, full taxes)."""
    m = mix(units)
    rent = sum(n * ((1 - aff_share) * rents[b] + (aff_share * aff[b] if aff_share else 0)) for b, n in m.items()) * 12
    v = 1 - CFG["vacancy"]; cap = CFG["exit_cap"]; opex = units * CFG["opex_per_unit"]
    egi = rent * v
    base = (egi - opex) / (1 + tax_rate / cap)
    return {"mix": m, "egi_base": egi, "noi_base": base, "tax_base": base * tax_rate / cap, "value_base": base / cap,
            }

def proforma(bsf, N, price, hard):
    hc = hard * bsf; soft = DOC["soft_pct"] * hc; cont = DOC["contingency_pct"] * hc; carry = CFG["carry_pct_of_hard"] * hc; closing = CFG["closing_pct_of_price"] * price
    S = price + closing + hc + soft + cont + carry
    ltv_cap = C["max_ltv_of_base_value"] * N["value_base"]
    uses = S / (1 - C["max_ltc_of_total_uses"] * FIN); loan = C["max_ltc_of_total_uses"] * uses; binding = "85% of total uses"
    if loan > ltv_cap: loan = ltv_cap; uses = S + FIN * loan; binding = "70% of base value"
    ltv_refi = F["ltv_of_stacked_value"] * N["value_base"]; dscr_loan = N["noi_base"] / F["dscr"] / K
    refi = min(ltv_refi, dscr_loan)
    return {"uses": uses, "loan": loan, "loan_binding": binding, "ltv_refi": ltv_refi, "dscr_refi": dscr_loan, "refi": refi,
            "refi_binding": "1.20x DSCR" if dscr_loan < ltv_refi else "70% of base value", "trapped": uses - refi,
            "yoc_base": N["noi_base"] / uses if uses else math.inf, "hard": hc, "soft": soft, "contingency": cont, "carry": carry, "closing": closing}

def _bisect(f, lo, hi, it=90):
    a, b = lo, hi; fa = f(a)
    if fa * f(b) > 0: return None
    for _ in range(it):
        m = (a + b) / 2; fm = f(m)
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
    return (a + b) / 2

def recycle_breakeven(bsf, N, price):
    """Hard $/SF at which trapped cash = 0 at this land price (None: traps even at $0 hard)."""
    f = lambda h: proforma(bsf, N, price, h)["trapped"]
    if f(0) > 0: return None
    r = _bisect(f, 0, 5000)
    return r if r is not None else math.inf

def price_at(bsf, N, test):
    """Highest land price at which test(price) holds (monotone: holds at low prices). 0.0 if it holds only at $0; None if not even at $0."""
    if not test(0.0): return None
    hi = 1e6
    while test(hi) and hi < 1e12: hi *= 4
    if test(hi): return hi
    lo = 0.0
    for _ in range(100):
        m = (lo + hi) / 2
        if test(m): lo = m
        else: hi = m
    return lo

def offer(bsf, units, rents, tax_rate, aff=None, aff_share=0.0, ask=None, broker=None, recorded=None):
    """Returns the offer-stage block for one brief. ask / broker: live market price (verdict basis); recorded: (price, date) reference only."""
    N = noi(units, rents, tax_rate, aff, aff_share)
    hard_floor = DOC["working_psf"]
    def working(p):
        rbe = recycle_breakeven(bsf, N, p)
        r = proforma(bsf, N, p, hard_floor)
        return rbe is not None and rbe >= DOC["working_psf"] and r["yoc_base"] >= DOC["yoc_hurdle"]
    def strong(p):
        rbe = recycle_breakeven(bsf, N, p)
        return rbe is not None and rbe >= DOC["strong_psf"]
    pencil_ceiling = price_at(bsf, N, working)
    great = price_at(bsf, N, strong)
    acq_cap = DOC["acq_cap_psf"] * bsf
    if pencil_ceiling is None: ceiling, binds = None, "the pencil: no land price clears the $200/SF recycle break-even and the 6.5% yield-on-cost hurdle"
    elif pencil_ceiling <= acq_cap: ceiling, binds = pencil_ceiling, "the pencil (recycle break-even $200/SF and 6.5% yield on cost)"
    else: ceiling, binds = acq_cap, "the $125/BSF acquisition ceiling"
    if great is not None and ceiling is not None: great = min(great, ceiling)
    elif great is not None and ceiling is None: great = None
    out = {"noi": N, "ceiling": ceiling, "ceiling_binds": binds, "great": great, "acq_cap": acq_cap,
           "ceiling_psf": ceiling / bsf if ceiling is not None else None, "great_psf": great / bsf if great is not None else None,
           "ceiling_per_unit": ceiling / units if ceiling is not None else None, "great_per_unit": great / units if great is not None else None,
           "at_ceiling": proforma(bsf, N, ceiling, hard_floor) if ceiling is not None else None}
    live = ask if ask is not None else broker
    if live is not None:
        rbe = recycle_breakeven(bsf, N, live)
        r = proforma(bsf, N, live, hard_floor)
        ok_yoc = r["yoc_base"] >= DOC["yoc_hurdle"]
        v = ("STRONG" if rbe is not None and rbe >= DOC["strong_psf"] and ok_yoc else "PENCILS (WORKING)" if rbe is not None and rbe >= DOC["working_psf"] and ok_yoc
             else "DOES NOT PENCIL")
        if live > acq_cap: v += " - over the $125/BSF acquisition ceiling"
        out.update({"basis": "live ask" if ask is not None else "broker-confirmed figure", "price": live, "verdict": f"{v} at the {'live ask' if ask is not None else 'broker-confirmed figure'}",
                    "recycle_breakeven_at_price": rbe, "at_price": r})
    else:
        out.update({"basis": "off-market", "price": None, "verdict": "CEILING-ONLY: off-market, no price assumed; offer at or under the great-deal price, never above the ceiling"})
    if recorded:
        rp, rd = recorded
        pos = ("under the great-deal price" if great is not None and rp <= great else
               "between the great-deal price and the ceiling" if ceiling is not None and rp <= ceiling else "over the ceiling")
        out["recorded_line"] = f"Recorded sale {rd}: ${rp:,.0f} (${rp / bsf:,.2f}/BSF), {pos}. Reference only; not the verdict basis."
        out["recorded_position"] = pos
    return out
