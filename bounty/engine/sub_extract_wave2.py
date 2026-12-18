"""Sub / team extraction, second wave (Dec 18, 2026). Runs in CI (GitHub Actions reaches NYC Open Data; the workspace does not).

Reads the first pass (bounty/inbox/sub-extraction-2026-12-12/projects.csv) and writes bounty/data/sub_extraction_wave2/:
  permit_issuance_team.csv  legacy DOB Permit Issuance (ipu4-2q9a) permittees on every BIS-era job of the first pass:
                            the BIS-era trade teams the first pass could not fill (README gap 2). Fields copied as recorded,
                            including the permittee phone field the dataset publishes (the first pass had no phone field).
  rroku_trade_footprint.csv every permit whose permittee (DOB NOW Approved Permits rbx6-tga4: applicant_*; Permit Issuance:
                            permittee_s_*) carries the surname RROKU: the trade footprint (README second-wave item 3), with the
                            owner as recorded and whether that owner also carries the surname (own project) or not (works for others).
  pw3_status.md             PW3 cost affidavits are documents on the DOB NOW public portal, not an Open Data field: named, not pulled.
  run.json                  counts, datasets, pull time.
Nothing is inferred: every value is the source record's own; a blank stays blank.
"""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # outputs replaced atomically
import csv, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SODA = "https://data.cityofnewyork.us/resource/"
UA = {"User-Agent": "bounty-sub-extraction/1.0"}
OUT = os.path.join(ROOT, "data", "sub_extraction_wave2")
FIRST = os.path.join(ROOT, "inbox", "sub-extraction-2026-12-12", "projects.csv")

def get(ds, where, select=None):
    rows, off = [], 0
    while True:
        p = {"$where": where, "$limit": 50000, "$offset": off, "$order": ":id"}
        if select: p["$select"] = select
        for i in range(6):
            try:
                page = json.loads(urllib.request.urlopen(urllib.request.Request(SODA + ds + ".json?" + urllib.parse.urlencode(p), headers=UA), timeout=180).read()); break
            except Exception as e:
                last = e; time.sleep(4 * 2 ** i)
        else: raise RuntimeError(f"{ds}: {last}")
        rows += page
        if len(page) < 50000: return rows
        off += 50000

def name(*parts): return " ".join(x.strip() for x in parts if x and x.strip())

