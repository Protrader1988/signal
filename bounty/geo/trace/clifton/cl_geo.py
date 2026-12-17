import sys,csv,json,math,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, icp
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/clifton/parcels.csv')))
P=georef.load_parcels(R+'snapshot/clifton/layers/parcels_geometry.geojson', rows)
print('parcels',len(P))
BP=icp.parcel_boundary_points([g for g,_ in P.values()],step=8.0); tree=cKDTree(BP)
L=np.load('/tmp/maps/c2_lotpts.npy'); L=L[:,[0,1]].copy(); L[:,1]=-L[:,1]   # y-up
rng=np.random.default_rng(0); sub=L[rng.choice(len(L),5000,replace=False)]
cB=BP.mean(0); rB=np.sqrt(((BP-cB)**2).sum(1).mean()); cS=L.mean(0); rS=np.sqrt(((L-cS)**2).sum(1).mean())
s0=rB/rS; print('s0',s0)
best=[]
for refl in (1,-1):
  for ang in np.arange(0,360,3):
    for sf in (0.85,0.92,1.0,1.08,1.16):
        s=s0*sf; a=math.radians(ang)
        Rm=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s
        Q=(sub*[1,refl]-cS*[1,refl])@Rm.T+cB
        d,_=tree.query(Q); best.append((np.median(d),ang,s,refl))
best.sort(); print(best[:5])
m,ang,s,refl=best[0]
a=math.radians(ang); Rm=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])*s
F=np.diag([1,refl]); A=Rm@F
M=np.vstack([A.T, cB-(cS@A.T)])
M,med,frac=icp.icp(sub,tree,BP,M,thresholds=(400,250,150,100,60,40,25,15,10),iters=6)
print('icp',med,frac)
full=L[rng.choice(len(L),40000,replace=False)]
M,med,frac=icp.icp(full,tree,BP,M,thresholds=(15,10,8),iters=6)
d,_=tree.query(np.hstack([full,np.ones((len(full),1))])@M)
print('full median',np.median(d),'p80',np.percentile(d,80),'scales',np.hypot(*M[0]),np.hypot(*M[1]))
json.dump({'M':M.tolist(),'note':'D-space pt (x, -y) -> EPSG:3424 ft'},open('/tmp/maps/c2_M.json','w'))
