"""Fine registration of the Danbury Official Zoning Map (July 2026) on the parcel linework around the MU-TOD corridor:
scale near the printed bar (1 inch = 1,000 ft, 10 ft/px at 100 dpi), rotation and translation by cross-correlating the map's
parcel lines with the CT parcel boundaries drawn at the same scale."""
import json,csv,numpy as np,cv2,shapely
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
RU=json.load(open(R+'rules/expansion/towns/danbury_rules.json'))
mu=[k for k,d in RU['parcel_districts'].items() if d=='MU-TOD' and k in G]
bb=np.array([G[k].bounds for k in mu]); X0,Y0,X1,Y1=bb[:,0].min()-800,bb[:,1].min()-800,bb[:,2].max()+800,bb[:,3].max()+800
near=[k for k,g in G.items() if g.bounds[2]>X0 and g.bounds[0]<X1 and g.bounds[3]>Y0 and g.bounds[1]<Y1]
img=cv2.imread('/tmp/maps/dbz100.png')
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.int16)
# parcel lines on the map: thin dark-grey strokes darker than the district fills around them
blur=cv2.blur(gray,(7,7)); lines=((blur-gray)>25).astype(np.float32)
mu_mask=(np.abs(img.astype(np.int16)-np.array((230,169,0))).sum(2)<30)
ys,xs=np.where(mu_mask); cx,cy=xs.mean(),ys.mean()
best=None
for s in np.arange(9.7,10.31,0.05):
  for a in np.arange(-3,3.01,0.25):
    W=int((X1-X0)/s); H=int((Y1-Y0)/s)
    t=np.zeros((H,W),np.float32)
    for k in near:
        g=G[k]
        for pp in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
            c=np.array(pp.exterior.coords); q=np.stack([(c[:,0]-X0)/s,(Y1-c[:,1])/s],1); cv2.polylines(t,[np.round(q).astype(np.int32)],True,1.0,1)
    t=cv2.GaussianBlur(t,(5,5),0)
    M=cv2.getRotationMatrix2D((W/2,H/2),a,1.0); tr=cv2.warpAffine(t,M,(W,H))
    sx0,sy0=int(max(0,cx-W/2-500)),int(max(0,cy-H/2-500))
    area=cv2.GaussianBlur(lines[sy0:sy0+H+1000,sx0:sx0+W+1000],(5,5),0)
    if area.shape[0]<=H or area.shape[1]<=W: continue
    r=cv2.matchTemplate(area,tr,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
    if best is None or mx>best[0]: best=(mx,s,a,(loc[0]+sx0,loc[1]+sy0),W,H)
mx,s,a,loc,W,H=best; print('fit',round(mx,3),'ft/px',round(s,3),'rot',a,'loc',loc)
json.dump(dict(score=mx,s=s,a=a,loc=list(loc),x0=X0,y0=Y1,W=W,H=H),open('/tmp/maps/db_fit.json','w'))
