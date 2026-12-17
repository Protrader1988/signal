import numpy as np
from scipy.spatial import cKDTree
import icp
def lotline_agreement(page, EX, M, H, geoms):
    S=icp.map_stroke_points(page, EX); S[:,1]=H-S[:,1]
    Sp=np.hstack([S,np.ones((len(S),1))])@np.array(M)
    t=cKDTree(Sp)
    B=icp.parcel_boundary_points(geoms, step=10.0)
    d,_=t.query(B)
    return float(np.median(d)), float(np.percentile(d,80)), float(np.mean(d<10))
