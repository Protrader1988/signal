import numpy as np, fitz
from scipy.spatial import cKDTree
def map_stroke_points(page, excl, step=3.0, max_w=1.5):
    pts=[]
    for d in page.get_drawings():
        if d.get('color') is None or d.get('fill') is not None: continue
        c=d['color']
        if c is None or max(c)>0.25: continue           # dark strokes only
        if (d.get('width') or 0)>max_w: continue
        for it in d['items']:
            if it[0]!='l': continue
            a,b=it[1],it[2]; L=((a.x-b.x)**2+(a.y-b.y)**2)**.5
            n=max(1,int(L/step))
            for k in range(n+1):
                x=a.x+(b.x-a.x)*k/n; y=a.y+(b.y-a.y)*k/n
                if not any(e[0]<=x<=e[2] and e[1]<=y<=e[3] for e in excl): pts.append((x,y))
    return np.array(pts)
def parcel_boundary_points(geoms, step=4.0):
    pts=[]
    for g in geoms:
        for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
            for ring in [p.exterior]+list(p.interiors):
                L=ring.length; n=max(2,int(L/step))
                for k in range(n): q=ring.interpolate(k*L/n); pts.append((q.x,q.y))
    return np.array(pts)
def fit_affine(src,dst):
    A=np.hstack([src,np.ones((len(src),1))]); M,*_=np.linalg.lstsq(A,dst,rcond=None); return M
def icp(src, tree, dstpts, M, thresholds=(120,80,50,30,20,12,8), iters=8, affine=True):
    for th in thresholds:
        for _ in range(iters):
            P=np.hstack([src,np.ones((len(src),1))])@M
            d,i=tree.query(P, distance_upper_bound=th)
            ok=np.isfinite(d)
            if ok.sum()<50: break
            M=fit_affine(src[ok], dstpts[i[ok]])
    P=np.hstack([src,np.ones((len(src),1))])@M
    d,_=tree.query(P); 
    return M, float(np.median(d)), float(np.mean(d<6))
