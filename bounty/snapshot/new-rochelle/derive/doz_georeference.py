import numpy as np, pickle
from PIL import Image
from scipy.spatial import cKDTree
S=pickle.load(open('streets.pkl','rb'))
def z2j(X,Y): pt=np.array([(600+X)*72/300,(700+Y)*72/300]); return (pt-[122.27,110.90])*[944/453.02,1292/620.06]
L={'BROOK ST':(645,375),'GUION PL':(715,895),'MORRIS ST':(845,640),'ROCHELLE PL':(890,715),'BEAUFORT PL':(985,250),'MAY ST':(960,900),'PRINCE ST':(500,790),'DEWITT PL':(350,560),'WINYAH TER':(220,770),'HEMINWAY AVE':(165,575)}
P=np.array([z2j(*v) for v in L.values()]); Q=np.array([S[k].mean(0) for k in L])
Ph=np.c_[P,np.ones(len(P))]; M=np.linalg.lstsq(Ph,Q,rcond=None)[0].T
r=Ph@M.T-Q; print(np.c_[list(L),np.hypot(*r.T).round(0)]); 
a=M[:,:2]; print('scale',np.sqrt(abs(np.linalg.det(a))),'rot',np.degrees(np.arctan2(a[1,0],a[0,0])))
np.save('M0.npy',M)
fill=np.load('fill.npy'); from scipy import ndimage as nd
cell=4.0; x0,y1=683000,766000
ey,ex=np.nonzero(fill^nd.binary_erosion(fill)); Qe=np.c_[x0+ex*cell,y1-ey*cell]; tree=cKDTree(Qe)
Mi=np.asarray(Image.open('img-000.jpg').convert('RGB')).astype(int)
lum=Mi.mean(2); sat=Mi.max(2)-Mi.min(2); m=(lum<170)&(lum>60)&(sat<40)
ys,xs=np.nonzero(m); Pl=np.c_[xs,ys].astype(float)[::3]; Plh=np.c_[Pl,np.ones(len(Pl))]
for it,thr in enumerate([60,40,30,20,15,12,10,8,8,8]):
    T=Plh@M.T; dd,ii=tree.query(T); k=dd<thr
    M=np.linalg.lstsq(Plh[k],Qe[ii[k]],rcond=None)[0].T
    print(it,thr,k.mean().round(3),np.median(dd[k]).round(2))
a=M[:,:2]; print('scale',np.sqrt(abs(np.linalg.det(a))),'rot',np.degrees(np.arctan2(a[1,0],a[0,0])))
np.save('M.npy',M)
