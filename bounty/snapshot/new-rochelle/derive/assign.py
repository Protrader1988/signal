import pickle,json,numpy as np,collections,re
from pyproj import Transformer
from shapely.geometry import shape, Polygon
from shapely.ops import transform as stf
from shapely.strtree import STRtree
polys,labs,groups=pickle.load(open('/tmp/nrw/pdf.pkl','rb'))
A=np.load('/tmp/nrw/affine.npy')
def topl(p): 
    c=np.array(p.exterior.coords)@A[:,:2].T+A[:,2]
    holes=[np.array(h.coords)@A[:,:2].T+A[:,2] for h in p.interiors]
    return Polygon(c,holes)
faces=[topl(p) for p in polys]
BASE=set("R1-20 R1-15 R1-10A R1-10 R1-HIST R1-WF-10 R1-CH R1-7.5 R2-7.0 R-URTH RMF-0.4 RMF-0.5 RMF-0.7 RMF-1.0 RMF-1.3 RMF-2.0 RMF-SC-4.0 H DMU DMUR ROS WR PWD-3 PWD-5 PWD-8 MUFE NA NB-H C-1M NB NB-2.0 DB LSR LSR-1 LI LI-H I CR-1 PUD-AH PWDE-5".split())
from shapely.geometry import Point
tr=STRtree(polys); flab=collections.defaultdict(list)
for t,x,y in labs:
    for j in tr.query(Point(x,y)):
        if polys[j].contains(Point(x,y)): flab[j].append(t)
fcode={}
for j in range(len(faces)):
    b=sorted(set(x for x in flab.get(j,[]) if x in BASE))
    fcode[j]= b[0] if len(b)==1 else ('CONFLICT:'+'/'.join(b) if b else None)
tf=Transformer.from_crs(4326,2260,always_xy=True)
F=json.load(open('bounty/snapshot/new-rochelle/layers/county_parcels.geojson'))['features']
ftree=STRtree(faces)
rows=[]; c=collections.Counter()
for f in F:
    if not f['geometry']: continue
    g=stf(lambda x,y,z=None: tf.transform(x,y), shape(f['geometry'])).buffer(0)
    if g.area<=0: continue
    gi=g.buffer(-10)
    g=gi if (not gi.is_empty and gi.area>0.2*g.area) else g
    share=collections.Counter()
    for j in ftree.query(g):
        a=faces[j].intersection(g).area
        if a>0: share[fcode[j]]+=a
    tot=g.area; lab={k:v for k,v in share.items() if k}; lt=sum(lab.values())
    best,ba=(max(lab.items(),key=lambda kv:kv[1]) if lab else (None,0))
    cov=lt/tot; frac=(ba/lt if lt else 0)
    if best is None or str(best).startswith('CONFLICT') or frac<0.95 or cov<0.60:
        status='PERSON CHECK'; why=('no labeled face' if best is None else (best if str(best).startswith('CONFLICT') else f'purity {frac:.0%} coverage {cov:.0%}'))
    else: status='DERIVED'; why=f'purity {frac:.0%} coverage {cov:.0%}'
    p=f['properties']; rows.append(dict(printkey=p.get('PRINTKEY'),address=p.get('PROPADDRESS'),district=(best if status=='DERIVED' else ''),candidate=best or '',share=round(frac,3),status=status,why=why))
    c[(status, ('conflict' if why.startswith('CONFLICT') else why.split(' ')[0]) if status=='PERSON CHECK' else '')]+=1
pickle.dump((rows,fcode,faces),open('/tmp/nrw/assign.pkl','wb'))
print(len(rows)); print(c.most_common(12))
print(collections.Counter(r['district'] for r in rows if r['status']=='DERIVED').most_common(45))
