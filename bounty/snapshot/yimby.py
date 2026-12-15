"""New York YIMBY ingest (Nikko, Dec 13): proposed-development intelligence (address, units, developer / architect AS REPORTED).
Every item is a LEAD. Before it appears anywhere it is cross-checked against NYC Open Data:
  DOB NOW job filings (w9ak-ipjd) by house number + street + borough, and ZAP (2iga-a6mk project BBLs -> hgx4-8ukb projects) by the filing's BBL.
Verification state per item: VERIFIED DOB+ZAP / VERIFIED DOB / VERIFIED ZAP / NO MATCH (lead only) / UNPARSED (no street address in the item) / OUTSIDE NYC.
Output: bounty/snapshot/yimby_leads.csv (cumulative, one row per article) and bounty/data/yimby_leads.md. Leads never feed a brief or a finder row."""
import sys as _gsys, os as _gos; _gsys.path.insert(0, _gos.path.join(_gos.path.dirname(_gos.path.abspath(__file__)), "../guard")); from guard import atomic_open, atomic_write  # Dec 15: outputs are replaced atomically, never truncated before their replacement exists
import csv, html, json, os, re, urllib.parse
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
HERE = os.path.dirname(os.path.abspath(__file__))
OUTC = os.path.join(HERE, "yimby_leads.csv")
OUTM = os.path.join(HERE, "yimby_leads.md")
SITE = "https://newyorkyimby.com"
BORO = {"manhattan": "MANHATTAN", "bronx": "BRONX", "the bronx": "BRONX", "brooklyn": "BROOKLYN", "queens": "QUEENS", "staten island": "STATEN ISLAND"}
SUF = r"(Street|St|Avenue|Ave|Road|Rd|Place|Pl|Boulevard|Blvd|Parkway|Pkwy|Drive|Dr|Lane|Terrace|Court|Way|Broadway|Concourse|Plaza|Expressway|Highway|Turnpike|Square|Walk|Loop|Row)"
STRIP = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def items(B, days):
    since = datetime.now(timezone.utc) - timedelta(days=days)
    out = []
    try:   # WordPress REST: title + full content, filtered by date
        page = 1
        while page <= 10:
            r = B.get(f"{SITE}/wp-json/wp/v2/posts", {"after": since.strftime("%Y-%m-%dT%H:%M:%S"), "per_page": 100, "page": page, "_fields": "date_gmt,link,title,excerpt,content"}, tries=2, timeout=60)
            if not r: break
            for p in r: out.append({"date": p["date_gmt"][:10], "link": p["link"], "title": STRIP(p["title"]["rendered"]), "text": STRIP(p.get("content", {}).get("rendered") or p.get("excerpt", {}).get("rendered"))})
            if len(r) < 100: break
            page += 1
        if out: return out, "WordPress REST /wp-json/wp/v2/posts"
    except Exception as e:
        print(f"yimby: REST failed ({str(e)[:100]}); falling back to the paged RSS feed")
    import urllib.request, xml.etree.ElementTree as ET
    for page in range(1, 40):
        raw = urllib.request.urlopen(urllib.request.Request(f"{SITE}/feed?paged={page}", headers=B.UA), timeout=60).read()
        its = ET.fromstring(raw).findall(".//item")
        if not its: break
        stop = False
        for it in its:
            d = parsedate_to_datetime(it.findtext("pubDate"))
            if d < since: stop = True; continue
            out.append({"date": d.strftime("%Y-%m-%d"), "link": it.findtext("link"), "title": STRIP(it.findtext("title")), "text": STRIP(it.findtext("description"))})
        if stop: break
    return out, "RSS /feed?paged=N"
