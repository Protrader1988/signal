# LD1-LD3: R4A/R5 house-lot screen acceptance (Muse watch stratum, relayed 2026-12-12); LD4: regression on the filed zoning lots.
import csv, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "data", "finder_lowdensity.csv"))))
single = {r["bbls"]: r for r in R if r["shape"] == "house lot (single)"}
import sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine")); import units as U
def chk(tag, bbl, addr, std, qrs):
    r = single.get(bbl)
    gtz_out = r and "outside GTZ" in r["qrs_status"]   # once the DCP GTZ layer is joined, a lot outside it correctly loses the QRS tier
    ok = r and int(r["units_std_design_795"]) == std and (r["units_qrs_design_795"] == "" if (qrs is None or gtz_out) else int(r["units_qrs_design_795"] or -1) == qrs)
    # Dec 17 unit rule: the lawful max (ZR §23-52, lot x FAR / 680, >= 0.75 rounds up) prints beside the 795 design scenario
    lok = r and int(r["units_std_lawful"]) == U.lawful_units(float(r["lot_sf"]) * float(r["far_std"])) and (not r["units_qrs_lawful"] or int(r["units_qrs_lawful"]) == U.lawful_units(float(r["lot_sf"]) * float(r["far_qrs"])))
    ok = ok and lok
    print(f"{'PASS' if ok else 'FAIL'}  {tag} {addr}: lawful max {r and r['units_std_lawful']} / QRS {r and (r['units_qrs_lawful'] or 'none')} (ZR §23-52); design @795 standard {r and r['units_std_design_795']} (want {std}), QRS {r and (r['units_qrs_design_795'] or 'none')} (want {qrs if qrs is not None else 'none'}){'; ' + r['qrs_status'] if r else ' (row missing)'}")
chk("LD1", "2049000024", "3914 Laconia Ave R5D", 23, None)
chk("LD2", "2049980089", "4231 Byron Ave R5", 23, 31)
chk("LD3", "2046780016", "845 E 219th St R5", 14, 19)
want = {"X01497503": ("R4A", 1.48, 1.5), "X01446133": ("R5", 1.92, 2.0), "X01493821": ("R5", 1.86, 2.0)}
for job, (d, far, cap) in want.items():
    r = next((x for x in R if x["shape"] == f"filed zoning lot {job}"), None)
    ok = r and r["district"] == d and f"filed FAR {far} vs cap {cap:g}: within cap" in r["qrs_status"] and "CLAIMED" in r["flags"]
    print(f"{'PASS' if ok else 'FAIL'}  LD4 {job} ({d}): {r['qrs_status'] if r else 'row missing'}; printed as claimed, not verified")
bad = [r for r in R if r["district"] == "R5D" and r["units_qrs_design_795"]]
print(f"{'FAIL' if bad else 'PASS'}  LD5 no R5D row carries a QRS uplift ({len(bad)} found)")
bad = [r for r in R if r["letter_ready"] == "Y" and "assembly-flagged" in r["flags"]]
print(f"{'FAIL' if bad else 'PASS'}  LD6 no assembly-flagged row is letter-ready; {sum('assembly-flagged' in r['flags'] for r in R)} rows print 'assembly-flagged — zoning lot not assembled'")
