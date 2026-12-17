import numpy as np, math, fitz
from shapely.geometry import Point
from shapely import contains_xy
def render(page, dpi=150):
    pix=page.get_pixmap(dpi=dpi, alpha=False)
    img=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.h,pix.w,3)
    return img, dpi/72.0
def sample_points(g, target=160, min_step=4.0):
    minx,miny,maxx,maxy=g.bounds; A=g.area
    step=max(min_step, math.sqrt(A/target))
    xs=np.arange(minx+step/2,maxx,step); ys=np.arange(miny+step/2,maxy,step)
    X,Y=np.meshgrid(xs,ys); X=X.ravel(); Y=Y.ravel()
    m=contains_xy(g,X,Y)
    X,Y=X[m],Y[m]
    if len(X)==0:
        p=g.representative_point(); X=np.array([p.x]); Y=np.array([p.y])
    return X,Y
def inverse(M):
    A=np.array([[M[0][0],M[1][0]],[M[0][1],M[1][1]]]); t=np.array([M[2][0],M[2][1]])
    Ai=np.linalg.inv(A); return Ai,t
def to_page(Ai,t,H,X,Y):
    P=(np.stack([X,Y],1)-t)@Ai.T     # map coords with y flipped
    return P[:,0], H-P[:,1]
def classify_colors(rgb, palette, tol=0.06):
    """rgb: Nx3 uint8; palette: dict name->(r,g,b) floats 0..1. Returns list of names or None."""
    C=np.array(list(palette.values()))*255; names=list(palette)
    d=np.linalg.norm(rgb[:,None,:].astype(float)-C[None,:,:],axis=2)
    j=d.argmin(1); ok=d[np.arange(len(j)),j]<tol*255*1.732
    rf=rgb.astype(float); white=np.linalg.norm(rf-255,axis=1)<30; dark=rf.max(1)<60
    ok=ok&~white&~dark
    return [names[k] if o else None for k,o in zip(j,ok)]
