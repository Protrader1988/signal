import sys,csv,json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, fl_xf
from shapely.ops import unary_union
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
P=georef.load_parcels(R+'snapshot/fort-lee/layers/parcels_geometry.geojson', rows)
img=cv2.imread('/tmp/maps/fl_raw.png'); H,W=img.shape[:2]
b,g,r=[img[:,:,k].astype(int) for k in range(3)]
redish=((r>140)&(g<140)&(b<140)).astype(np.uint8)
yellow=((r>200)&(g>150)&(b<90)).astype(np.uint8)
wall=cv2.dilate(np.maximum(redish,yellow),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)),iterations=2)
# town mask from parcels (each parcel drawn in its own tile transform)
town=np.zeros((H,W),np.uint8)
for g_,_ in P.values():
    for p in (g_.geoms if g_.geom_type=='MultiPolygon' else [g_]):
        c=np.array(p.exterior.coords); q=fl_xf.w2p(c, anchor=np.array(p.representative_point().coords[0]))
        cv2.fillPoly(town,[np.round(q).astype(np.int32)],1)
town=cv2.morphologyEx(town,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
np.save('/tmp/maps/fl_town.npy',town)
_n,_cc=cv2.connectedComponents((1-wall).astype(np.uint8),connectivity=4)
_out=np.isin(_cc,[_cc[1600,30],_cc[30,1200],_cc[1640,1200]]) & (_cc>0)
print('outside comp ids',_cc[1600,30],_cc[30,1200],_cc[1640,1200],'town px removed',int((_out&(town>0)).sum()))
np.save('/tmp/maps/fl_outside.npy',_out)
town=(town>0)&(~_out); town=town.astype(np.uint8)
MW=json.load(open('fl_walls.json'))
for (x1,y1,x2,y2) in MW: cv2.line(wall,(x1,y1),(x2,y2),1,3)
free=((1-wall)&town).astype(np.uint8)
n,lab,st,cen=cv2.connectedComponentsWithStats(free,4)
np.save('/tmp/maps/fl_lab2.npy',lab); json.dump({'stats':st.tolist(),'cen':cen.tolist()},open('/tmp/maps/fl_seg2.json','w'))
print('regions',n)
