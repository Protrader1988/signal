import json, urllib.request, urllib.parse
UA={"User-Agent":"Mozilla/5.0 (BountySnapshot/1.0)"}
import time
def get(u,p):
    for i in range(7):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u+"?"+urllib.parse.urlencode(p),headers=UA),timeout=120).read())
        except Exception as e: last=e; time.sleep(5*2**i)
    raise last
S="https://data.cityofnewyork.us/resource/"
L=get(S+"8h5j-fqxa.json",{"$where":"borough=2 AND block=2344","$limit":5000})
ids=sorted({r["document_id"] for r in L})
print("block 2344 legals",len(L),"docs",len(ids))
lots={}
for r in L: lots.setdefault(r["document_id"],set()).add((r["lot"],r.get("street_number"),r.get("street_name")))
M=[]
for i in range(0,len(ids),150):
    M+=get(S+"bnx9-e6tj.json",{"$where":"document_id in("+",".join(f"'{d}'" for d in ids[i:i+150])+") AND recorded_datetime > '2023-01-01'","$limit":5000})
for m in sorted(M,key=lambda x:x["recorded_datetime"]):
    print(m["recorded_datetime"][:10],m["doc_type"],m.get("document_amt"),m["document_id"],sorted(lots[m["document_id"]])[:4])
print(get(S+"w9ak-ipjd.json",{"$select":"borough,count(*)","$group":"borough"}))
for r in get(S+"w9ak-ipjd.json",{"$where":"block in('2344','02344') AND upper(street_name) like '%WALTON%'","$limit":50}):
    print("DOBNOW",r.get("job_filing_number"),r.get("filing_date","")[:10],r.get("house_no"),r.get("street_name"),r.get("lot"),r.get("filing_status"),r.get("job_type"),r.get("proposed_dwelling_units"))
