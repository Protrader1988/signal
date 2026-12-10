import numpy as np, sys
from scipy.spatial import cKDTree
from numpy.fft import fft2, ifft2
P=np.load('/tmp/nrw/P.npy'); Q=np.load('/tmp/nrw/Q.npy')
cell=40.0; qx0,qy0=Q.min(0); qx1,qy1=Q.max(0)
W=int((qx1-qx0)/cell)+600; H=int((qy1-qy0)/cell)+600
def raster(pts,ox,oy):
    g=np.zeros((H,W)); ix=((pts[:,0]-ox)/cell).astype(int); iy=((pts[:,1]-oy)/cell).astype(int)
    ok=(ix>=0)&(ix<W)&(iy>=0)&(iy<H); np.add.at(g,(iy[ok],ix[ok]),1); return np.minimum(g,3)
RQ=raster(Q,qx0-300*cell,qy0-300*cell); FQ=fft2(RQ)
res=[]
for s in np.arange(float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3])):
    T=np.c_[P[:,0]*s,-P[:,1]*s]; T=T-T.min(0)+[qx0,qy0]
    cc=np.real(ifft2(FQ*np.conj(fft2(raster(T,qx0-300*cell,qy0-300*cell)))))
    k=np.unravel_index(cc.argmax(),cc.shape); res.append((cc[k]/len(P),s,k))
res.sort(reverse=True); print(res[:5])
