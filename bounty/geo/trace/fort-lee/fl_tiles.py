import sys,csv,json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, icp
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
P=georef.load_parcels(R+'snapshot/fort-lee/layers/parcels_geometry.geojson', rows)
BP=icp.parcel_boundary_points([g for g,_ in P.values()], step=5.0); tree=cKDTree(BP)
img=cv2.imread('/tmp/maps/fl_raw.png'); b,g,r=[img[:,:,k].astype(int) for k in range(3)]
dark=(r<40)&(g<40)&(b<40); H,W=dark.shape
m=np.ones_like(dark); m[140:680,550:1080]=0; m[1290:,1520:]=0; m[1420:,1050:]=0; m[:60,:]=0; m[:,2440:]=0; m[0:260,1500:1900]=0
ys,xs=np.nonzero(dark&(m>0)); pts=np.stack([xs,H-ys],1).astype(float)
pkd=cKDTree(pts)
M0=np.array(json.load(open('/tmp/maps/fl_M2.json'))['M'])
T=200; tiles={}
def score(src,M):
    d,_=tree.query(np.hstack([src,np.ones((len(src),1))])@M); return float(np.median(d))
for ty in range(0,H,T):
  for tx in range(0,W,T):
    cx,cy=tx+T/2,H-(ty+T/2)
    idx=pkd.query_ball_point([cx,cy],T*1.1)
    if len(idx)<400: continue
    src=pts[idx]
    if len(src)>8000: src=src[np.random.default_rng(0).choice(len(src),8000,replace=False)]
    base=score(src,M0)
    M,med,frac=icp.icp(src,tree,BP,M0.copy(),thresholds=(120,80,50,30,20,12,8,5),iters=6)
    # sanity: scale near global
    s=np.hypot(*M[0]); s2=np.hypot(*M[1])
    ok = med<base and 5.6<s<7.2 and 5.6<s2<7.2
    tiles[f'{tx},{ty}']={'M':(M if ok else M0).tolist(),'med':med if ok else base,'base':base,'n':len(idx)}
    print(tx,ty,len(idx),round(base,1),round(med,1),ok)
json.dump({'T':T,'H':H,'tiles':tiles,'M0':M0.tolist()},open('/tmp/maps/fl_tiles.json','w'))
