import json, urllib.request, urllib.parse
UA={"User-Agent":"Mozilla/5.0 (BountySnapshot/1.0)"}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read())
for ds in ["64uk-42ks","fdkv-4t4z","ic3t-wcy2","w9ak-ipjd","8h5j-fqxa","bnx9-e6tj","636b-3b5g","8y4t-faws","yjxr-fw8i","7isb-wh4c"]:
    try:
        v=get(f"https://data.cityofnewyork.us/api/views/{ds}.json")
        cols=[(c["fieldName"],c["dataTypeName"]) for c in v.get("columns",[])]
        print(f"\n## {ds} | {v.get('name')} | rowsUpdatedAt {v.get('rowsUpdatedAt')} | attribution {v.get('attribution')}")
        print(" cols:", cols)
        s=get(f"https://data.cityofnewyork.us/resource/{ds}.json?$limit=1")
        print(" sample:", json.dumps(s[0])[:900] if s else None)
    except Exception as e: print(ds,"ERR",e)
for name,u in [("MAPPLUTO","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/MAPPLUTO/FeatureServer/0"),
 ("ZoningDistricts","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/ZoningDistricts/FeatureServer/0"),
 ("nycmih","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/nycmih/FeatureServer/0"),
 ("nysp_sd","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/nysp_sd/FeatureServer/0"),
 ("nyedes","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/nyedesignations/FeatureServer/0"),
 ("DCM","https://services5.arcgis.com/GfwWNkhOj9bNBqoJ/arcgis/rest/services/DCM_Street_Center_Line/FeatureServer/0"),
 ("NFHL28","https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/28"),
 ("NFHL3","https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer/3")]:
    try:
        v=get(u+"?f=json")
        print(f"\n## {name} | {v.get('name')} | maxRecordCount {v.get('maxRecordCount')} | editingInfo {v.get('editingInfo')} | adv {v.get('advancedQueryCapabilities',{}).get('supportsPagination')}")
        print(" fields:", [f['name'] for f in v.get('fields',[])])
        q=get(u+"/query?"+urllib.parse.urlencode({"where":"1=1","outFields":"*","returnGeometry":"false","resultRecordCount":1,"f":"json"}))
        print(" sample:", json.dumps(q.get('features',[{}])[0].get('attributes'))[:700])
    except Exception as e: print(name,"ERR",e)
# Bronx PLUTO count & version
print(get("https://data.cityofnewyork.us/resource/64uk-42ks.json?$select=count(*),max(version)&$where=borough='BX'"))
