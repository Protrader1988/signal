import sys,csv,json,numpy as np,cv2,hashlib,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, fl_xf
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
P=georef.load_parcels(R+'snapshot/fort-lee/layers/parcels_geometry.geojson', rows)
A=json.load(open('/tmp/maps/fl_assign.json'))
img=cv2.imread('/tmp/maps/fl_raw.png'); big=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
txt=[]
for k,(pk,(g,r)) in enumerate(P.items()):
    d,sh,mix,n=A[pk]
    ok=d and sh>=0.8
    col=tuple(int(c) for c in hashlib.md5(d.encode()).digest()[:3]) if ok else (0,0,255)
    col=(col[0]//2+40,col[1]//2+40,col[2]//2+40) if ok else col
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        c=np.array(p.exterior.coords); q=fl_xf.w2p(c,anchor=np.array(g.representative_point().coords[0]))*2
        cv2.polylines(big,[np.round(q).astype(np.int32)],True,col,1,cv2.LINE_AA)
    if ok and g.area>3000:
        c=fl_xf.w2p(np.array([g.representative_point().coords[0]]))[0]*2; txt.append((d,c))
for i,(d,c) in enumerate(txt):
    if i%3==0: cv2.putText(big,d,(int(c[0])-12,int(c[1])+4),0,0.38,(200,0,0),1,cv2.LINE_AA)
cv2.imwrite('/tmp/maps/viz.png',big)
for k,(x,y) in enumerate([(0,700),(450,350),(1000,350),(1000,800),(1550,100),(1550,600),(1150,950)]):
    cv2.imwrite(f'/tmp/maps/viz{k}.png',big[y*2:y*2+700,x*2:x*2+1000])
