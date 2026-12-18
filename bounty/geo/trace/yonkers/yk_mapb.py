import json,csv,math,numpy as np,cv2,sys
from shapely.geometry import shape
from shapely.ops import transform
from pyproj import Transformer
R='/home/claude/signal/bounty/'
tr=Transformer.from_crs(4326,2263,always_xy=True).transform
G={}
for f in json.load(open(R+'snapshot/yonkers-geom/layers/parcels_geometry.geojson'))['features']:
    try: G[f['properties']['printkey']]=transform(tr,shape(f['geometry']))
    except Exception: pass
P={p['printkey']:p for p in csv.DictReader(open(R+'snapshot/yonkers/parcels.csv'))}
S=json.load(open('/tmp/yk_sched.json'))
dist={k:p['district'] for k,p in P.items()}
for pn,k,cur,new in S: dist[k]=new
sel=[k for k,d in dist.items() if d in ('D-MX','UR-HD') and k in G]
print('parcels in Map B districts',len(sel))
img=cv2.imread('/tmp/maps/ykb_new.png'); H,W=img.shape[:2]
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
col=((hsv[:,:,1]>60)&(hsv[:,:,2]>80)).astype(np.uint8)   # colored height districts (66 is pale; handled after fit)
col[:250,:]=0; col[1650:, 1100:]=0                        # title, legend
pale=((hsv[:,:,1]>18)&(hsv[:,:,1]<=60)&(hsv[:,:,0]>12)&(hsv[:,:,0]<40)&(hsv[:,:,2]>200)).astype(np.uint8)
mask=np.maximum(col,pale); mask[:250,:]=0; mask[1650:,1100:]=0
mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
cv2.imwrite('/tmp/maps/ykb_mask.png',mask*255)
# world raster of selected parcels at 10 ft/px
xs=[];ys=[]
for k in sel: b=G[k].bounds; xs+=[b[0],b[2]]; ys+=[b[1],b[3]]
x0,y0,x1,y1=min(xs),min(ys),max(xs),max(ys)
res=10.0; Ww,Hw=int((x1-x0)/res)+1,int((y1-y0)/res)+1
wm=np.zeros((Hw,Ww),np.uint8)
for k in sel:
    g=G[k]
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(p.exterior.coords); q=np.stack([(c[:,0]-x0)/res,(y1-c[:,1])/res],1)
        cv2.fillPoly(wm,[np.round(q).astype(np.int32)],1)
print('world raster',wm.shape,wm.sum())
# search: map px -> world px. scale s (world px per map px), rotation a; correlate
best=(0,None)
mk=mask.astype(np.float32)
for a in np.arange(-4,4.1,0.5):
  for s in np.arange(0.55,0.95,0.005):
    M=cv2.getRotationMatrix2D((0,0),a,s)
    # warp map mask into world-px frame of large canvas
    cw,ch=int(W*s*1.2)+Ww,int(H*s*1.2)+Hw
    wmap=cv2.warpAffine(mk,M,(int(W*s*1.3),int(H*s*1.3)))
    if wmap.shape[0]<Hw or wmap.shape[1]<Ww: continue
    r=cv2.matchTemplate(wmap,wm.astype(np.float32),cv2.TM_CCORR_NORMED)
    _,mx,_,loc=cv2.minMaxLoc(r)
    # normalize by union
    if mx>best[0]: best=(mx,(a,s,loc))
print(best)
a,s,loc=best[1]
json.dump({'a':a,'s':s,'loc':loc,'x0':x0,'y1':y1,'res':res},open('/tmp/maps/ykb_fit.json','w'))
