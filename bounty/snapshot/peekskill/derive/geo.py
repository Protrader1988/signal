import numpy as np, json
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from pyproj import Transformer
from scipy.spatial import cKDTree
from numpy.fft import fft2, ifft2
im=np.asarray(Image.open('/tmp/pkw/pkr.png').convert('RGB')).astype(int)
H0,W0,_=im.shape
r,g,b=im[...,0],im[...,1],im[...,2]
lum=(r+g+b)/3; sat=im.max(2)-im.min(2)
dark=(lum<120)&(sat<70)
# mask legend (right block) and title (top-left)
yy,xx=np.mgrid[0:H0,0:W0]
mask=~((xx>0.72*W0)&(yy>0.38*H0)) & ~((xx<0.25*W0)&(yy<0.2*H0)) & ~((yy>0.9*H0))
dark&=mask
ys,xs=np.nonzero(dark); sel=np.random.default_rng(0).choice(len(xs),min(400000,len(xs)),replace=False)
P=np.c_[xs[sel],ys[sel]].astype(float)
F=json.load(open('bounty/snapshot/peekskill/layers/county_parcels.geojson'))['features']
tf=Transformer.from_crs(4326,2260,always_xy=True)
Q=[]
for f in F:
    gg=f['geometry']
    if not gg: continue
    rings=gg['coordinates'] if gg['type']=='Polygon' else [q for p in gg['coordinates'] for q in p]
    for ring in rings:
        ring=np.array(ring); X,Y=tf.transform(ring[:,0],ring[:,1]); pts=np.c_[X,Y]
        for a,c in zip(pts[:-1],pts[1:]):
            n=max(1,int(np.hypot(*(c-a))/5)); t=np.linspace(0,1,n,endpoint=False)[:,None]; Q.append(a+(c-a)*t)
Q=np.vstack(Q); print(len(P),len(Q))
np.save('/tmp/pkw/P.npy',P); np.save('/tmp/pkw/Q.npy',Q)
cell=30.0; qx0,qy0=Q.min(0); qx1,qy1=Q.max(0)
W=int((qx1-qx0)/cell)+800; H=int((qy1-qy0)/cell)+800
def raster(pts,ox,oy):
    gr=np.zeros((H,W)); ix=((pts[:,0]-ox)/cell).astype(int); iy=((pts[:,1]-oy)/cell).astype(int)
    ok=(ix>=0)&(ix<W)&(iy>=0)&(iy<H); np.add.at(gr,(iy[ok],ix[ok]),1); return np.minimum(gr,2)
ox,oy=qx0-400*cell,qy0-400*cell
FQ=fft2(raster(Q,ox,oy)); res=[]
for ang in np.radians(np.arange(-3,3.01,0.5)):
  ca,sa=np.cos(ang),np.sin(ang)
  for s in np.arange(1.0,4.0,0.05):
    T=np.c_[s*(ca*P[:,0]-sa*P[:,1]), -s*(sa*P[:,0]+ca*P[:,1])]; T=T-T.min(0)+[qx0,qy0]
    cc=np.real(ifft2(FQ*np.conj(fft2(raster(T,ox,oy))))); k=np.unravel_index(cc.argmax(),cc.shape)
    res.append((cc[k]/len(P),s,np.degrees(ang),k))
res.sort(key=lambda x:-x[0]); print(res[:5])
v,s,angd,(ky,kx)=res[0]; ang=np.radians(angd); ca,sa=np.cos(ang),np.sin(ang)
dy=ky if ky<H/2 else ky-H; dx=kx if kx<W/2 else kx-W
T=np.c_[s*(ca*P[:,0]-sa*P[:,1]), -s*(sa*P[:,0]+ca*P[:,1])]; off=-T.min(0)+[qx0,qy0]+[dx*cell,dy*cell]
A=np.array([[s*ca,-s*sa,off[0]],[-s*sa,-s*ca,off[1]]])
tree=cKDTree(Q); ap=lambda A,P: P@A[:,:2].T+A[:,2]
for thr in [60,30,15,8,5,4]:
    d,i=tree.query(ap(A,P)); m=d<thr
    sol,_,_,_=np.linalg.lstsq(np.c_[P[m],np.ones(m.sum())],Q[i[m]],rcond=None); A=sol.T
    print(thr,m.sum(),round(float(np.median(d[m])),2))
np.save('/tmp/pkw/affine.npy',A); print(A)
