import sys,pickle,csv,numpy as np,fitz,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, icp
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/edgewater/parcels.csv')))
P=georef.load_parcels(R+'snapshot/edgewater/layers/parcels_geometry.geojson', rows)
BP=icp.parcel_boundary_points([g for g,_ in P.values()])
tree=cKDTree(BP)
(res,)=pickle.load(open('/tmp/maps/ew_georef.pkl','rb'))
doc=fitz.open(R+'inbox/edgewater-zoning-map-4-sheets.pdf')
EX=[(0,0,760,830),(1160,0,2600,420),(2000,1250,2600,1728),(0,1600,800,1728)]
for si,page in enumerate(doc):
    H=page.rect.height
    S=icp.map_stroke_points(page, EX); S[:,1]=H-S[:,1]
    M0=np.array(res[si]['M'])
    d0,_=tree.query(np.hstack([S,np.ones((len(S),1))])@M0)
    M,med,frac=icp.icp(S,tree,BP,M0)
    sx=np.hypot(M[0,0],M[0,1]); sy=np.hypot(M[1,0],M[1,1])
    print(f'sheet {si+1}: {len(S)} stroke pts; before median {np.median(d0):.1f} ft; after median {med:.1f} ft, {frac:.0%} within 6 ft; axis scales {sx:.3f}/{sy:.3f}')
    res[si]['M']=M.tolist(); res[si]['icp']=(med,frac)
pickle.dump((res,),open('/tmp/maps/ew_georef.pkl','wb'))