def main():
    os.makedirs(OUT, exist_ok=True)
    P = list(csv.DictReader(open(FIRST)))
    bis = {}
    for r in P:
        for j in re.findall(r"\b\d{9}\b", r["job_number"]): bis.setdefault(j, r)
    # 1. Legacy Permit Issuance for the BIS-era jobs
    pi = []
    js = sorted(bis)
    for i in range(0, len(js), 80):
        pi += get("ipu4-2q9a", "job__ in(" + ",".join(f"'{j}'" for j in js[i:i + 80]) + ")")
    F1 = ["job_number", "address", "permit_type", "permit_subtype", "work_type", "permittee", "permittee_business", "license_type", "license_number",
          "phone_as_recorded", "issuance_date", "permit_status", "first_pass_tag", "source_dataset"]
    seen, out1 = set(), []
    for r in pi:
        j = r.get("job__", "")
        row = {"job_number": j, "address": name(r.get("house__"), r.get("street_name")), "permit_type": r.get("permit_type", ""), "permit_subtype": r.get("permit_subtype", ""),
               "work_type": r.get("work_type", ""), "permittee": name(r.get("permittee_s_first_name"), r.get("permittee_s_last_name")),
               "permittee_business": (r.get("permittee_s_business_name") or "").strip(), "license_type": r.get("permittee_s_license_type", ""),
               "license_number": r.get("permittee_s_license__", ""), "phone_as_recorded": (r.get("permittee_s_phone__") or "").strip(),
               "issuance_date": (r.get("issuance_date") or "")[:10], "permit_status": r.get("permit_status", ""),
               "first_pass_tag": bis.get(j, {}).get("tag", ""), "source_dataset": "DOB Permit Issuance (ipu4-2q9a)"}
        k = (j, row["permit_type"], row["work_type"], row["permittee"], row["permittee_business"], row["license_number"])
        if k in seen: continue
        seen.add(k); out1.append(row)
    out1.sort(key=lambda r: (r["job_number"], r["permit_type"], r["issuance_date"]))
    with atomic_open(os.path.join(OUT, "permit_issuance_team.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, F1); w.writeheader(); w.writerows(out1)
    # 2. RROKU trade footprint
    now = get("rbx6-tga4", "upper(applicant_last_name) like '%RROKU%' OR upper(applicant_business_name) like '%RROKU%'")
    leg = get("ipu4-2q9a", "upper(permittee_s_last_name) like '%RROKU%' OR upper(permittee_s_business_name) like '%RROKU%'")
    F2 = ["job_number", "address", "borough", "work_type", "permittee", "permittee_business", "license_type", "license_number", "owner_as_recorded",
          "owner_carries_rroku", "estimated_job_cost", "issued_date", "source_dataset"]
    out2 = []
    for r in now:
        ow = name(r.get("owner_business_name"), r.get("owner_name"))
        out2.append({"job_number": r.get("job_filing_number", ""), "address": name(r.get("house_no"), r.get("street_name")), "borough": r.get("borough", ""),
                     "work_type": r.get("work_type", ""), "permittee": name(r.get("applicant_first_name"), r.get("applicant_last_name")),
                     "permittee_business": (r.get("applicant_business_name") or "").strip(), "license_type": r.get("permittee_s_license_type", ""),
                     "license_number": r.get("applicant_license", ""), "owner_as_recorded": ow, "owner_carries_rroku": "Y" if "RROKU" in ow.upper() else "N",
                     "estimated_job_cost": r.get("estimated_job_costs", ""), "issued_date": (r.get("issued_date") or "")[:10], "source_dataset": "DOB NOW Approved Permits (rbx6-tga4)"})
    for r in leg:
        ow = name(r.get("owner_s_business_name"), r.get("owner_s_first_name"), r.get("owner_s_last_name"))
        out2.append({"job_number": r.get("job__", ""), "address": name(r.get("house__"), r.get("street_name")), "borough": r.get("borough", ""),
                     "work_type": name(r.get("permit_type"), r.get("work_type")), "permittee": name(r.get("permittee_s_first_name"), r.get("permittee_s_last_name")),
                     "permittee_business": (r.get("permittee_s_business_name") or "").strip(), "license_type": r.get("permittee_s_license_type", ""),
                     "license_number": r.get("permittee_s_license__", ""), "owner_as_recorded": ow, "owner_carries_rroku": "Y" if "RROKU" in ow.upper() else "N",
                     "estimated_job_cost": "", "issued_date": (r.get("issuance_date") or "")[:10], "source_dataset": "DOB Permit Issuance (ipu4-2q9a)"})
    # the SQL LIKE also matches other surnames that contain the letters (FRROKU): keep only the surname RROKU as a whole word
    WORD = re.compile(r"\bRROKU\b")
    dropped = sorted({r["permittee"] for r in out2 if not (WORD.search(r["permittee"].upper()) or WORD.search(r["permittee_business"].upper()))})
    out2 = [r for r in out2 if WORD.search(r["permittee"].upper()) or WORD.search(r["permittee_business"].upper())]
    for r in out2: r["owner_carries_rroku"] = "Y" if WORD.search(r["owner_as_recorded"].upper()) else "N"
    out2.sort(key=lambda r: (r["owner_carries_rroku"], r["job_number"], r["issued_date"]))
    with atomic_open(os.path.join(OUT, "rroku_trade_footprint.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, F2); w.writeheader(); w.writerows(out2)
    jobs_other = {r["job_number"] for r in out2 if r["owner_carries_rroku"] == "N"}
    with atomic_open(os.path.join(OUT, "pw3_status.md"), "w") as fh:
        fh.write("# PW3 cost affidavits: not pulled (named open item)\n\nPW3 (Cost Affidavit) is a document in each job's DOB NOW public-portal document list "
                 "(a8-dobnow / DOB NOW: Build public portal), not a field of any NYC Open Data dataset. It is read per job in the portal; this CI pull cannot reach it. "
                 "Until it is read, the substantive filed costs remain the permit estimated_job_costs (first pass) and are labeled as filed-cost totals, not contract values.\n")
    run = {"pulled_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "bis_jobs_queried": len(js), "bis_jobs_with_permits": len({r["job_number"] for r in out1}),
           "permit_issuance_rows": len(out1), "rows_with_phone": sum(1 for r in out1 if r["phone_as_recorded"]),
           "rroku_permit_rows": len(out2), "excluded_other_surnames": dropped, "rroku_jobs_owner_not_rroku": len(jobs_other), "rroku_jobs_total": len({r["job_number"] for r in out2}),
           "datasets": {"ipu4-2q9a": "DOB Permit Issuance", "rbx6-tga4": "DOB NOW: Build Approved Permits"}}
    atomic_write(os.path.join(OUT, "run.json"), json.dumps(run, indent=1))
    print(json.dumps(run))

if __name__ == "__main__": main()
