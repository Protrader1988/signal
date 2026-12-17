import sys,csv,json,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, cl_xf as fl_xf
from shapely.geometry import Point
from shapely.prepared import prep
from collections import Counter
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/clifton/parcels.csv')))
P=georef.load_parcels(R+'snapshot/clifton/layers/parcels_geometry.geojson', rows)
ws=np.load('/tmp/maps/c2_ws.npy'); lab=np.load('/tmp/maps/c2_lab.npy'); names=json.load(open('/tmp/maps/c2_names.json'))
H,W=ws.shape; out={}
for pk,(g,r) in P.items():
    g2=g.buffer(-4)
    if g2.is_empty: g2=g
    b=g2.bounds; step=max(3.0,min(12.0,np.sqrt(g2.area)/12))
    xs=np.arange(b[0]+step/2,b[2],step); ys=np.arange(b[1]+step/2,b[3],step)
    X,Y=np.meshgrid(xs,ys); pts=np.stack([X.ravel(),Y.ravel()],1)
    pg=prep(g2); pts=np.array([p for p in pts if pg.contains(Point(p))]) if len(pts)<4000 else pts[[pg.contains(Point(p)) for p in pts]]
    if len(pts)==0: pts=np.array([g.representative_point().coords[0]])
    q=np.round(fl_xf.w2p(pts,anchor=np.array(g.representative_point().coords[0]))).astype(int)
    ok=(q[:,0]>=0)&(q[:,0]<W)&(q[:,1]>=0)&(q[:,1]<H); q=q[ok]
    if len(q)==0: out[pk]=(None,0,'offmap',0); continue
    L=lab[q[:,1],q[:,0]]; V=ws[q[:,1],q[:,0]]
    V=V[L>0]                       # ignore wall pixels
    halo=False
    if len(V)==0:
        # parcel lies wholly under map linework/label text: read the free pixels in a 6 px halo
        x0,y0=q.min(0)-6; x1,y1=q.max(0)+7
        x0,y0=max(0,x0),max(0,y0)
        Lw=lab[y0:y1,x0:x1]; Vw=ws[y0:y1,x0:x1][Lw>0]
        if len(Vw)==0: out[pk]=(None,0,'wall',0); continue
        V=Vw; halo=True
    c=Counter(V.tolist()); top,n=c.most_common(1)[0]; sh=n/len(V)
    mix=';'.join(f"{names[k-1] if k else 'UNLAB'}:{v/len(V):.2f}" for k,v in c.most_common(3))
    out[pk]=(names[top-1] if top else None, sh, ('HALO ' if halo else '')+mix, len(V))
json.dump(out,open('/tmp/maps/c2_assign.json','w'))
st=Counter('ok' if v[0] and v[1]>=0.8 else ('unlab' if v[0] is None else 'low') for v in out.values())
print(st)
print(Counter(v[0] for v in out.values() if v[0] and v[1]>=0.8).most_common())
