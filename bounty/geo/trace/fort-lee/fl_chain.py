import csv,json,re
from collections import Counter
PL={r['PAMS_PIN']:r for r in csv.DictReader(open('bounty/inbox/fort-lee-old-to-new-block-lot-parcel-level.csv'))}
T={r['printkey']:r for r in csv.DictReader(open('bounty/snapshot/fort-lee/traced_zoning.csv'))}
P={r['printkey']:r for r in csv.DictReader(open('bounty/snapshot/fort-lee/parcels.csv'))}
def R(a,b): return set(range(a,b+1))
CHAIN=[  # in subsection order; a later subsection supersedes an earlier one for the same lot
 ("§410-9D", {4302:R(24,28),4303:R(1,5)|{26,27,28},4304:{1,2}|R(20,23)}, "C-2"),
 ("§410-9D", {4806:{2,3,5}}, "C-1"),
 ("§410-9E", {4302:R(10,24),4303:R(5,26),4304:R(3,19),4305:"ALL"}, "R-10A"),
 ("§410-9C/H", {4801:"ALL",4802:"ALL",4803:"ALL"}, "C-1A"),
 ("§410-9I", {4804:R(1,11),4805:{1,5,6,7,8,9},4806:{1}}, "R-6A"),
 ("§410-9K", {4302:R(12,24),4303:R(4,26),4304:R(3,19),4305:R(1,9)}, "R-5A"),
 ("§410-9L", {4305:R(10,16)|R(23,40)}, "R-7A"),
 ("§410-9N", {4806:R(2,8),4302:{10,11},4305:R(19,22)}, "C-1B"),
]
LATER={"0219_4355_17":("R-7B","§410-84.1A (R-7B is the single 69 Main Street site, Block 4355 Lot 17; map revision 04-16-10 'ADD R-7B'), superseding §410-9L")}
out={}
for k,p in P.items():
    pl=PL.get(k)
    if not pl or not pl['OldBlockNumber'].strip(): continue
    b=int(pl['OldBlockNumber']); tok=pl['OldLotNumber'].split()
    if b not in (4302,4303,4304,4305,4801,4802,4803,4804,4805,4806) or not tok: continue
    l=int(tok[0]); d=None; why=[]
    for sec,m,dist in CHAIN:
        if b in m and (m[b]=="ALL" or l in m[b]): d=dist; why.append(sec)
    if k in LATER: d,w=LATER[k]; why.append(w)
    out[k]=dict(addr=p['address'],old=f"{b}-{l}"+(f" ({pl['OldLotNumber'].strip()})" if len(tok)>1 else ""),dist=d,why=' then '.join(why),traced=T[k]['district_traced'])
json.dump(out,open('/tmp/fl_chain.json','w'),indent=1)
print(len(out),Counter((v['dist'],v['traced'] or '-') for v in out.values()).most_common())
# traced chain districts outside the text list
held=[k for k,t in T.items() if t['district_traced'] in ('R-5A','R-6A','R-10A','C-1B') and k not in out]
print('traced chain-district parcels outside the lists',len(held),Counter(T[k]['district_traced'] for k in held), Counter((PL.get(k) or {}).get('OldBlockNumber','(no old number)') for k in held).most_common(8))
