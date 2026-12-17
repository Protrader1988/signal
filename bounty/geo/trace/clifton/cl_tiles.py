import sys,csv,json,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, icp
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/clifton/parcels.csv')))
P=georef.load_parcels(R+'snapshot/clifton/layers/parcels_geometry.geojson', rows)
BP=icp.parcel_boundary_points([g for g,_ in P.values()],step=5.0); tree=cKDTree(BP)
L=np.load('/tmp/maps/c2_lotpts.npy').copy(); L[:,1]=-L[:,1]
M0=np.array(json.load(open('/tmp/maps/c2_M.json'))['M'])
lk=cKDTree(L); T=150; tiles={}
def med(src,M): return float(np.median(tree.query(np.hstack([src,np.ones((len(src),1))])@M)[0]))
xs=np.arange(0,2500,T); ys=np.arange(-3450,0,T)
for x0 in xs:
  for y0 in ys:
    idx=lk.query_ball_point([x0+T/2,y0+T/2],T*0.9)
    if len(idx)<300: continue
    src=L[idx]
    if len(src)>6000: src=src[np.random.default_rng(0).choice(len(src),6000,replace=False)]
    b=med(src,M0)
    M,m,f=icp.icp(src,tree,BP,M0.copy(),thresholds=(60,40,25,15,10,6),iters=6)
    s1,s2=np.hypot(*M[0]),np.hypot(*M[1]); ok= m<b and 8.0<s1<9.8 and 8.0<s2<9.8
    tiles[f'{int(x0)},{int(y0)}']={'M':(M if ok else M0).tolist(),'med':m if ok else b,'base':b}
    print(int(x0),int(y0),len(idx),round(b,1),round(m,1),ok)
json.dump({'T':T,'M0':M0.tolist(),'tiles':tiles},open('/tmp/maps/c2_tiles.json','w'))
