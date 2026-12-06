import json, urllib.request, urllib.parse, time
UA={"User-Agent":"Mozilla/5.0 (BountySnapshot/1.0)"}
def get(u,p):
    for i in range(7):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u+"?"+urllib.parse.urlencode(p),headers=UA),timeout=120).read())
        except Exception as e: last=e; time.sleep(5*2**i)
    raise last
S="https://data.cityofnewyork.us/resource/"
for ds in ["w9ak-ipjd","rbx6-tga4","ipu4-2q9a"]:
    try:
        print(ds, get(S+ds+".json",{"$select":"borough,count(*) as n","$group":"borough","$limit":100}))
        print(ds, "max filing", get(S+ds+".json",{"$select":"max(filing_date) as f, count(*) as n"}))
    except Exception as e: print(ds,"ERR",e)
print(get(S+"w9ak-ipjd.json",{"$where":"upper(street_name) like '%GRAND CONCOURSE%'","$limit":3}))
