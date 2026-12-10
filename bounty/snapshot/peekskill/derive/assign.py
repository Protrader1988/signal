# Peekskill derived district basis: City April 2009 sheet (scan) + filed amendment chain, by county parcel.
import pickle, json, collections, csv, re, numpy as np
from PIL import Image, ImageDraw; Image.MAX_IMAGE_PIXELS=None
from pyproj import Transformer
out=pickle.load(open('/tmp/pkw/cls.pkl','rb'))
lab=np.load('/tmp/pkw/lab8.npy'); H,W=lab.shape
A=np.load('/tmp/pkw/affine.npy'); Mi=np.linalg.inv(A[:,:2]); t=A[:,2]
tf=Transformer.from_crs(4326,2260,always_xy=True)
F={f['properties']['PRINTKEY']:f for f in json.load(open('/home/claude/signal/bounty/snapshot/peekskill/layers/county_parcels.geojson'))['features']}
def region(pk):
    f=F[pk]; g=f['geometry']
    polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    mk=Image.new('1',(W,H),0); d=ImageDraw.Draw(mk); x0=y0=10**9; x1=y1=0
    for p in polys:
        r=np.array(p[0]); X,Y=tf.transform(r[:,0],r[:,1]); px=(np.c_[X,Y]-t)@Mi.T
        d.polygon([tuple(q) for q in px],fill=1)
        x0=min(x0,px[:,0].min());x1=max(x1,px[:,0].max());y0=min(y0,px[:,1].min());y1=max(y1,px[:,1].max())
    x0,y0=max(0,int(x0)),max(0,int(y0)); x1,y1=min(W,int(x1)+1),min(H,int(y1)+1)
    if x1<=x0 or y1<=y0: return 0
    v=lab[y0:y1,x0:x1][np.asarray(mk.crop((x0,y0,x1,y1)))]; v=v[v>0]
    return collections.Counter(v.tolist()).most_common(1)[0][0] if len(v) else 0
rows={}
for o in out:
    p=o[0]; pk=p['PRINTKEY']
    rows[pk]=dict(printkey=pk,address=p.get('PROPADDRESS',''),sheet_class=o[1] or '',second=o[3] if o[1] else '',margin=round(o[4],1) if o[1] else 0,region=region(pk) if o[1] else 0)
vote=collections.defaultdict(collections.Counter)
for r in rows.values():
    if r['sheet_class'] and r['margin']>=6 and r['region']: vote[r['region']][r['sheet_class']]+=1
for r in rows.values():
    c=r['sheet_class']
    if not c or c=='NONE': r['district']='';r['basis']='PERSON CHECK';r['note']='no map fill at parcel (outside sheet extent, water or unmapped)';continue
    if r['margin']>=6: r['district']=c;r['basis']='DERIVED';r['note']='sheet color';continue
    v=vote.get(r['region']); 
    if v:
        top,n=v.most_common(1)[0]; sh=n/sum(v.values())
        if sh>=0.8 and top in (c,r['second']): r['district']=top;r['basis']='DERIVED';r['note']=f'close colors {c}/{r["second"]}; resolved by district area majority ({sh:.0%})';continue
    r['district']=c;r['basis']='PERSON CHECK';r['note']=f'close colors {c}/{r["second"]}; area majority not decisive'
# amendment chain
def norm(k): return re.sub(r'^(\d+)\.0(\d)',r'\1.\2',k)
AM=[('L.L. 2-2006','R-1C','R-6',['33.37-1-1','33.37-1-2','33.37-1-3']),
('L.L. 8-2009','R-4','R-1C',['32.12-9-1','32.12-9-2','32.12-9-3']+[f'32.12-9-4./{i}' for i in range(1,7)]+['32.12-9-5','32.12-9-6','32.12-9-7','32.12-9-16']),
('L.L. 8-2009','R-3','R-1C',['32.12-9-9','32.12-9-10','32.12-9-11','32.12-9-12']),
('L.L. 15-2015','WF-2','WF-3',['32.8-8-2','32.8-8-3','32.8-8-4','32.8-5-7','32.8-5-9']),
('L.L. 15-2015','M-2A','M-2B',['42.7-1-1']+[f'32.20-1-{i}' for i in [1,2,3,4,5,6,7,8,9,10,11,12,14,15]]+['32.20-2-4','32.20-2-5','32.20-2-5.1','32.20-2-6','32.20-2-7']+[f'32.20-13-{i}' for i in range(1,7)]),
('L.L. 15-2015','PCD','WF-3',['32.16-17-1']),
('L.L. 5-2016','R-1B','PRD',['32.08-1-3','32.08-1-4']),('L.L. 5-2016','R-1B','R-1C',['32.08-9-3']),('L.L. 5-2016','R-1B','R-6',['32.08-1-7']),
('L.L. 4-2018','C-3','C-4',[f'23.14-1-{i}' for i in range(2,8)]),
('L.L. 5-2018','R-6','WF-2',['32.8-4-21']),
('L.L. 5-2019','R-4','R-6',['32.12-5-1','32.12-5-2','32.12-5-3','32.12-5-4']),
('L.L. 6-2019','R-1C','PRD',['32.8-9-1','32.8-9-3']),
('L.L. 3-2022','R-1C','C-2',[f'33.22-8-{i}' for i in [5]+list(range(13,27))]),('L.L. 3-2022','C-3','C-2',['33.22-7-8']),('L.L. 3-2022','M-2A','M-2B',['42.7-1-2'])]
log=[]
for law,fr,to,keys in AM:
    for k in keys:
        nk=norm(k); hits=[pk for pk in rows if pk==nk or pk.startswith(nk+'.') or pk.startswith(nk+'/')]
        if not hits: log.append((law,k,fr,to,'NOT IN COUNTY LAYER (merged or renumbered)')); continue
        for pk in hits:
            r=rows[pk]; was=r['district']
            r['district']=to; r['basis']='DERIVED'; r['amendment']=law
            r['note']=f'{law}: {fr} to {to}; sheet shows {was or "none"}'+('' if was in (fr,to) else ' (sheet differs from stated prior district)')
            log.append((law,k,fr,to,pk+(' (sheet '+was+')')))
r=rows.get('32.8-5-12')
if r: r['basis']='PERSON CHECK'; r['amendment']='L.L. 15-2015'; r['note']='L.L. 15-2015 rezones the portion south of the Annsville Preserve entrance WF-2 to WF-3; parcel split by that line not digitized'
for r in rows.values():
    if r['district'].startswith('WF') and r['basis']=='DERIVED': r['note']+='; WF subarea delineation rests on the 1990 Schedule C (pre-1998, no online instrument): depicted per 2009 sheet'
cols=['printkey','address','district','basis','amendment','sheet_class','second','margin','note']
with open('/home/claude/signal/bounty/snapshot/peekskill/parcels_derived.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,cols,extrasaction='ignore'); w.writeheader()
    for r in sorted(rows.values(),key=lambda r:r['printkey']): w.writerow({c:r.get(c,'') for c in cols})
json.dump(log,open('/home/claude/signal/bounty/snapshot/peekskill/derive/amendment_log.json','w'),indent=1)
print(collections.Counter(r['basis'] for r in rows.values()))
print(collections.Counter(r['district'] for r in rows.values() if r['basis']=='DERIVED').most_common())
for l in log: print(l)
