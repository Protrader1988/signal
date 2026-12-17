import sys,csv,json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, icp
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
P=georef.load_parcels(R+'snapshot/fort-lee/layers/parcels_geometry.geojson', rows)
BP=icp.parcel_boundary_points([g for g,_ in P.values()], step=6.0); tree=cKDTree(BP)
img=cv2.imread('/tmp/maps/fl_raw.png'); b,g,r=[img[:,:,k].astype(int) for k in range(3)]
dark=(r<40)&(g<40)&(b<40); H,W=dark.shape
m=np.ones_like(dark); m[140:680,550:1080]=0; m[1290:,1520:]=0; m[1420:,1050:]=0; m[:60,:]=0; m[:,2440:]=0
m[0:260,1500:1900]=0  # north arrow
ys,xs=np.nonzero(dark&(m>0)); pts=np.stack([xs,H-ys],1).astype(float)
M=np.array(json.load(open('/tmp/maps/fl_M0.json'))['M'])
rng=np.random.default_rng(0)
sub=pts[rng.choice(len(pts),12000,replace=False)]
M,med,frac=icp.icp(sub,tree,BP,M,thresholds=(150,100,70,50,35,25,18,12,8))
print('ICP',med,frac)
full=pts[rng.choice(len(pts),min(60000,len(pts)),replace=False)]
M,med,frac=icp.icp(full,tree,BP,M,thresholds=(15,10,8,6),iters=6)
d,_=tree.query(np.hstack([full,np.ones((len(full),1))])@M)
print('full median',np.median(d),'p80',np.percentile(d,80),'within6',(d<6).mean(),'scales',np.hypot(*M[0]),np.hypot(*M[1]))
json.dump({'M':M.tolist(),'H':H},open('/tmp/maps/fl_M2.json','w'))
