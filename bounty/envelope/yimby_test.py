"""YB1-YB3: New York YIMBY leads are leads only, every one labeled with its verification state."""
import csv, glob, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def ok(c, m): print(f"{'PASS' if c else 'FAIL'}  {m}")
p = os.path.join(R, "snapshot", "yimby_leads.csv")
if not os.path.exists(p):
    ok(False, "YB0 yimby_leads.csv present (weekly snapshot dataset 'yimby')"); raise SystemExit(0)
rows = list(csv.DictReader(open(p)))
S = re.compile(r"^(VERIFIED DOB\+ZAP|VERIFIED DOB|VERIFIED ZAP|NO MATCH \(lead only\)|UNPARSED \(no street address in the item\)|OUTSIDE NYC or borough not stated|CROSS-CHECK FAILED)")
ok(rows and all(S.match(r["verification"]) for r in rows), f"YB1 every YIMBY item carries a verification state ({len(rows)} items)")
ok(all((r["dob_filings"] if "DOB" in r["verification"] else True) and (r["zap_projects"] if "ZAP" in r["verification"].replace("DOB", "") else True) for r in rows if r["verification"].startswith("VERIFIED")), f"YB2 every VERIFIED item shows its DOB NOW / ZAP evidence ({sum(r['verification'].startswith('VERIFIED') for r in rows)} verified)")
links = {r["link"] for r in rows}
used = [f for f in glob.glob(os.path.join(R, "data", "**", "*.md"), recursive=True) + glob.glob(os.path.join(R, "data", "*.csv")) if any(l in open(f, errors="ignore").read() for l in links)]
ok(not used, f"YB3 leads stay leads: no YIMBY item appears in a brief or finder file ({len(used)} found)")