def parse(it):
    t = it["title"]; x = it["text"]
    m = re.search(r"\b(?:at|for|of)\s+(\d+[A-Z]?(?:-\d+[A-Z]?)?\s+(?:[NSEW]\.?\s+|North |South |East |West )?[\w.'-]+(?:\s+[\w.'-]+){0,3}?\s+" + SUF + r")\b", t)
    bo = next((v for k, v in BORO.items() if re.search(rf",\s*{k}\b", t, re.I)), None) or next((v for k, v in BORO.items() if re.search(rf"\b{k}\b", t, re.I)), None)
    units = re.search(r"(\d[\d,]*)[- ](?:residential |rental |condominium |condo |affordable |apartment |dwelling )?units?\b", t + " " + x, re.I)
    dev = re.search(r"(?:developed by|developer(?: is)?|by developer|listed as (?:the )?owner(?: is)?|owner(?: is| of record is)?|under the [\w ]+ of)\s+([A-Z][\w&.,' -]{2,60}?)(?=[.,;]| and | is | with |$)", x)
    dev2 = re.search(r"([A-Z][\w&.' -]{2,60}?) (?:is|are) (?:the )?(?:developer|owner)", x)
    arc = re.search(r"(?:designed by|architect of record is|architect(?: is)?|by architect)\s+([A-Z][\w&.,' -]{2,60}?)(?=[.,;]| and | is | with |$)", x) or re.search(r"([A-Z][\w&.' -]{2,60}?) (?:is|are) (?:the )?architect", x)
    return {"address": m.group(1).strip() if m else "", "borough": bo or "", "units_reported": units.group(1).replace(",", "") if units else "",
            "developer_reported": (dev or dev2).group(1).strip() if (dev or dev2) else "", "architect_reported": arc.group(1).strip() if arc else ""}
def street_key(s):
    s = s.upper().replace(".", "")
    s = re.sub(r"\b(STREET|ST)\b", "", s); s = re.sub(r"\b(AVENUE|AVE)\b", "", s)
    s = re.sub(r"(\d+)(ST|ND|RD|TH)\b", r"\1", s)
    for a, b in (("EAST ", "E "), ("WEST ", "W "), ("NORTH ", "N "), ("SOUTH ", "S ")): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()
def verify(B, p):
    if not p["address"]: return "UNPARSED (no street address in the item)", "", "", "", ""
    if not p["borough"]: return "OUTSIDE NYC or borough not stated", "", "", "", ""
    hn, st = p["address"].split(" ", 1)
    hn = hn.split("-")[0] if p["borough"] != "QUEENS" else hn
    rows = B.get(f"{B.SODA}/resource/w9ak-ipjd.json", {"$where": f"house_no='{hn}' and upper(borough)='{p['borough']}'", "$limit": 200}, tries=2, timeout=90)
    k = street_key(st)
    hit = [r for r in rows if street_key(r.get("street_name", "")) == k or k.split(" ")[0] in street_key(r.get("street_name", "")).split(" ")]
    nb = [r for r in hit if str(r.get("job_type", "")).upper().startswith(("NEW BUILDING", "NB"))] or hit
    dob = "; ".join(sorted({f"{r.get('job_filing_number')} {r.get('job_type')} {str(r.get('filing_status') or r.get('current_status_date') or '')[:30]} units {r.get('proposed_dwelling_units') or 'n/a'}" for r in nb[:6]}))
    bbl = next((str(r.get("bbl")).split(".")[0] for r in nb if r.get("bbl")), "")
    zap = ""
    if bbl:
        zb = B.get(f"{B.SODA}/resource/2iga-a6mk.json", {"$where": f"bbl='{bbl}'", "$limit": 50}, tries=2, timeout=90)
        ids = sorted({r.get("project_id") for r in zb if r.get("project_id")})
        if ids:
            zp = B.get(f"{B.SODA}/resource/hgx4-8ukb.json", {"$where": "project_id in (" + ",".join(f"'{i}'" for i in ids[:20]) + ")", "$limit": 50}, tries=2, timeout=90)
            zap = "; ".join(f"{r.get('project_id')} {r.get('project_name')} ({r.get('public_status') or r.get('project_status')})" for r in zp)
    state = "VERIFIED DOB+ZAP" if dob and zap else "VERIFIED DOB" if dob else "VERIFIED ZAP" if zap else "NO MATCH (lead only)"
    units_dob = next((r.get("proposed_dwelling_units") for r in nb if r.get("proposed_dwelling_units")), "")
    return state, bbl, dob, zap, units_dob
