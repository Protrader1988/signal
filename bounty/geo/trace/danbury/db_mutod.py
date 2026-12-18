"""Reconcile Danbury MU-TOD parcels against the Official Zoning Map (July 2026 revision).
Georeference: fit the map's D-TOD colour (an existing district, independent of the MU-TOD list) to the parcels the CT CAMA layer
zones D-TOD, by cross-correlation over scale and rotation; then read the MU-TOD colour share on every parcel."""
import json,csv,re,numpy as np,cv2,shapely
from shapely.geometry import shape
from pyproj import Transformer
R='/home/claude/signal/bounty/'
tf=Transformer.from_crs(4326,2234,always_xy=True)
G={}
for f in json.load(open(R+'snapshot/danbury/layers/parcels_geometry.geojson'))['features']:
    k=f['properties']['printkey']
    try: g=shapely.transform(shape(f['geometry']),lambda c: np.column_stack(tf.transform(c[:,0],c[:,1])))
    except Exception: continue
    if k not in G or g.area>G[k].area: G[k]=g
P={p['printkey']:p for p in csv.DictReader(open(R+'snapshot/danbury/parcels.csv'))}
RU=json.load(open(R+'rules/expansion/towns/danbury_rules.json'))
mu=[k for k,d in RU['parcel_districts'].items() if d=='MU-TOD']
img=cv2.imread('/tmp/maps/dbz100.png').astype(np.int16)
def cm(c,t=30): return (np.abs(img-np.array(c)).sum(2)<t).astype(np.uint8)
M_mu=cm((230,169,0)); M_dt=cm((255,178,115))
for m in (M_mu,M_dt): m[int(4000*100/72):,:]=0; m[:int(440*100/72),:]=0   # title band and change tables
M_mu=cv2.morphologyEx(M_mu,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); M_dt=cv2.morphologyEx(M_dt,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
dt=[k for k,p in P.items() if (p.get('Zone') or '').replace('-','')=='DTOD' and k in G]
print('D-TOD parcels',len(dt),'map D-TOD px',M_dt.sum(),'MU-TOD px',M_mu.sum())
bb=np.array([G[k].bounds for k in dt]); b=(bb[:,0].min(),bb[:,1].min(),bb[:,2].max(),bb[:,3].max())
import os
if os.path.exists('/tmp/maps/db_fit.json'):
    F=json.load(open('/tmp/maps/db_fit.json')); mx,s,a,loc,x0,y0,W,H=F['score'],F['s'],F['a'],tuple(F['loc']),F['x0'],F['y0'],F['W'],F['H']
else:
    mx,s,a,loc=0.667,10.25,-1.0,(2337,2631); pad=300; x0,y0=b[0]-pad,b[3]+pad; W=int((b[2]-b[0]+2*pad)/s); H=int((b[3]-b[1]+2*pad)/s)
print('fit',mx,s,a,loc)
Mr=cv2.getRotationMatrix2D((W/2,H/2),a,1.0)
def topix(g):
    out=[]
    for pp in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(pp.exterior.coords); q=np.stack([(c[:,0]-x0)/s,(y0-c[:,1])/s,np.ones(len(c))],1); out.append(np.round((Mr@q.T).T+np.array(loc)).astype(np.int32))
    return out
# district fill colours: the map's most frequent solid colours (white, MU-TOD and grey linework aside); a lot's share is MU-TOD fill over all district fill,
# so lot lines, labels and their halos (which are not district colours) do not count either way
from collections import Counter as _C
_small=img[::4,::4].reshape(-1,3); _top=[np.array(c) for c,n in _C(map(tuple,_small)).most_common(60)]
_dist=[c for c in _top if np.abs(c-np.array((255,255,255))).sum()>15 and np.abs(c-np.array((230,169,0))).sum()>30 and not (abs(int(c[0])-int(c[1]))<12 and abs(int(c[1])-int(c[2]))<12)]
OTHER=np.zeros(img.shape[:2],np.uint8)
for c in _dist: OTHER|=(np.abs(img-c).sum(2)<12).astype(np.uint8)
FILL=((OTHER==1)|(M_mu==1)).astype(np.uint8)
print('district colours used',len(_dist))   # non-white = some district fill or linework
rows=[]
for k in set(mu)|{k for k in G if k not in mu}:
    if k not in mu and not k.startswith(('G','H','F','I')): continue
    g=G.get(k)
    if g is None: rows.append(dict(printkey=k,listed='Y' if k in mu else 'N',mutod_share='',note='no shape')); continue
    qs=topix(g); allq=np.vstack(qs); x1,y1=allq.min(0); x2,y2=allq.max(0)+1
    x1,y1=max(x1,0),max(y1,0); x2,y2=min(x2,M_mu.shape[1]),min(y2,M_mu.shape[0])
    if x2<=x1 or y2<=y1: rows.append(dict(printkey=k,listed='Y' if k in mu else 'N',mutod_share='',note='off map')); continue
    pm=np.zeros((y2-y1,x2-x1),np.uint8)
    for q in qs: cv2.fillPoly(pm,[q-np.array([x1,y1])],1)
    n=int(pm.sum())
    if n==0: n=1; pm[:]=1   # a lot smaller than one map pixel: read its bounding pixel
    er=cv2.erode(pm,np.ones((3,3),np.uint8)) if pm.sum()>20 else pm      # one map pixel in from the drawn lot line
    fillpx=(FILL[y1:y2,x1:x2]==1)&(er==1)                                  # district fill only: lot lines, street labels and white are not counted
    den=int(fillpx.sum())
    sh=float(M_mu[y1:y2,x1:x2][fillpx].sum())/den if den else float(M_mu[y1:y2,x1:x2][pm==1].sum())/int(pm.sum())
    if k in mu or sh>=0.5: rows.append(dict(printkey=k,listed='Y' if k in mu else 'N',mutod_share=round(sh,3),note=''))
w=csv.DictWriter(open(R+'snapshot/danbury/mutod_official_map.csv','w',newline=''),['printkey','listed','mutod_share','note']); w.writeheader(); w.writerows(sorted(rows,key=lambda r:(r['listed'],r['printkey'])))
ov=cv2.imread('/tmp/maps/dbz100.png')
for k in mu:
    if k in G:
        for q in topix(G[k]): cv2.polylines(ov,[q],True,(0,0,255),1)
ys,xs=np.where(M_mu>0); cv2.imwrite('/tmp/maps/db_overlay.png',ov[max(0,ys.min()-60):ys.max()+60,max(0,xs.min()-60):xs.max()+60])
json.dump(dict(score=mx,s=s,a=a,loc=loc,x0=x0,y0=y0,W=W,H=H),open('/tmp/maps/db_fit.json','w'))
