import json,csv,numpy as np,cv2,warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape
from shapely.ops import transform
from pyproj import Transformer
R='/home/claude/signal/bounty/'
tr=Transformer.from_crs(4326,2263,always_xy=True).transform
G={}
for f in json.load(open(R+'snapshot/yonkers-geom/layers/parcels_geometry.geojson'))['features']:
    try: G[f['properties']['printkey']]=transform(tr,shape(f['geometry']))
    except Exception: pass
F=json.load(open('/tmp/maps/ykb_fit.json'))
M=cv2.getRotationMatrix2D((0,0),F['a'],F['s']); A=M[:,:2]; Ai=np.linalg.inv(A)
def w2m(c):
    u=(c[:,0]-F['x0'])/F['res']+F['loc'][0]; v=(F['y1']-c[:,1])/F['res']+F['loc'][1]
    return np.stack([u,v],1)@Ai.T
P={p['printkey']:p for p in csv.DictReader(open(R+'snapshot/yonkers/parcels.csv'))}
S=json.load(open('/tmp/yk_sched.json')); dist={k:p['district'] for k,p in P.items()}
for pn,k,cur,new in S: dist[k]=new
img=cv2.imread('/tmp/maps/ykb_new.png'); o=img.copy()
for k,g in G.items():
    if dist.get(k) not in ('D-MX','UR-HD','L-MX'): continue
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        q=w2m(np.array(p.exterior.coords)); cv2.polylines(o,[np.round(q).astype(np.int32)],True,(0,120,0) if dist[k]!='L-MX' else (255,0,0),1)
cv2.imwrite('/tmp/maps/ykb_ov.png',o)
cv2.imwrite('/tmp/maps/ykb_ov1.png',o[550:1150,350:1000]); cv2.imwrite('/tmp/maps/ykb_ov2.png',o[850:1500,150:800])
# ---- per-parcel Map B height (amended Map B, TMP-0811 Exhibit B) ----
LEG={100:(20,231,245),120:(30,170,223),150:(34,33,191),200:(123,126,201),250:(216,174,148),300:(83,26,121)}
keys=list(LEG); C=np.array([LEG[k] for k in keys],float)
px=img.reshape(-1,3).astype(float)
d=((px[:,None,:]-C[None])**2).sum(2)**.5
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).reshape(-1,3)
line=(hsv[:,2]<200)&(hsv[:,1]<45)            # gray linework, labels, street casing: not read
cls=np.where(d.min(1)<55, np.array(keys)[d.argmin(1)], 66); cls[line & (d.min(1)>=55)]=-1; cls=cls.reshape(img.shape[:2])
from shapely.geometry import Point
from shapely.prepared import prep
from collections import Counter
out=[]
for k,g in G.items():
    if dist.get(k) not in ('D-MX','UR-HD'): continue
    g2=g.buffer(-6) if g.buffer(-6).area>0 else g
    b=g2.bounds; step=max(4.0,min(20.0,(g2.area**.5)/10))
    X,Y=np.meshgrid(np.arange(b[0]+step/2,b[2],step),np.arange(b[1]+step/2,b[3],step))
    pts=np.stack([X.ravel(),Y.ravel()],1); pg=prep(g2)
    pts=pts[[pg.contains(Point(q)) for q in pts]] if len(pts) else pts
    if len(pts)==0: pts=np.array([g.representative_point().coords[0]])
    q=np.round(w2m(pts)).astype(int); ok=(q[:,0]>=0)&(q[:,0]<img.shape[1])&(q[:,1]>=0)&(q[:,1]<img.shape[0]); q=q[ok]
    if len(q)==0: out.append((k,66,0,'off map')); continue
    v=cls[q[:,1],q[:,0]]; v=v[v>=0]
    if len(v)==0: out.append((k,66,0,'linework only')); continue
    c=Counter(v.tolist()); top,n=c.most_common(1)[0]; sh=n/len(v); q=v
    h=top if sh>=0.8 else 66
    out.append((k,h,round(sh,3),';'.join(f'{a}:{b/len(q):.2f}' for a,b in c.most_common(3))))
with open(R+'snapshot/yonkers/mapb_heights_tmp0811.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['printkey','mapb_ft','share','mix'])
    w.writerows(out)
print(Counter(o[1] for o in out))
