"""Trace Map G (Yonkers L-MX Heights District Map, 43 Attachment 19) onto the L-MX parcels: fit by cross-correlation of the
colored height areas to the union of L-MX parcel shapes (EPSG:2263 ft), then read each parcel's height area shares."""
import json,csv,sys,numpy as np,cv2,shapely
from shapely.geometry import shape
from pyproj import Transformer
R='/home/claude/signal/bounty/'
tf=Transformer.from_crs(4326,2263,always_xy=True)
G={}
for f in json.load(open(R+'snapshot/yonkers-geom/layers/parcels_geometry.geojson'))['features']:
    k=f['properties']['printkey']
    try: g=shapely.transform(shape(f['geometry']),lambda c: np.column_stack(tf.transform(c[:,0],c[:,1])))
    except Exception: continue
    if k not in G or g.area>G[k].area: G[k]=g
E=[r for r in csv.DictReader(open(R+'data/yonkers_envelope.csv')) if r['district']=='L-MX']
sel=[r['printkey'] for r in E if r['printkey'] in G]; print('L-MX parcels',len(E),'with shape',len(sel))
img=cv2.imread('/tmp/maps/ykg300-1.png').astype(int)
C={'90':(95,146,216),'55':(138,205,252),'35':(150,244,247)}
cls=np.zeros(img.shape[:2],np.uint8)
for v,(code,c) in enumerate(C.items(),1): cls[np.linalg.norm(img-np.array(c),axis=2)<35]=v
cls[2350:,1440:]=0; cls[:690,:]=0   # legend, title
# scale bar: black run on the bar row
bar=(np.linalg.norm(img-np.array([7,7,4]),axis=2)<30)
rows=[y for y in range(2560,2700) if bar[y,1440:2100].sum()>300]
y=rows[len(rows)//2]; xs=np.where(bar[y,1440:2100])[0]+1440
ftpx=800.0/(xs.max()-xs.min()); print('bar row',y,'px',xs.min(),xs.max(),'ft/px',round(ftpx,3))
mask=(cls>0).astype(np.float32)
b=shapely.unary_union([G[k] for k in sel]).bounds
best=None
for s in np.arange(ftpx*0.95,ftpx*1.25,ftpx*0.01):
  for a in np.arange(-3,3.01,0.5):
    pad=400; x0,y0=b[0]-pad,b[3]+pad; W=int((b[2]-b[0]+2*pad)/s); H=int((b[3]-b[1]+2*pad)/s)
    wm=np.zeros((H,W),np.float32)
    for k in sel:
        g=G[k]
        for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
            c=np.array(p.exterior.coords); q=np.stack([(c[:,0]-x0)/s,(y0-c[:,1])/s],1)
            cv2.fillPoly(wm,[np.round(q).astype(np.int32)],1.0)
    M=cv2.getRotationMatrix2D((W/2,H/2),a,1.0); wr=cv2.warpAffine(wm,M,(W,H))
    r=cv2.matchTemplate(mask,wr,cv2.TM_CCORR_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
    if best is None or mx>best[0]: best=(mx,s,a,loc,x0,y0,W,H)
mx,s,a,loc,x0,y0,W,H=best; print('fit score',round(mx,3),'ft/px',round(s,3),'rot',a,'loc',loc)
json.dump(dict(score=mx,s=s,a=a,loc=loc,x0=x0,y0=y0,W=W,H=H),open('/tmp/maps/ykg_fit.json','w'))
# read shares: map each parcel into map pixels
M=cv2.getRotationMatrix2D((W/2,H/2),a,1.0)
out=[]
for k in sel:
    g=G[k]; pm=np.zeros(cls.shape,np.uint8)
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(p.exterior.coords); q=np.stack([(c[:,0]-x0)/s,(y0-c[:,1])/s,np.ones(len(c))],1)
        q=(M@q.T).T+np.array(loc)
        cv2.fillPoly(pm,[np.round(q).astype(np.int32)],1)
    n=pm.sum(); v=cls[pm==1]; col=float((v>0).sum())   # shares among colored pixels: label text and boundary lines are uncolored
    sh={code:float((v==i).sum())/col if col else 0 for i,code in enumerate(C,1)}
    top=max(C,key=lambda c: sh[c]); low=min([c for c in C if sh[c]>=0.05] or [top],key=int)
    out.append(dict(printkey=k,mapg_ft=top if sh[top]>=0.8 else '',lowest_ft=low,share=round(sh[top],3),colored=round(col/n,3) if n else 0,mix=';'.join(f"{c}:{sh[c]:.2f}" for c in C if sh[c]>=0.02)))
w=csv.DictWriter(open(R+'snapshot/yonkers/mapg_heights.csv','w',newline=''),list(out[0].keys())); w.writeheader(); w.writerows(out)
from collections import Counter
print(Counter(o['mapg_ft'] or 'mixed' for o in out), Counter(o['lowest_ft'] for o in out))
ov=cv2.imread('/tmp/maps/ykg300-1.png')
for k in sel:
    g=G[k]
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(p.exterior.coords); q=np.stack([(c[:,0]-x0)/s,(y0-c[:,1])/s,np.ones(len(c))],1); q=(M@q.T).T+np.array(loc)
        cv2.polylines(ov,[np.round(q).astype(np.int32)],True,(0,0,255),2)
cv2.imwrite('/tmp/maps/ykg_overlay.png',ov[900:2000,900:2000])
