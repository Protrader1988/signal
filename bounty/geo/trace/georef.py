import json, re, random, math, numpy as np, warnings; warnings.filterwarnings('ignore')
from shapely.geometry import shape, Point, Polygon
from shapely.ops import unary_union, transform as stransform
from shapely.strtree import STRtree
from pyproj import Transformer
T=Transformer.from_crs(4326,3424,always_xy=True)   # NJ State Plane, US ft
def load_parcels(geo_path, csv_rows):
    G=json.load(open(geo_path))['features']; rows={r['printkey']:r for r in csv_rows}
    out={}
    for f in G:
        pk=f['properties']['printkey']
        if pk not in rows or not f.get('geometry'): continue
        try: g=stransform(lambda x,y,z=None: T.transform(x,y), shape(f['geometry'])).buffer(0)
        except Exception: continue
        if g.is_empty: continue
        out[pk]=(g,rows[pk])
    return out
def fit_affine(src, dst):
    A=np.hstack([np.array(src), np.ones((len(src),1))]); B=np.array(dst)
    M,res,rk,sv=np.linalg.lstsq(A,B,rcond=None); return M   # 3x2
def apply(M, pts): pts=np.asarray(pts); return np.hstack([pts,np.ones((len(pts),1))])@M
def similarity_from_2(p1,p2,q1,q2):
    # map p (map coords with y flipped) -> q
    pa=complex(*p1); pb=complex(*p2); qa=complex(*q1); qb=complex(*q2)
    if pb==pa: return None
    s=(qb-qa)/(pb-pa); t=qa-s*pa
    M=np.array([[s.real, s.imag],[-s.imag, s.real],[t.real,t.imag]])
    return M
def ransac(labels, blocks, iters=40000, seed=1):
    """labels: list of (text,(x,y)) in map space with y already flipped; blocks: dict text->(geom, centroid)"""
    rnd=random.Random(seed); L=[l for l in labels if l[0] in blocks]
    best=(0,None)
    if len(L)<3: return best
    for _ in range(iters):
        a,b=rnd.sample(L,2)
        if a[0]==b[0]: continue
        M=similarity_from_2(a[1],b[1],blocks[a[0]][1],blocks[b[0]][1])
        if M is None: continue
        sc=abs(complex(M[0,0],M[0,1]))
        P=apply(M,[l[1] for l in L])
        inl=sum(1 for l,p in zip(L,P) if blocks[l[0]][0].buffer(30).contains(Point(p)))
        if inl>best[0]: best=(inl,M)
    return best

def ransac_fast(labels, blocks, scale_ft_per_unit, tol=0.12, iters=200000, seed=1):
    """Similarity RANSAC with a scale prior; inlier = transformed label within its block's circumscribed radius of the block centroid (fast), ties broken precisely."""
    import shapely
    rnd=random.Random(seed); L=[l for l in labels if l[0] in blocks]
    if len(L)<3: return (0,None,[])
    src=np.array([l[1] for l in L]); C=np.array([blocks[l[0]][1] for l in L])
    rad=np.array([max(40.0, math.sqrt(blocks[l[0]][0].area/math.pi)*1.15) for l in L])
    best=(0,None)
    n=len(L)
    for _ in range(iters):
        i,j=rnd.randrange(n),rnd.randrange(n)
        if i==j or L[i][0]==L[j][0]: continue
        M=similarity_from_2(src[i],src[j],C[i],C[j])
        if M is None: continue
        s=math.hypot(M[0,0],M[0,1])
        if abs(s/scale_ft_per_unit-1)>tol: continue
        P=np.hstack([src,np.ones((n,1))])@M
        sc=int(np.sum(np.hypot(*(P-C).T)<rad))
        if sc>best[0]: best=(sc,M)
    M=best[1]
    if M is None: return (0,None,[])
    P=np.hstack([src,np.ones((n,1))])@M
    inl=[k for k in range(n) if shapely.contains_xy(blocks[L[k][0]][0].buffer(25), P[k,0], P[k,1])]
    return (len(inl), M, [(src[k], L[k][0]) for k in inl])
