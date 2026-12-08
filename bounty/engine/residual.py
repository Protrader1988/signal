"""
BOUNTY — suburban residual land value (NY suburbs · CT · NJ). v1, Oct 2026.

The suburban boards used to show "est. units at 20/acre" and an assessed value.
That is a list, not a deal. This module turns each parcel into a next action:

  realistic units   = acres x a density the town will actually approve for
                      for-sale townhomes / small multifamily (not 20/acre)
  revenue           = units x published sale price per unit for that market
  all-in build cost = units x (townhome shell + site/infra + soft/financing)
  max land offer    = revenue x (1 - selling cost - required profit) - build cost
  headroom          = max offer / asking proxy (full market value from the roll;
                      NJ: assessed value, flagged, because NJ ratios vary by town)
  action            = offer (headroom >= 1), negotiate (0.7-1.0), pass (< 0.7)

Every number here is a published, editable assumption. Sale prices are 2026
new-construction townhome / condo price points by submarket, deliberately set
toward the low end so a "offer" label survives a bad month. Verify zoning,
sewer and wetlands at town hall before any offer; the point of this model is to
tell you which 20 parcels are worth that phone call.
"""

SALE_PRICE_PER_UNIT = {}  # pulled 2026-12-08 (per-town zoning rule / Job 16): unsourced regional estimates

# Density the town will plausibly approve for a townhome / small-multifamily project (units/acre).
DENSITY = {}  # pulled 2026-12-08 (per-town zoning rule / Job 16): unsourced regional estimates

# Land floors ($/acre). Assessment-roll "market value" on vacant land is often a fraction of what
# an owner will take (Greenwich backcountry at $250k/acre, a White Plains lot at $35k). The asking
# proxy is max(roll value, floor x acres) so headroom is measured against a price a seller might say yes to.
LAND_FLOOR_PER_ACRE = {}  # pulled 2026-12-08 (per-town zoning rule / Job 16): unsourced regional estimates
MAX_UNITS = {}  # pulled 2026-12-08   # above this the project is a different business (and a different approval fight)

BUILD = {}  # pulled 2026-12-08 (per-town zoning rule / Job 16): unsourced regional estimates

def _tier(table, region, town):
    t = (town or "").upper().strip()
    reg = table.get(region, {})
    for k, v in reg.get("tier", {}).items():
        if k in t: return v
    return reg.get("default")

def density(region, town, eight_30g=False):
    d = DENSITY.get(region, {})
    tiered = _tier(DENSITY, region, town)
    if tiered: return tiered
    base = d.get("default", 8)
    if region == "CT" and eight_30g:
        base = max(base, d.get("with_8_30g", 10))
    return base

def residual(region, town, acres, asking_proxy, eight_30g=False, density_override=None):
    """Return the residual-land dict for a parcel."""
    dens = density_override or density(region, town, eight_30g)
    if region == "NJ": dens = min(dens, DENSITY["NJ"]["cap"])
    units = min(int(acres * dens), MAX_UNITS.get(region, 60))
    if units < 1:
        return None
    floor = (_tier(LAND_FLOOR_PER_ACRE, region, town) or LAND_FLOOR_PER_ACRE[region]["default"]) * acres
    roll = asking_proxy or 0
    asking_proxy = max(roll, floor)
    asking_source = "roll market value" if roll >= floor else "land floor ($/acre published assumption; roll value is below it)"
    price = _tier(SALE_PRICE_PER_UNIT, region, town) or SALE_PRICE_PER_UNIT[region]["default"]
    dense = dens >= 14
    if dense:
        unit_sf, hard_psf = BUILD["multifamily_unit_sf"], BUILD["multifamily_hard_psf"]
        price = int(price * 0.80)   # condo/flat price point vs townhome
    else:
        unit_sf, hard_psf = BUILD["townhome_sf"], BUILD["hard_psf"]
    revenue = units * price
    if region == "CT" and eight_30g:
        sa = SALE_PRICE_PER_UNIT["CT"]["set_aside_pct"]; f = SALE_PRICE_PER_UNIT["CT"]["set_aside_price_factor"]
        revenue = units * price * ((1 - sa) + sa * f)
    hard = units * unit_sf * hard_psf
    site = units * BUILD["site_infra_per_unit"]
    soft = (hard + site) * BUILD["soft_fin_pct"]
    build = hard + site + soft
    net_rev = revenue * (1 - BUILD["selling_cost_pct"] - BUILD["profit_pct"])
    max_land = net_rev - build
    head = (max_land / asking_proxy) if asking_proxy and asking_proxy > 0 else None
    if max_land <= 0:
        action, why = "pass", "build cost exceeds net sale revenue at this density"
    elif units >= MAX_UNITS.get(region, 60) and region == "CT":
        action, why = ("negotiate", f"capped at {units} units; an 8-30g project this size is a multi-year approval fight — only with sewer and a town-center site") if head and head >= 0.7 else ("pass", "capped size; residual below floor")
    elif head is None:
        action, why = "negotiate", "no asking proxy on the roll; residual is positive"
    elif head >= 1.0:
        action, why = "offer", f"residual land value is {head:.0%} of roll market value"
    elif head >= 0.70:
        action, why = "negotiate", f"residual is {head:.0%} of roll value; needs a motivated seller"
    else:
        action, why = "pass", f"residual is {head:.0%} of roll value"
    return {"realistic_density_uac": dens, "realistic_units": units, "sale_price_per_unit": int(price),
            "asking_proxy": int(asking_proxy), "asking_source": asking_source,
            "revenue": int(revenue), "build_cost": int(build), "max_offer": int(max(0, max_land)),
            "headroom": (round(head, 2) if head is not None else None),
            "action": action, "action_why": why,
            "profit_at_max_offer": int(revenue * BUILD["profit_pct"]),
            "product": "mid-rise condo/rental" if dense else "townhomes"}

ASSUMPTIONS = {"sale_price_per_unit": SALE_PRICE_PER_UNIT, "density": DENSITY, "build": BUILD,
               "land_floor_per_acre": LAND_FLOOR_PER_ACRE, "max_units": MAX_UNITS,
               "note": "Residual land value = net sale revenue (after 6% selling cost and 15% profit) minus owner-builder construction. Max offer is the land price at which the project still earns the target margin. Verify zoning, sewer, wetlands before offering."}
