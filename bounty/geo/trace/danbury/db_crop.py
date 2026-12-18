import json,sys,numpy as np,cv2,shapely
from shapely.geometry import shape
from pyproj import Transformer
R='/home/claude/signal/bounty/'
tf=Transformer.from_crs(4326,2234,always_xy=True)
keys=sys.argv[2].split(','); hi=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
G={}
for f in json.load(open(R+'snapshot/danbury/layers/parcels_geometry.geojson'))['features']:
    k=f['properties']['printkey']
    if k in keys or k in hi:
        g=shapely.transform(shape(f['geometry']),lambda c: np.column_stack(tf.transform(c[:,0],c[:,1])))
        if k not in G or g.area>G[k].area: G[k]=g
F=json.load(open('/tmp/maps/db_fit.json')); s,x0,y0,loc=F['s'],F['x0'],F['y0'],F['loc']
img=cv2.imread('/tmp/maps/dbz100.png'); pts=[]
for k,g in G.items():
    for pp in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(pp.exterior.coords); q=np.round(np.stack([(c[:,0]-x0)/s+loc[0],(y0-c[:,1])/s+loc[1]],1)).astype(np.int32)
        cv2.polylines(img,[q],True,(0,0,255) if k in keys else (0,160,0),1); pts.append(q)
a=np.vstack(pts); x1,y1=a.min(0)-60; x2,y2=a.max(0)+60
c=img[max(y1,0):y2,max(x1,0):x2]; c=cv2.resize(c,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST); cv2.imwrite(sys.argv[1],c)