CLOSED = re.compile(r"\((Completed|Record Closed|Withdrawn|Terminated|Disapproved)[^)]*\)", re.I)
def state_of(r):
    """ZAP counts as verification only for a project still in motion; completed or closed ZAP projects on the BBL are history, printed but not verification."""
    v = r.get("verification", "")
    if not v.startswith(("VERIFIED", "NO MATCH")): return v
    z = [x for x in (r.get("zap_projects") or "").split("; ") if x]
    live = [x for x in z if not CLOSED.search(x)]
    d = bool(r.get("dob_filings"))
    return "VERIFIED DOB+ZAP" if d and live else "VERIFIED DOB" if d else "VERIFIED ZAP" if live else "NO MATCH (lead only)"
def run(B, m, days=8):
    its, route = items(B, days)
    have = {}
    if os.path.exists(OUTC):
        for r in csv.DictReader(open(OUTC)): have[r["link"]] = r
    new = 0
    for it in its:
        if it["link"] in have: continue
        p = parse(it)
        try: st, bbl, dob, zap, ud = verify(B, p)
        except Exception as e: st, bbl, dob, zap, ud = f"CROSS-CHECK FAILED ({str(e)[:60]})", "", "", "", ""
        have[it["link"]] = {"date": it["date"], "title": it["title"], "link": it["link"], **p, "verification": st, "bbl": bbl, "units_dob": ud, "dob_filings": dob, "zap_projects": zap,
                            "checked_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d")}
        new += 1
    F = ["date", "title", "link", "address", "borough", "units_reported", "developer_reported", "architect_reported", "verification", "bbl", "units_dob", "dob_filings", "zap_projects", "checked_utc"]
    for r in have.values(): r["verification"] = state_of(r)
    rows = sorted(have.values(), key=lambda r: r["date"], reverse=True)
    with atomic_open(OUTC, "w", newline="") as fh:
        w = csv.DictWriter(fh, F); w.writeheader(); w.writerows(rows)
    from collections import Counter
    c = Counter(r["verification"].split(" (")[0] for r in rows)
    L = ["# New York YIMBY leads", "", f"Source: {SITE} ({route}); swept {datetime.now(timezone.utc):%Y-%m-%d}. Every item is a LEAD: developer, architect and unit counts are AS REPORTED by YIMBY. "
         "Verification is a match against NYC Open Data DOB NOW job filings (w9ak-ipjd) and ZAP (2iga-a6mk / hgx4-8ukb); a completed or closed ZAP project on the BBL is history, not verification. Leads never feed a brief or a finder row.", "",
         f"{len(rows)} items on record ({new} new this sweep): " + "; ".join(f"{k} {v}" for k, v in c.most_common()), "",
         "| date | address | boro | units (reported / DOB) | developer (reported) | architect (reported) | verification | BBL |", "|---|---|---|---|---|---|---|---|"]
    for r in rows[:300]:
        L.append(f"| {r['date']} | [{r['address'] or r['title'][:60]}]({r['link']}) | {r['borough']} | {r['units_reported'] or '-'} / {r['units_dob'] or '-'} | {r['developer_reported'] or '-'} | {r['architect_reported'] or '-'} | {r['verification']} | {r['bbl'] or '-'} |")
    atomic_write(OUTM, "\n".join(L) + "\n")
    B.entry(m, "yimby", dataset="New York YIMBY (news; leads only)", publisher="New York YIMBY", source=f"{SITE} ({route})", publisher_release=f"swept {datetime.now(timezone.utc):%Y-%m-%d}", rows=len(rows))
    print(f"yimby: {len(its)} items in the window via {route}; {new} new; states {dict(c)}")
